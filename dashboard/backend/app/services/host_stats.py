"""Load of the computer the dashboard runs on (Sensors page, Compute).

Robots do not publish their own CPU / GPU load to the dashboard, so the
Compute group shows this workstation instead, labelled as such: CPU and
memory from /proc (Linux), the GPU from ``nvidia-smi`` when present, and
the perception worker's own CPU share (it is often the biggest user).
Sampled at most every SAMPLE_S; a value the computer does not expose is
None (WSL has no CPU temperature, for example).
"""

from __future__ import annotations

import os
import shutil
import socket
import subprocess
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

SAMPLE_S = 2.0
GPU_TIMEOUT_S = 3.0


@dataclass
class HostReading:
    host: str
    cpu_percent: Optional[float] = None
    cpu_cores: Optional[int] = None
    load_1m: Optional[float] = None
    memory_percent: Optional[float] = None
    memory_used_gb: Optional[float] = None
    memory_total_gb: Optional[float] = None
    cpu_temperature_c: Optional[float] = None
    gpu_name: Optional[str] = None
    gpu_percent: Optional[float] = None
    gpu_memory_percent: Optional[float] = None
    gpu_temperature_c: Optional[float] = None
    # Share of one CPU core used by the perception worker (100 = one core), None when it is not running.
    perception_cpu_percent: Optional[float] = None
    taken_at: float = field(default_factory=time.time)  # epoch seconds
    error: Optional[str] = None


def _cpu_ticks(proc: Path) -> Optional[tuple[int, int]]:
    """(busy, total) jiffies of all CPUs from /proc/stat."""
    try:
        first = (proc / "stat").read_text().splitlines()[0].split()
    except (OSError, IndexError):
        return None
    values = [int(v) for v in first[1:9]]
    idle = values[3] + values[4]  # idle + iowait
    return sum(values) - idle, sum(values)


def _memory(proc: Path) -> tuple[Optional[float], Optional[float], Optional[float]]:
    """(percent used, used GB, total GB) from /proc/meminfo."""
    try:
        info = {line.split(":")[0]: int(line.split()[1]) for line in (proc / "meminfo").read_text().splitlines() if ":" in line}
    except (OSError, ValueError, IndexError):
        return None, None, None
    total, available = info.get("MemTotal"), info.get("MemAvailable")
    if not total or available is None:
        return None, None, None
    used = total - available
    return round(100.0 * used / total, 1), round(used / 1048576, 1), round(total / 1048576, 1)


def _cpu_temperature(sys_root: Path) -> Optional[float]:
    """The hottest CPU-like thermal zone (x86_pkg_temp, cpu, soc), None when the computer exposes none."""
    best: Optional[float] = None
    for zone in sorted((sys_root / "class" / "thermal").glob("thermal_zone*")):
        try:
            kind = (zone / "type").read_text().strip().lower()
            if not any(k in kind for k in ("cpu", "x86_pkg", "soc", "acpitz")):
                continue
            celsius = int((zone / "temp").read_text().strip()) / 1000.0
        except (OSError, ValueError):
            continue
        best = celsius if best is None else max(best, celsius)
    return round(best, 1) if best is not None else None


def _gpu(nvidia_smi: Optional[str]) -> tuple[Optional[str], Optional[float], Optional[float], Optional[float]]:
    """(name, utilization %, memory %, temperature °C) of the first NVIDIA GPU."""
    if not nvidia_smi:
        return None, None, None, None
    try:
        out = subprocess.run(
            [nvidia_smi, "--query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu", "--format=csv,noheader,nounits"],
            capture_output=True, text=True, timeout=GPU_TIMEOUT_S, check=True,
        ).stdout.splitlines()[0]
        name, util, used, total, temp = (part.strip() for part in out.split(","))
    except (OSError, subprocess.SubprocessError, ValueError, IndexError):
        return None, None, None, None

    def num(text: str) -> Optional[float]:
        try:
            return float(text)
        except ValueError:
            return None

    used_mb, total_mb = num(used), num(total)
    memory = round(100.0 * used_mb / total_mb, 1) if used_mb is not None and total_mb else None
    return name, num(util), memory, num(temp)


class HostStats:
    def __init__(self, perception_cpu: Optional[Callable[[], Optional[float]]] = None, proc: str = "/proc", sys_root: str = "/sys",
                 nvidia_smi: Optional[str] = "auto") -> None:
        self._proc, self._sys = Path(proc), Path(sys_root)
        self._nvidia_smi = shutil.which("nvidia-smi") if nvidia_smi == "auto" else nvidia_smi
        self._perception_cpu = perception_cpu
        self._host = socket.gethostname()
        self._lock = threading.Lock()
        self._last: Optional[HostReading] = None
        self._ticks = _cpu_ticks(self._proc)

    def reading(self) -> HostReading:
        """The latest sample, refreshed when older than SAMPLE_S."""
        with self._lock:
            if self._last is not None and time.time() - self._last.taken_at < SAMPLE_S:
                return self._last
            self._last = self._sample()
            return self._last

    def _sample(self) -> HostReading:
        r = HostReading(host=self._host, cpu_cores=os.cpu_count())
        ticks = _cpu_ticks(self._proc)
        if ticks is not None and self._ticks is not None and ticks[1] > self._ticks[1]:
            r.cpu_percent = round(100.0 * (ticks[0] - self._ticks[0]) / (ticks[1] - self._ticks[1]), 1)
        self._ticks = ticks
        try:
            r.load_1m = round(os.getloadavg()[0], 2)
        except OSError:
            pass
        r.memory_percent, r.memory_used_gb, r.memory_total_gb = _memory(self._proc)
        r.cpu_temperature_c = _cpu_temperature(self._sys)
        r.gpu_name, r.gpu_percent, r.gpu_memory_percent, r.gpu_temperature_c = _gpu(self._nvidia_smi)
        if self._perception_cpu is not None:
            r.perception_cpu_percent = self._perception_cpu()
        if r.cpu_percent is None and r.memory_percent is None:
            r.error = f"{self._proc} does not expose CPU / memory load on this computer"
        return r
