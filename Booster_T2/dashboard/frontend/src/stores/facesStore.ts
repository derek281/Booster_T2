/**
 * Known people of face recognition (`GET /api/faces`). Dashboard data, the same
 * for every robot, so it is not reset on a robot switch.
 */
import { create } from "zustand";
import type { KnownPeople } from "@/types/faces";

export interface FacesState {
  data: KnownPeople | null;
  /** Why the last read failed, null otherwise (the last data stays). */
  error: string | null;
}

export const useFacesStore = create<FacesState>()(() => ({ data: null, error: null }));
