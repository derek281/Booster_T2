/**
 * Vitest setup. Page tests render with react-dom/server; during server
 * rendering Zustand reads the store's *initial* state. Point the server
 * snapshot at the current state so tests can set state before rendering.
 */
import { beforeEach, vi } from "vitest";
import type { StateCreator } from "zustand";

vi.mock("zustand", async (importOriginal) => {
  const z = await importOriginal<typeof import("zustand")>();
  const impl = (createState: StateCreator<object>) => {
    const api = z.createStore(createState);
    api.getInitialState = api.getState;
    const hook = (selector: (s: unknown) => unknown) => z.useStore(api, selector as never);
    return Object.assign(hook, api);
  };
  return { ...z, create: (createState?: StateCreator<object>) => (createState ? impl(createState) : impl) };
});

/**
 * Robot registry as the app has it after start-up: Booster T2 active
 * (fixture = the backend's real /api/robots body). Robot-scoped data only
 * renders for the active robot (Stage 05), so tests start from this state;
 * tests about selection or identity override it.
 */
beforeEach(async () => {
  const [{ useRobotStore }, robots] = await Promise.all([import("@/stores/robotStore"), import("@/test/fixtures/robots.json")]);
  const list = robots.default as import("@/types/robots").RobotDescriptor[];
  useRobotStore.setState({ robots: list, active: list[0] ?? null, status: "ready", error: null, pending: null, selectError: null });
});
