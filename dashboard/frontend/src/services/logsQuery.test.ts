/** Stage 30: filters become a bounded query; a reply for older filters is dropped; robot ownership is never inferred. */
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { NO_FILTERS, useLogsStore } from "@/stores/logsStore";
import { useRobotStore } from "@/stores/robotStore";
import mixed from "@/test/fixtures/logs_mixed.json";
import registered from "@/test/fixtures/robots.json";
import type { RobotDescriptor } from "@/types/robots";
import { logQueryUrl } from "./apiClient";
import { correlate, PAGE_LIMIT, refreshLogs, setFilters, toQuery } from "./logsQuery";

describe("log queries", () => {
  beforeEach(() => useLogsStore.setState({ filters: NO_FILTERS, entries: [], error: null }));
  afterEach(() => vi.unstubAllGlobals());

  it("maps filters to a bounded query and leaves empty filters out", () => {
    expect(logQueryUrl(toQuery(NO_FILTERS))).toBe(`/api/logs?limit=${PAGE_LIMIT}&min_severity=DEBUG`);
    const q = toQuery({ ...NO_FILTERS, robot: "global", category: "teleop", search: " stop ", requestId: "r-1", minSeverity: "WARN" });
    expect(logQueryUrl(q)).toBe(`/api/logs?limit=${PAGE_LIMIT}&min_severity=WARN&robot_id=global&category=teleop&search=stop&request_id=r-1`);
    expect(PAGE_LIMIT).toBeLessThanOrEqual(2000);
  });

  it("the active robot never becomes a filter or an owner by itself", () => {
    useRobotStore.setState({ robots: registered as RobotDescriptor[], active: (registered as RobotDescriptor[])[1]! });
    expect(toQuery(useLogsStore.getState().filters).robot_id).toBeUndefined();
  });

  it("drops a reply for filters that changed meanwhile", async () => {
    let release!: (r: Response) => void;
    vi.stubGlobal("fetch", () => new Promise<Response>((r) => (release = r)));
    const old = refreshLogs();
    vi.stubGlobal("fetch", () => Promise.resolve(new Response("[]", { status: 200, headers: { "Content-Type": "application/json" } })));
    setFilters({ robot: "unitree_r1" });
    release(new Response(JSON.stringify(mixed), { status: 200, headers: { "Content-Type": "application/json" } }));
    await old;
    await vi.waitFor(() => expect(useLogsStore.getState().entries).toEqual([]));
  });

  it("correlation shows one id at a time", () => {
    vi.stubGlobal("fetch", () => Promise.resolve(new Response("[]", { status: 200, headers: { "Content-Type": "application/json" } })));
    setFilters({ requestId: "r-1" });
    correlate("taskId", "t-1");
    expect(useLogsStore.getState().filters).toMatchObject({ requestId: "", taskId: "t-1", sessionId: "" });
  });
});
