/**
 * Stage 06 common error body, read through the real apiClient with a stubbed
 * fetch. Bodies are copied from the backend (`{detail: ApiErrorBody}`).
 */
import { afterEach, describe, expect, it, vi } from "vitest";
import type { ApiErrorBody } from "@/types/common";
import { api, ApiError } from "./apiClient";

function reply(status: number, body: unknown) {
  vi.stubGlobal("fetch", () =>
    Promise.resolve(new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } })),
  );
}

async function failure(call: () => Promise<unknown>): Promise<ApiError> {
  try {
    await call();
  } catch (err) {
    expect(err).toBeInstanceOf(ApiError);
    return err as ApiError;
  }
  throw new Error("request did not fail");
}

const pending: ApiErrorBody = {
  code: "ROBOT_INTEGRATION_PENDING",
  message: "Unitree R1 is integration_pending: registered, but the dashboard cannot use this robot yet",
  robot_id: "unitree_r1",
  retryable: false,
  details: { integration_state: "integration_pending" },
};

describe("apiClient errors", () => {
  afterEach(() => vi.unstubAllGlobals());

  it("reads the common error body: message, code, robot and retryability", async () => {
    reply(409, { detail: pending });
    const err = await failure(() => api.robots.select("unitree_r1"));
    expect(err.status).toBe(409);
    expect(err.message).toBe(pending.message);
    expect(err.code).toBe("ROBOT_INTEGRATION_PENDING");
    expect(err.robotId).toBe("unitree_r1");
    expect(err.retryable).toBe(false);
  });

  it("keeps retryable runtime errors retryable", async () => {
    reply(503, { detail: { code: "RUNTIME_UNAVAILABLE", message: "ROS 2 not running", robot_id: "booster_t2", retryable: true, details: null } });
    const err = await failure(() => api.teleop("booster_t2").stop());
    expect(err.code).toBe("RUNTIME_UNAVAILABLE");
    expect(err.retryable).toBe(true);
  });

  it("still accepts a plain-string detail (no code)", async () => {
    reply(500, { detail: "registry exploded" });
    const err = await failure(() => api.robots.list());
    expect(err.message).toBe("registry exploded");
    expect(err.code).toBeNull();
  });

  it("treats an unreachable backend as retryable without a code", async () => {
    vi.stubGlobal("fetch", () => Promise.reject(new TypeError("Failed to fetch")));
    const err = await failure(() => api.health());
    expect(err.status).toBeNull();
    expect(err.code).toBeNull();
    expect(err.retryable).toBe(true);
  });
});
