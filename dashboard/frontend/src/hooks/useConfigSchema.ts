import { useEffect } from "react";
import { loadConfig } from "@/services/configActions";
import { useConfigStore } from "@/stores/configStore";

/** The robot-neutral configuration schema (Stage 31), loaded when Settings opens. */
export function useConfigSchema() {
  useEffect(() => {
    void loadConfig();
  }, []);
  return useConfigStore();
}
