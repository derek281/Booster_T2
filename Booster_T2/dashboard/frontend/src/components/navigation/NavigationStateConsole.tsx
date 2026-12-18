import { Panel } from "@/components/Panel";
import type { Velocity } from "@/types/api";
import type { NavigationTelemetry } from "@/types/simulationNavigation";

type Point = NonNullable<NavigationTelemetry["origin"]>;

export function NavigationStateConsole({ state, origin, target, velocity, moveCommand }: NavigationTelemetry & {
  state: string;
  target: Point | null;
  moveCommand?: Velocity | null;
}) {
  return (
    <Panel title="State console" className="nav-workspace__console">
      <pre className="mono">{[
        `State             ${state}`,
        `Start origin      ${origin ? "x 0.00 m   y 0.00 m" : "Waiting for localization"}`,
        `Target position   ${target && origin ? `x ${(target.x - origin.x).toFixed(2)} m   y ${(target.y - origin.y).toFixed(2)} m` : "—"}`,
        `Current velocity  ${velocity ? `${velocity.linear_mps.toFixed(2)} m/s   yaw ${velocity.angular_radps.toFixed(2)} rad/s` : "—"}`,
        ...(moveCommand === undefined ? [] : [
          `SDK Move command  ${moveCommand
            ? `vx ${moveCommand.vx.toFixed(2)} m/s   vy ${moveCommand.vy.toFixed(2)} m/s   vyaw ${moveCommand.vyaw.toFixed(2)} rad/s`
            : "—"}`,
        ]),
      ].join("\n")}</pre>
    </Panel>
  );
}
