import { NavigationStateConsole } from "./NavigationStateConsole";
import { useEffect, useState } from "react";
import { OccupancyMapPanel } from "@/components/navigation/OccupancyMap";
import { Panel } from "@/components/Panel";
import { api, type PhysicalDashboardNavigation } from "@/services/apiClient";
import type { MappingStatus } from "@/types/mapping";
import type { RobotId } from "@/types/robots";

export function usePhysicalMapNavigation(id: RobotId | undefined) {
  const [navigation, setNavigation] = useState<PhysicalDashboardNavigation | null>(null);
  useEffect(() => {
    if (id !== "booster_t2") return;
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    async function poll() {
      try {
        const next = await api.physicalDashboardNavigation("booster_t2");
        if (active) setNavigation(next);
      } catch {
        if (active) setNavigation(null);
      } finally {
        if (active) timer = setTimeout(poll, 400);
      }
    }
    void poll();
    return () => {
      active = false;
      clearTimeout(timer);
    };
  }, [id]);
  return id === "booster_t2" ? navigation : null;
}

export function PhysicalMapNavigation({ status, navigation, online = true }: {
  status: MappingStatus;
  navigation: PhysicalDashboardNavigation;
  online?: boolean;
}) {
  const [held, setHeld] = useState(false);
  const [selecting, setSelecting] = useState(true);
  const [error, setError] = useState("");
  const { robot_id: robotId } = status;
  const canWalk = online && navigation.armed && navigation.route_ready;

  useEffect(() => {
    if (!canWalk || !held) return;
    let active = true;
    let timer: ReturnType<typeof setTimeout>;
    const release = () => setHeld(false);
    async function refresh() {
      try {
        await api.physicalWalkPermit(robotId, true);
      } catch (err) {
        if (active) {
          setError(err instanceof Error ? err.message : "Walk command failed");
          release();
        }
      } finally {
        if (active) timer = setTimeout(refresh, 120);
        else void api.physicalWalkPermit(robotId, false).catch(() => {});
      }
    }
    void refresh();
    window.addEventListener("blur", release);
    document.addEventListener("visibilitychange", release);
    return () => {
      active = false;
      clearTimeout(timer);
      window.removeEventListener("blur", release);
      document.removeEventListener("visibilitychange", release);
      void api.physicalWalkPermit(robotId, false).catch(() => {});
    };
  }, [held, canWalk, robotId]);

  useEffect(() => {
    if (!canWalk) setHeld(false);
  }, [canWalk]);

  const pose = navigation.pose ? {
    frame: "map", x: navigation.pose[0], y: navigation.pose[1], yaw: navigation.pose[2], z: null,
  } : null;
  const goal = navigation.goal ? { x: navigation.goal[0], y: navigation.goal[1], yaw: 0 } : null;
  return (
    <div className="nav-workspace nav-workspace--console">
      <OccupancyMapPanel status={{ ...status, pose, state: !online ? "IDLE" : status.grid ? "MAPPING" : status.state }} preview={null} onClosePreview={() => {}}
        selecting={online && selecting} goal={goal} landmarks={navigation.landmarks}
        route={pose && navigation.path.length ? [[pose.x, pose.y], ...navigation.path] : navigation.path}
        onSelect={(x, y) => {
          if (!online) return;
          setHeld(false);
          setError("");
          void api.physicalMapGoal(robotId, x, y).catch((err: unknown) => {
            setError(err instanceof Error ? err.message : "The target could not be sent");
          });
        }} />
      <NavigationStateConsole state={online ? navigation.detail : "Offline"} origin={navigation.origin}
        target={goal} velocity={online ? navigation.velocity : null}
        moveCommand={online ? navigation.move_command ?? null : null} />
      <Panel title="Physical navigation" className="nav-workspace__controls">
        <button type="button" className="btn btn--sm" aria-pressed={selecting}
          onClick={() => setSelecting(!selecting)}>{selecting ? "Switch to pan" : "Pick goal on map"}</button>
        <button type="button" className="btn btn--primary" disabled={!canWalk} aria-pressed={held}
          onPointerDown={(event) => {
            if (event.button !== 0) return;
            event.currentTarget.setPointerCapture(event.pointerId);
            setError("");
            setHeld(true);
          }}
          onPointerUp={() => setHeld(false)}
          onLostPointerCapture={() => setHeld(false)}
          onKeyDown={(event) => {
            if (event.key === " " || event.key === "Enter") {
              event.preventDefault();
              setHeld(true);
            }
          }}
          onKeyUp={() => setHeld(false)} onBlur={() => setHeld(false)}>Walk to target</button>
        <p role="status">{online ? error || navigation.detail : "Showing the last map. Waiting for the robot to reconnect."}</p>
      </Panel>
    </div>
  );
}
