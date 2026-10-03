import type {
  ActiveRobotResponse,
  RobotDescriptor,
  RobotId,
} from "@/types/robots";


async function json<T>(
  response: Response,
): Promise<T> {
  if (!response.ok) {
    let detail = `HTTP ${response.status}`;

    try {
      const body = await response.json();

      if (typeof body?.detail === "string") {
        detail = body.detail;
      }
    } catch {
      // Keep HTTP status fallback.
    }

    throw new Error(detail);
  }

  return response.json() as Promise<T>;
}


export async function getRobots(): Promise<RobotDescriptor[]> {
  return json<RobotDescriptor[]>(
    await fetch("/api/robots"),
  );
}


export async function getActiveRobot(): Promise<RobotDescriptor> {
  const response = await json<ActiveRobotResponse>(
    await fetch("/api/robots/active"),
  );

  return response.robot;
}


export async function selectRobot(
  robotId: RobotId,
): Promise<RobotDescriptor> {
  const response = await json<ActiveRobotResponse>(
    await fetch(`/api/robots/active/${robotId}`, {
      method: "POST",
    }),
  );

  return response.robot;
}
