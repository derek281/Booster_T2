import {
  useEffect,
  useState,
} from "react";

import {
  getActiveRobot,
  getRobots,
  selectRobot,
} from "@/services/robots";

import type {
  RobotDescriptor,
  RobotId,
} from "@/types/robots";

import "@/styles/robot-selector.css";


export function RobotSelector() {
  const [robots, setRobots] =
    useState<RobotDescriptor[]>([]);

  const [active, setActive] =
    useState<RobotDescriptor | null>(null);

  const [error, setError] =
    useState<string | null>(null);

  useEffect(() => {
    void Promise.all([
      getRobots(),
      getActiveRobot(),
    ])
      .then(([list, current]) => {
        setRobots(list);
        setActive(current);
      })
      .catch((err: unknown) => {
        setError(
          err instanceof Error
            ? err.message
            : "Robot registry unavailable",
        );
      });
  }, []);


  async function change(
    robotId: RobotId,
  ) {
    setError(null);

    try {
      const selected =
        await selectRobot(robotId);

      setActive(selected);

      /*
       * Later sections will reset robot-specific stores
       * without a full page reload.
       */
      window.location.reload();

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Robot selection failed",
      );
    }
  }


  return (
    <div
      className="robot-selector"
      aria-label="Active robot"
    >
      <div className="robot-selector__label">
        Active Robot
      </div>

      <select
        className="select select--sm robot-selector__select"
        value={active?.id ?? "booster_t2"}
        onChange={(event) => {
          void change(
            event.target.value as RobotId,
          );
        }}
        disabled={!active}
      >
        {robots.map((robot) => (
          <option
            key={robot.id}
            value={robot.id}
            disabled={
              robot.integration_state ===
              "integration_pending"
            }
          >
            {robot.name}
            {robot.integration_state ===
              "integration_pending"
              ? " — integration pending"
              : ""}
          </option>
        ))}
      </select>

      {active && (
        <span
          className="robot-selector__state"
          data-state={active.integration_state}
        >
          {active.integration_state
            .replaceAll("_", " ")
            .toUpperCase()}
        </span>
      )}

      {error && (
        <span
          className="robot-selector__error"
          role="status"
        >
          {error}
        </span>
      )}
    </div>
  );
}
