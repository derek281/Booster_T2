/**
 * Vitest setup. Page tests render with react-dom/server; during server
 * rendering Zustand reads the store's *initial* state. Point the server
 * snapshot at the current state so tests can set state before rendering.
 */
import { vi } from "vitest";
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
