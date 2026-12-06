"""Diagnose CUDA availability under WSL2 namespace isolation."""

import os
import sys
import socket
import traceback

import torch


print("Python:", sys.version.split()[0])
print("PyTorch:", torch.__version__)
print("CUDA build:", torch.version.cuda)

print("UID:", os.getuid())
print("GID:", os.getgid())

for name in ("user", "net", "ipc"):
    print(
        f"{name} namespace:",
        os.readlink(f"/proc/self/ns/{name}"),
    )

print("Network interfaces:", socket.if_nameindex())

print("/dev/dxg exists:", os.path.exists("/dev/dxg"))

print(
    "/dev/dxg readable:",
    os.access("/dev/dxg", os.R_OK),
)

print(
    "/dev/dxg writable:",
    os.access("/dev/dxg", os.W_OK),
)

for name in (
    "CUDA_VISIBLE_DEVICES",
    "LD_LIBRARY_PATH",
    "NVIDIA_VISIBLE_DEVICES",
):
    print(f"{name}:", os.environ.get(name))

print("CUDA available:", torch.cuda.is_available())

try:
    torch.cuda.init()

    print("CUDA device count:", torch.cuda.device_count())

    print("GPU:", torch.cuda.get_device_name(0))

    tensor = torch.ones(10, device="cuda:0")

    torch.cuda.synchronize()

    assert tensor.sum().item() == 10.0

    print("[PASS] CUDA tensor execution")

except Exception as error:

    print("[FAIL] CUDA initialization or execution")

    print("Error type:", type(error).__name__)
    print("Error:", str(error))

    traceback.print_exc()

    raise SystemExit(1)
