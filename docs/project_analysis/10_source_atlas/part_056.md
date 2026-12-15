# Source atlas · Part 56

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_055.md) · [Next part](part_057.md)

<a id="f-2e0dcfbb8eea5a"></a>

#### 10.576 Booster_T2/dashboard/frontend/src/pages/robotIsolation.test.tsx

- Package and format — · tsx · browser / Node.js build. 155 lines.
- Role robotIsolation.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  /**
    2   * Stage 05.06 page integration: every snapshot-driven page shows robot data
    3   * only when the snapshot's robot_id is the active robot. With another robot
    4   * active (test-only "available" Unitree R1) or with no identity, Booster
    5   * values must not appear as if they were the active robot's.
    6   */
    7  import type { ComponentType } from "react";
    8  import { renderToString } from "react-dom/server";
    9  import { MemoryRouter } from "react-router-dom";
   10  import { beforeEach, describe, expect, it } from "vitest";
   11  import { useHealthStore } from "@/stores/healthStore";
   12  import { useRobotStore } from "@/stores/robotStore";
   13  import { useAiContextStore, useAiTasksStore } from "@/stores/aiStore";
   14  import { useConfigStore } from "@/stores/configStore";
   15  import { useManipulationStore } from "@/stores/manipulationStore";
   16  import { useMappingStore } from "@/stores/mappingStore";
   17  import { useSensorStore } from "@/stores/sensorStore";
   18  import { useTelemetryStore } from "@/stores/telemetryStore";
   19  import registered from "@/test/fixtures/robots.json";
   20  import rosRobot from "@/test/fixtures/snapshot_ros_robot.json";
   21  import boosterAiContext from "@/test/fixtures/ai_context_booster.json";
   22  import configSchema from "@/test/fixtures/config_schema.json";
   23  import boosterAiTasks from "@/test/fixtures/ai_tasks_booster.json";
   24  import boosterManipulation from "@/test/fixtures/manipulation_booster_dry_run.json";
   25  import boosterMapping from "@/test/fixtures/mapping_booster_live.json";
   26  import boosterSensors from "@/test/fixtures/sensors_booster_mock.json";
   27  import { CONFIG } from "@/test/fixtures/config";
   28  import { boosterRos, healthWith } from "@/test/healthFixtures";
   29  import type { DashboardSnapshot, JointState } from "@/types/api";
   30  import type { RobotDescriptor } from "@/types/robots";
   31  import type { AiContext, TaskList } from "@/types/aiTasks";
   32  import type { ConfigView } from "@/types/config";
   33  import type { ManipulationSnapshot } from "@/types/manipulation";
   34  import type { MappingStatus } from "@/types/mapping";
   35  import type { SensorSnapshot } from "@/types/sensors";
   36  import { AiPage } from "./AiPage";
   37  import { ManipulationPage } from "./ManipulationPage";
   38  import { NavigationPage } from "./NavigationPage";
   39  import { OverviewPage } from "./OverviewPage";
   40  import { SensorsPage } from "./SensorsPage";
   41  import { SettingsPage } from "./SettingsPage";
   42  import { TeleopPage } from "./TeleopPage";
   43  
   44  const ROBOTS = registered as RobotDescriptor[];
   45  const booster = ROBOTS[0]!;
   46  const unitree: RobotDescriptor = { ...ROBOTS[1]!, integration_state: "available", selectable: true };
   47  
   48  function boosterSnapshot(): DashboardSnapshot {
   49    const snap = structuredClone(rosRobot) as DashboardSnapshot;
   50    snap.robot_state.joints = [
   51      { index: 0, name: "head_yaw", q: 0.1, dq: 0, tau: 0, temp_c: 41, lost: 0 } as JointState,
   52    ];
   53    snap.robot_state.joint_layout = "T2 (SDK JointIndexWith7DofArm)";
   54    return snap;
   55  }
   56  
   57  const config = CONFIG;
   58  
   59  /** The same robot's robot-scoped REST snapshot (Stages 23, 26, 27, 28), with the telemetry snapshot's identity. */
   60  function sameIdentity<T extends { robot_id: string }>(snapshot: DashboardSnapshot | null, fixture: unknown): T | null {
   61    if (!snapshot) return null;
   62    const { robot_id: _drop, ...rest } = structuredClone(fixture) as T;
   63    return ("robot_id" in snapshot ? { ...rest, robot_id: snapshot.robot_id } : rest) as T;
   64  }
   65  
   66  function render(Page: ComponentType, snapshot: DashboardSnapshot | null, active: RobotDescriptor | null) {
   67    useRobotStore.setState({ robots: [booster, unitree], active, status: active ? "ready" : "loading" });
   68    // Stage 11 health of the active robot (Overview reads it; other pages ignore it).
   69    useHealthStore.setState({
   70      health: healthWith(active?.id ?? "booster_t2", { booster_t2: boosterRos() }),
   71      receivedAt: performance.now(),
   72      error: null,
   73    });
   74    useSensorStore.setState({ snapshot: sameIdentity<SensorSnapshot>(snapshot, boosterSensors), receivedAt: snapshot ? performance.now() : null, error: null });
   75    useMappingStore.setState({ snapshot: sameIdentity<MappingStatus>(snapshot, boosterMapping), receivedAt: snapshot ? performance.now() : null, error: null });
   76    useManipulationStore.setState({ snapshot: sameIdentity<ManipulationSnapshot>(snapshot, boosterManipulation), receivedAt: snapshot ? performance.now() : null, error: null });
   77    useAiContextStore.setState({ snapshot: sameIdentity<AiContext>(snapshot, boosterAiContext), receivedAt: snapshot ? performance.now() : null, error: null });
   78    useAiTasksStore.setState({ snapshot: sameIdentity<TaskList>(snapshot, boosterAiTasks), receivedAt: snapshot ? performance.now() : null, error: null });
   79    useTelemetryStore.setState({
   80      snapshot,
   81      snapshotReceivedAt: snapshot ? performance.now() : null,
   82      connection: { socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null },
   83      config,
   84    });
   85    return renderToString(
   86      <MemoryRouter>
   87        <Page />
   88      </MemoryRouter>,
   89    );
   90  }
   91  
   92  /** A value each page shows only from Booster's live snapshot. */
   93  const PAGES: [string, ComponentType, string][] = [
   94    ["Overview", OverviewPage, "max 45 °C"],
   95    ["Sensors", SensorsPage, "head_yaw"],
   96    ["Navigation", NavigationPage, "69 (60 in memory)"],
   97    ["Manipulation", ManipulationPage, "Open Left Hand"],
   98    ["AI", AiPage, "Requestable actions"],
   99  ];
  100  
  101  describe("robot-scoped pages", () => {
  102    beforeEach(() => useTelemetryStore.setState({ snapshot: null, snapshotReceivedAt: null }));
  103  
  104    it.each(PAGES)("%s renders Booster data when Booster is active", (_name, Page, marker) => {
  105      expect(render(Page, boosterSnapshot(), booster)).toContain(marker);
  106    });
  107  
  108    it.each(PAGES)("%s hides Booster data while another robot is active", (_name, Page, marker) => {
  109      const html = render(Page, boosterSnapshot(), unitree);
  110      expect(html).not.toContain(marker);
  111      expect(html).not.toContain("failed to render");
  112    });
  113  
  114    it.each(PAGES)("%s hides data that has no robot identity", (_name, Page, marker) => {
  115      const { robot_id: _drop, ...anonymous } = boosterSnapshot();
  116      expect(render(Page, anonymous as unknown as DashboardSnapshot, booster)).not.toContain(marker);
  117    });
  118  
  119    it.each(PAGES)("%s hides robot data before the active robot is known", (_name, Page, marker) => {
  120      expect(render(Page, boosterSnapshot(), null)).not.toContain(marker);
  121    });
  122  
  123    it("matching data shows again once the active robot matches", () => {
  124      expect(render(OverviewPage, boosterSnapshot(), unitree)).not.toContain("max 45 °C");
  125      expect(render(OverviewPage, boosterSnapshot(), booster)).toContain("max 45 °C");
  126    });
  127  
  128    it("Teleop offers no controls for another robot and shows none of Booster's data", () => {
  129      const html = render(TeleopPage, boosterSnapshot(), unitree);
  130      expect(html).toContain("Teleop is not available for Unitree R1");
  131      expect(html).toContain("Keyboard control unavailable");
  132      expect(html).not.toContain("kb__pad");
  133      expect(html).not.toContain("Teleop path status");
  134    });
  135  
  136    it("Overview names the active robot from the registry, never the feed's robot", () => {
  137      expect(render(OverviewPage, boosterSnapshot(), booster)).toContain(">Booster T2</h3>");
  138      const other = render(OverviewPage, boosterSnapshot(), unitree);
  139      expect(other).toContain(">Unitree R1</h3>");
  140      expect(other).not.toContain(">Booster T2</h3>");
  141      expect(other).not.toContain("T2 · 31 DoF"); // Booster feed config never shown for another robot
  142    });
  143  
  144    it("Settings labels every section with its own robot, whichever robot is active (Stage 31)", () => {
  145      useConfigStore.setState({ view: structuredClone(configSchema) as ConfigView, drafts: {}, rejected: [], result: null, error: null });
  146      for (const active of [booster, unitree]) {
  147        const html = render(SettingsPage, boosterSnapshot(), active);
  148        expect(html).toContain(">Booster T2</h2>");
  149        expect(html).toContain(">Unitree R1</h2>");
  150        expect(html).toContain("T2 · 31 DoF"); // only inside the Booster T2 section
  151        expect(html.indexOf("T2 · 31 DoF")).toBeGreaterThan(html.indexOf(">Booster T2</h2>"));
  152        expect(html.indexOf("T2 · 31 DoF")).toBeLessThan(html.indexOf(">Unitree R1</h2>"));
  153      }
  154    });
  155  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 05.06 page integration: every snapshot-driven page shows robot data | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * only when the snapshot's robot_id is the active robot. With another robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * active (test-only "available" Unitree R1) or with no identity, Booster | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * values must not appear as if they were the active robot's. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import type { ComponentType } from "react"; | Statement / continuation | Contributes import type { ComponentType } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { renderToString } from "react-dom/server"; | Statement / continuation | Contributes import { renderToString } from "react-dom/server"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { MemoryRouter } from "react-router-dom"; | Statement / continuation | Contributes import { MemoryRouter } from "react-router-dom"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { beforeEach, describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { beforeEach, describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import { useHealthStore } from "@/stores/healthStore"; | Statement / continuation | Contributes import { useHealthStore } from "@/stores/healthStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | import { useAiContextStore, useAiTasksStore } from "@/stores/aiStore"; | Statement / continuation | Contributes import { useAiContextStore, useAiTasksStore } from "@/stores/aiStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | import { useConfigStore } from "@/stores/configStore"; | Statement / continuation | Contributes import { useConfigStore } from "@/stores/configStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | import { useManipulationStore } from "@/stores/manipulationStore"; | Statement / continuation | Contributes import { useManipulationStore } from "@/stores/manipulationStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | import { useMappingStore } from "@/stores/mappingStore"; | Statement / continuation | Contributes import { useMappingStore } from "@/stores/mappingStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | import { useSensorStore } from "@/stores/sensorStore"; | Statement / continuation | Contributes import { useSensorStore } from "@/stores/sensorStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | import { useTelemetryStore } from "@/stores/telemetryStore"; | Statement / continuation | Contributes import { useTelemetryStore } from "@/stores/telemetryStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | import registered from "@/test/fixtures/robots.json"; | Statement / continuation | Contributes import registered from "@/test/fixtures/robots.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | import rosRobot from "@/test/fixtures/snapshot_ros_robot.json"; | Statement / continuation | Contributes import rosRobot from "@/test/fixtures/snapshot_ros_robot.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | import boosterAiContext from "@/test/fixtures/ai_context_booster.json"; | Statement / continuation | Contributes import boosterAiContext from "@/test/fixtures/ai_context_booster.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | import configSchema from "@/test/fixtures/config_schema.json"; | Statement / continuation | Contributes import configSchema from "@/test/fixtures/config_schema.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | import boosterAiTasks from "@/test/fixtures/ai_tasks_booster.json"; | Statement / continuation | Contributes import boosterAiTasks from "@/test/fixtures/ai_tasks_booster.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | import boosterManipulation from "@/test/fixtures/manipulation_booster_dry_run.json"; | Statement / continuation | Contributes import boosterManipulation from "@/test/fixtures/manipulation_booster_dry_run.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | import boosterMapping from "@/test/fixtures/mapping_booster_live.json"; | Statement / continuation | Contributes import boosterMapping from "@/test/fixtures/mapping_booster_live.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | import boosterSensors from "@/test/fixtures/sensors_booster_mock.json"; | Statement / continuation | Contributes import boosterSensors from "@/test/fixtures/sensors_booster_mock.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | import { CONFIG } from "@/test/fixtures/config"; | Statement / continuation | Contributes import { CONFIG } from "@/test/fixtures/config"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | import { boosterRos, healthWith } from "@/test/healthFixtures"; | Statement / continuation | Contributes import { boosterRos, healthWith } from "@/test/healthFixtures"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | import type { DashboardSnapshot, JointState } from "@/types/api"; | Statement / continuation | Contributes import type { DashboardSnapshot, JointState } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | import type { RobotDescriptor } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotDescriptor } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | import type { AiContext, TaskList } from "@/types/aiTasks"; | Statement / continuation | Contributes import type { AiContext, TaskList } from "@/types/aiTasks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | import type { ConfigView } from "@/types/config"; | Statement / continuation | Contributes import type { ConfigView } from "@/types/config"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | import type { ManipulationSnapshot } from "@/types/manipulation"; | Statement / continuation | Contributes import type { ManipulationSnapshot } from "@/types/manipulation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | import type { MappingStatus } from "@/types/mapping"; | Statement / continuation | Contributes import type { MappingStatus } from "@/types/mapping"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | import type { SensorSnapshot } from "@/types/sensors"; | Statement / continuation | Contributes import type { SensorSnapshot } from "@/types/sensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | import { AiPage } from "./AiPage"; | Statement / continuation | Contributes import { AiPage } from "./AiPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | import { ManipulationPage } from "./ManipulationPage"; | Statement / continuation | Contributes import { ManipulationPage } from "./ManipulationPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | import { NavigationPage } from "./NavigationPage"; | Statement / continuation | Contributes import { NavigationPage } from "./NavigationPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | import { OverviewPage } from "./OverviewPage"; | Statement / continuation | Contributes import { OverviewPage } from "./OverviewPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | import { SensorsPage } from "./SensorsPage"; | Statement / continuation | Contributes import { SensorsPage } from "./SensorsPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | import { SettingsPage } from "./SettingsPage"; | Statement / continuation | Contributes import { SettingsPage } from "./SettingsPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | import { TeleopPage } from "./TeleopPage"; | Statement / continuation | Contributes import { TeleopPage } from "./TeleopPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | const ROBOTS = registered as RobotDescriptor[]; | Assignment / declaration | Sets or initializes state with const ROBOTS = registered as RobotDescriptor[];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | const booster = ROBOTS[0]!; | Assignment / declaration | Sets or initializes state with const booster = ROBOTS[0]!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | const unitree: RobotDescriptor = { ...ROBOTS[1]!, integration_state: "available", selectable: true }; | Assignment / declaration | Sets or initializes state with const unitree: RobotDescriptor = { ...ROBOTS[1]!, integration_state: "available", selectable: true };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | function boosterSnapshot(): DashboardSnapshot { | Call, signature or argument list | Uses boosterSnapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | boosterSnapshot |
| 49 | const snap = structuredClone(rosRobot) as DashboardSnapshot; | Assignment / declaration | Sets or initializes state with const snap = structuredClone(rosRobot) as DashboardSnapshot;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | snap.robot_state.joints = [ | Assignment / declaration | Sets or initializes state with snap.robot_state.joints = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | { index: 0, name: "head_yaw", q: 0.1, dq: 0, tau: 0, temp_c: 41, lost: 0 } as JointState, | Statement / continuation | Contributes { index: 0, name: "head_yaw", q: 0.1, dq: 0, tau: 0, temp_c: 41, lost: 0 } as JointState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | snap.robot_state.joint_layout = "T2 (SDK JointIndexWith7DofArm)"; | Assignment / declaration | Sets or initializes state with snap.robot_state.joint_layout = "T2 (SDK JointIndexWith7DofArm)";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | return snap; | Control transfer | Executes return snap; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | const config = CONFIG; | Assignment / declaration | Sets or initializes state with const config = CONFIG;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | /** The same robot's robot-scoped REST snapshot (Stages 23, 26, 27, 28), with the telemetry snapshot's identity. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | function sameIdentity&lt;T extends { robot_id: string }&gt;(snapshot: DashboardSnapshot \| null, fixture: unknown): T \| null { | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 61 | if (!snapshot) return null; | Branch, loop or handler | Controls the following block with if (!snapshot) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | const { robot_id: _drop, ...rest } = structuredClone(fixture) as T; | Assignment / declaration | Sets or initializes state with const { robot_id: _drop, ...rest } = structuredClone(fixture) as T;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | return ("robot_id" in snapshot ? { ...rest, robot_id: snapshot.robot_id } : rest) as T; | Control transfer | Executes return ("robot_id" in snapshot ? { ...rest, robot_id: snapshot.robot_id } : rest) as T; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | function render(Page: ComponentType, snapshot: DashboardSnapshot \| null, active: RobotDescriptor \| null) { | Call, signature or argument list | Uses render in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | render |
| 67 | useRobotStore.setState({ robots: [booster, unitree], active, status: active ? "ready" : "loading" }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 68 | // Stage 11 health of the active robot (Overview reads it; other pages ignore it). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | useHealthStore.setState({ | Call, signature or argument list | Uses useHealthStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useHealthStore.setState |
| 70 | health: healthWith(active?.id ?? "booster_t2", { booster_t2: boosterRos() }), | Call, signature or argument list | Uses healthWith in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | healthWith |
| 71 | receivedAt: performance.now(), | Call, signature or argument list | Uses performance.now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | performance.now |
| 72 | error: null, | Statement / continuation | Contributes error: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | useSensorStore.setState({ snapshot: sameIdentity&lt;SensorSnapshot&gt;(snapshot, boosterSensors), receivedAt: snapshot ? performance.now() : null, error: null }); | Call, signature or argument list | Uses useSensorStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useSensorStore.setState |
| 75 | useMappingStore.setState({ snapshot: sameIdentity&lt;MappingStatus&gt;(snapshot, boosterMapping), receivedAt: snapshot ? performance.now() : null, error: null }); | Call, signature or argument list | Uses useMappingStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useMappingStore.setState |
| 76 | useManipulationStore.setState({ snapshot: sameIdentity&lt;ManipulationSnapshot&gt;(snapshot, boosterManipulation), receivedAt: snapshot ? performance.now() : null, error: null }); | Call, signature or argument list | Uses useManipulationStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useManipulationStore.setState |
| 77 | useAiContextStore.setState({ snapshot: sameIdentity&lt;AiContext&gt;(snapshot, boosterAiContext), receivedAt: snapshot ? performance.now() : null, error: null }); | Call, signature or argument list | Uses useAiContextStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useAiContextStore.setState |
| 78 | useAiTasksStore.setState({ snapshot: sameIdentity&lt;TaskList&gt;(snapshot, boosterAiTasks), receivedAt: snapshot ? performance.now() : null, error: null }); | Call, signature or argument list | Uses useAiTasksStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useAiTasksStore.setState |
| 79 | useTelemetryStore.setState({ | Call, signature or argument list | Uses useTelemetryStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useTelemetryStore.setState |
| 80 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | snapshotReceivedAt: snapshot ? performance.now() : null, | Call, signature or argument list | Uses performance.now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | performance.now |
| 82 | connection: { socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null }, | Statement / continuation | Contributes connection: { socket: "CONNECTED", attempt: 0, nextRetryAt: null, lastError: null }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | config, | Statement / continuation | Contributes config, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | return renderToString( | Control transfer | Executes return renderToString( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 | &lt;MemoryRouter&gt; | JSX or markup | Contributes &lt;MemoryRouter&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;Page /&gt; | JSX or markup | Contributes &lt;Page /&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;/MemoryRouter&gt;, | JSX or markup | Contributes &lt;/MemoryRouter&gt;, to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | /** A value each page shows only from Booster's live snapshot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | const PAGES: [string, ComponentType, string][] = [ | Assignment / declaration | Sets or initializes state with const PAGES: [string, ComponentType, string][] = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | ["Overview", OverviewPage, "max 45 °C"], | Statement / continuation | Contributes ["Overview", OverviewPage, "max 45 °C"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | ["Sensors", SensorsPage, "head_yaw"], | Statement / continuation | Contributes ["Sensors", SensorsPage, "head_yaw"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ["Navigation", NavigationPage, "69 (60 in memory)"], | Call, signature or argument list | Uses 69 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | 69 |
| 97 | ["Manipulation", ManipulationPage, "Open Left Hand"], | Statement / continuation | Contributes ["Manipulation", ManipulationPage, "Open Left Hand"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | ["AI", AiPage, "Requestable actions"], | Statement / continuation | Contributes ["AI", AiPage, "Requestable actions"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | describe("robot-scoped pages", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 102 | beforeEach(() =&gt; useTelemetryStore.setState({ snapshot: null, snapshotReceivedAt: null })); | Call, signature or argument list | Uses beforeEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | beforeEach |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | it.each(PAGES)("%s renders Booster data when Booster is active", (_name, Page, marker) =&gt; { | Call, signature or argument list | Uses it.each in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it.each |
| 105 | expect(render(Page, boosterSnapshot(), booster)).toContain(marker); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 106 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | it.each(PAGES)("%s hides Booster data while another robot is active", (_name, Page, marker) =&gt; { | Call, signature or argument list | Uses it.each in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it.each |
| 109 | const html = render(Page, boosterSnapshot(), unitree); | Assignment / declaration | Sets or initializes state with const html = render(Page, boosterSnapshot(), unitree);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 | expect(html).not.toContain(marker); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 111 | expect(html).not.toContain("failed to render"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 112 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | it.each(PAGES)("%s hides data that has no robot identity", (_name, Page, marker) =&gt; { | Call, signature or argument list | Uses it.each in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it.each |
| 115 | const { robot_id: _drop, ...anonymous } = boosterSnapshot(); | Assignment / declaration | Sets or initializes state with const { robot_id: _drop, ...anonymous } = boosterSnapshot();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 | expect(render(Page, anonymous as unknown as DashboardSnapshot, booster)).not.toContain(marker); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 117 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | it.each(PAGES)("%s hides robot data before the active robot is known", (_name, Page, marker) =&gt; { | Call, signature or argument list | Uses it.each in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it.each |
| 120 | expect(render(Page, boosterSnapshot(), null)).not.toContain(marker); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 121 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | it("matching data shows again once the active robot matches", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 124 | expect(render(OverviewPage, boosterSnapshot(), unitree)).not.toContain("max 45 °C"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 125 | expect(render(OverviewPage, boosterSnapshot(), booster)).toContain("max 45 °C"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 126 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | it("Teleop offers no controls for another robot and shows none of Booster's data", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 129 | const html = render(TeleopPage, boosterSnapshot(), unitree); | Assignment / declaration | Sets or initializes state with const html = render(TeleopPage, boosterSnapshot(), unitree);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 130 | expect(html).toContain("Teleop is not available for Unitree R1"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 131 | expect(html).toContain("Keyboard control unavailable"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 132 | expect(html).not.toContain("kb__pad"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 133 | expect(html).not.toContain("Teleop path status"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 134 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | it("Overview names the active robot from the registry, never the feed's robot", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 137 | expect(render(OverviewPage, boosterSnapshot(), booster)).toContain("&gt;Booster T2&lt;/h3&gt;"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 138 | const other = render(OverviewPage, boosterSnapshot(), unitree); | Assignment / declaration | Sets or initializes state with const other = render(OverviewPage, boosterSnapshot(), unitree);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 139 | expect(other).toContain("&gt;Unitree R1&lt;/h3&gt;"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 140 | expect(other).not.toContain("&gt;Booster T2&lt;/h3&gt;"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 141 | expect(other).not.toContain("T2 · 31 DoF"); // Booster feed config never shown for another robot | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 142 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | it("Settings labels every section with its own robot, whichever robot is active (Stage 31)", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 145 | useConfigStore.setState({ view: structuredClone(configSchema) as ConfigView, drafts: {}, rejected: [], result: null, error: null }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 146 | for (const active of [booster, unitree]) { | Branch, loop or handler | Controls the following block with for (const active of [booster, unitree]) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 147 | const html = render(SettingsPage, boosterSnapshot(), active); | Assignment / declaration | Sets or initializes state with const html = render(SettingsPage, boosterSnapshot(), active);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 | expect(html).toContain("&gt;Booster T2&lt;/h2&gt;"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 149 | expect(html).toContain("&gt;Unitree R1&lt;/h2&gt;"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 150 | expect(html).toContain("T2 · 31 DoF"); // only inside the Booster T2 section | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 151 | expect(html.indexOf("T2 · 31 DoF")).toBeGreaterThan(html.indexOf("&gt;Booster T2&lt;/h2&gt;")); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 152 | expect(html.indexOf("T2 · 31 DoF")).toBeLessThan(html.indexOf("&gt;Unitree R1&lt;/h2&gt;")); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 153 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-981bf645fef75e"></a>

#### 10.577 Booster_T2/dashboard/frontend/src/services/apiClient.test.ts

- Package and format — · typescript · browser / Node.js build. 67 lines.
- Role apiClient.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 06 common error body, read through the real apiClient with a stubbed
    3   * fetch. Bodies are copied from the backend (`{detail: ApiErrorBody}`).
    4   */
    5  import { afterEach, describe, expect, it, vi } from "vitest";
    6  import type { ApiErrorBody } from "@/types/common";
    7  import { api, ApiError } from "./apiClient";
    8  
    9  function reply(status: number, body: unknown) {
   10    vi.stubGlobal("fetch", () =>
   11      Promise.resolve(new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } })),
   12    );
   13  }
   14  
   15  async function failure(call: () => Promise<unknown>): Promise<ApiError> {
   16    try {
   17      await call();
   18    } catch (err) {
   19      expect(err).toBeInstanceOf(ApiError);
   20      return err as ApiError;
   21    }
   22    throw new Error("request did not fail");
   23  }
   24  
   25  const pending: ApiErrorBody = {
   26    code: "ROBOT_INTEGRATION_PENDING",
   27    message: "Unitree R1 is integration_pending: registered, but the dashboard cannot use this robot yet",
   28    robot_id: "unitree_r1",
   29    retryable: false,
   30    details: { integration_state: "integration_pending" },
   31  };
   32  
   33  describe("apiClient errors", () => {
   34    afterEach(() => vi.unstubAllGlobals());
   35  
   36    it("reads the common error body: message, code, robot and retryability", async () => {
   37      reply(409, { detail: pending });
   38      const err = await failure(() => api.robots.select("unitree_r1"));
   39      expect(err.status).toBe(409);
   40      expect(err.message).toBe(pending.message);
   41      expect(err.code).toBe("ROBOT_INTEGRATION_PENDING");
   42      expect(err.robotId).toBe("unitree_r1");
   43      expect(err.retryable).toBe(false);
   44    });
   45  
   46    it("keeps retryable runtime errors retryable", async () => {
   47      reply(503, { detail: { code: "RUNTIME_UNAVAILABLE", message: "ROS 2 not running", robot_id: "booster_t2", retryable: true, details: null } });
   48      const err = await failure(() => api.teleop("booster_t2").stop());
   49      expect(err.code).toBe("RUNTIME_UNAVAILABLE");
   50      expect(err.retryable).toBe(true);
   51    });
   52  
   53    it("still accepts a plain-string detail (no code)", async () => {
   54      reply(500, { detail: "registry exploded" });
   55      const err = await failure(() => api.robots.list());
   56      expect(err.message).toBe("registry exploded");
   57      expect(err.code).toBeNull();
   58    });
   59  
   60    it("treats an unreachable backend as retryable without a code", async () => {
   61      vi.stubGlobal("fetch", () => Promise.reject(new TypeError("Failed to fetch")));
   62      const err = await failure(() => api.health());
   63      expect(err.status).toBeNull();
   64      expect(err.code).toBeNull();
   65      expect(err.retryable).toBe(true);
   66    });
   67  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 06 common error body, read through the real apiClient with a stubbed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * fetch. Bodies are copied from the backend (`{detail: ApiErrorBody}`). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import { afterEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import type { ApiErrorBody } from "@/types/common"; | Statement / continuation | Contributes import type { ApiErrorBody } from "@/types/common"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { api, ApiError } from "./apiClient"; | Statement / continuation | Contributes import { api, ApiError } from "./apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | function reply(status: number, body: unknown) { | Call, signature or argument list | Uses reply in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reply |
| 10 | vi.stubGlobal("fetch", () =&gt; | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 11 | Promise.resolve(new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } })), | Call, signature or argument list | Uses Promise.resolve in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Promise.resolve |
| 12 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | async function failure(call: () =&gt; Promise&lt;unknown&gt;): Promise&lt;ApiError&gt; { | Call, signature or argument list | Uses failure in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | failure |
| 16 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | await call(); | Call, signature or argument list | Uses call in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | call |
| 18 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 19 | expect(err).toBeInstanceOf(ApiError); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 20 | return err as ApiError; | Control transfer | Executes return err as ApiError; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | throw new Error("request did not fail"); | Control transfer | Executes throw new Error("request did not fail"); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | const pending: ApiErrorBody = { | Assignment / declaration | Sets or initializes state with const pending: ApiErrorBody = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | code: "ROBOT_INTEGRATION_PENDING", | Statement / continuation | Contributes code: "ROBOT_INTEGRATION_PENDING", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | message: "Unitree R1 is integration_pending: registered, but the dashboard cannot use this robot yet", | Statement / continuation | Contributes message: "Unitree R1 is integration_pending: registered, but the dashboard cannot use this robot yet", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | robot_id: "unitree_r1", | Statement / continuation | Contributes robot_id: "unitree_r1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | retryable: false, | Statement / continuation | Contributes retryable: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | details: { integration_state: "integration_pending" }, | Statement / continuation | Contributes details: { integration_state: "integration_pending" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | describe("apiClient errors", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 34 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | it("reads the common error body: message, code, robot and retryability", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 37 | reply(409, { detail: pending }); | Call, signature or argument list | Uses reply in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reply |
| 38 | const err = await failure(() =&gt; api.robots.select("unitree_r1")); | Assignment / declaration | Sets or initializes state with const err = await failure(() =&gt; api.robots.select("unitree_r1"));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | expect(err.status).toBe(409); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 40 | expect(err.message).toBe(pending.message); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 41 | expect(err.code).toBe("ROBOT_INTEGRATION_PENDING"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 42 | expect(err.robotId).toBe("unitree_r1"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 43 | expect(err.retryable).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 44 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | it("keeps retryable runtime errors retryable", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 47 | reply(503, { detail: { code: "RUNTIME_UNAVAILABLE", message: "ROS 2 not running", robot_id: "booster_t2", retryable: true, details: null } }); | Call, signature or argument list | Uses reply in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reply |
| 48 | const err = await failure(() =&gt; api.teleop("booster_t2").stop()); | Assignment / declaration | Sets or initializes state with const err = await failure(() =&gt; api.teleop("booster_t2").stop());. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | expect(err.code).toBe("RUNTIME_UNAVAILABLE"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 50 | expect(err.retryable).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 51 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | it("still accepts a plain-string detail (no code)", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 54 | reply(500, { detail: "registry exploded" }); | Call, signature or argument list | Uses reply in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reply |
| 55 | const err = await failure(() =&gt; api.robots.list()); | Assignment / declaration | Sets or initializes state with const err = await failure(() =&gt; api.robots.list());. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | expect(err.message).toBe("registry exploded"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 57 | expect(err.code).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 58 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | it("treats an unreachable backend as retryable without a code", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 61 | vi.stubGlobal("fetch", () =&gt; Promise.reject(new TypeError("Failed to fetch"))); | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 62 | const err = await failure(() =&gt; api.health()); | Assignment / declaration | Sets or initializes state with const err = await failure(() =&gt; api.health());. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | expect(err.status).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 64 | expect(err.code).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 65 | expect(err.retryable).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 66 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1183a17bb11159"></a>

#### 10.578 Booster_T2/dashboard/frontend/src/services/apiClient.ts

- Package and format — · typescript · browser / Node.js build. 466 lines.
- Role apiClient — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Typed REST client. All paths are relative (/api/...) and reach the backend
    3   * through the Vite proxy in development or the same origin in production.
    4   * Override with the VITE_BACKEND_URL build-time variable if needed.
    5   */
    6  import type { AiState } from "@/types/ai";
    7  import type { AudioStatus } from "@/types/audio";
    8  import type { CameraList } from "@/types/cameras";
    9  import type {
   10    CommandResult,
   11    DashboardConfig,
   12    DashboardSnapshot,
   13    HealthResponse,
   14    LogCategory,
   15    LogEntry,
   16    NativeAudit,
   17    Severity,
   18  } from "@/types/api";
   19  import type { ApiErrorBody, ErrorCode } from "@/types/common";
   20  import type { MotionCatalog, MotionMode, MotionRequestRecord, MotionStatus } from "@/types/motions";
   21  import type { AiContext, Task, TaskList } from "@/types/aiTasks";
   22  import type { ConfigChangeResult, ConfigExport, ConfigImportPreview, ConfigValue, ConfigView } from "@/types/config";
   23  import type { ManipulationSnapshot } from "@/types/manipulation";
   24  import type { ReplayImportResult, ReplaySessionList, ReplayState } from "@/types/replay";
   25  import type { MappingMode, MappingStatus } from "@/types/mapping";
   26  import type { PerceptionSnapshot } from "@/types/perception";
   27  import type { PerceptionFunctionKey, PerceptionRuntimeStatus } from "@/types/perceptionRuntime";
   28  import type { KnownPeople, KnownPerson } from "@/types/faces";
   29  import type { SafetySnapshot } from "@/types/safety";
   30  import type { SensorSnapshot } from "@/types/sensors";
   31  import type { ActiveRobotResponse, RobotDescriptor, RobotId } from "@/types/robots";
   32  
   33  const BASE = (import.meta.env.VITE_BACKEND_URL as string | undefined)?.replace(/\/$/, "") ?? "";
   34  
   35  export type SimulationMotion = "automatic" | "manual" | "forward" | "backward" | "left" | "right" | "stop";
   36  
   37  export type SimulationView = "gazebo" | "rviz" | "physical-rviz";
   38  export type SimulationStatus = Record<SimulationView, boolean> & {
   39    robot: {
   40      activity: string;
   41      position: [number, number, number];
   42      heading_deg: number;
   43      speed_mps: number;
   44      sim_seconds: number;
   45      automatic: boolean | null;
   46    } | null;
   47  };
   48  
   49  export function simulationStreamUrl(view: SimulationView): string {
   50    return `${BASE}/api/simulation/${view}/stream.mjpg`;
   51  }
   52  const TIMEOUT_MS = 5000;
   53  
   54  export class ApiError extends Error {
   55    readonly status: number | null;
   56    /** Common error code (Stage 06), null for network errors and non-API bodies. */
   57    readonly code: ErrorCode | null;
   58    readonly robotId: ApiErrorBody["robot_id"];
   59    readonly retryable: boolean;
   60    /** Structured details of the common error body (e.g. rejected configuration values), null when none. */
   61    readonly details: Record<string, unknown> | null;
   62  
   63    constructor(message: string, status: number | null, body?: ApiErrorBody) {
   64      super(message);
   65      this.name = "ApiError";
   66      this.status = status;
   67      this.code = body?.code ?? null;
   68      this.robotId = body?.robot_id ?? null;
   69      this.details = (body?.details as Record<string, unknown> | undefined) ?? null;
   70      // Network errors and timeouts may succeed on retry.
   71      this.retryable = body ? body.retryable : status === null;
   72    }
   73  }
   74  
   75  /** The common error body `{code, message, ...}` (Stage 06), if `detail` is one. */
   76  function errorBody(detail: unknown): ApiErrorBody | undefined {
   77    if (detail && typeof detail === "object" && !Array.isArray(detail) && "code" in detail && "message" in detail) {
   78      const body = detail as ApiErrorBody;
   79      if (typeof body.code === "string" && typeof body.message === "string") return body;
   80    }
   81    return undefined;
   82  }
   83  
   84  function describeDetail(detail: unknown): string {
   85    if (typeof detail === "string") return detail;
   86    // Common error body: {code, message, robot_id, retryable, details}.
   87    if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
   88      return detail.message;
   89    }
   90    if (Array.isArray(detail)) {
   91      return detail
   92        .map((d) => (typeof d === "object" && d && "msg" in d ? String((d as { msg: unknown }).msg) : String(d)))
   93        .join("; ");
   94    }
   95    return "Request failed";
   96  }
   97  
   98  async function request<T>(path: string, init?: RequestInit): Promise<T> {
   99    const controller = new AbortController();
  100    const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
  101    let response: Response;
  102    try {
  103      response = await fetch(`${BASE}${path}`, {
  104        ...init,
  105        signal: controller.signal,
  106        headers: { "Content-Type": "application/json", ...init?.headers },
  107      });
  108    } catch (err) {
  109      const aborted = err instanceof DOMException && err.name === "AbortError";
  110      throw new ApiError(aborted ? `Timed out after ${TIMEOUT_MS} ms` : "Backend unreachable", null);
  111    } finally {
  112      clearTimeout(timer);
  113    }
  114    if (!response.ok) {
  115      let message = `HTTP ${response.status}`;
  116      let common: ApiErrorBody | undefined;
  117      try {
  118        const body: unknown = await response.json();
  119        if (body && typeof body === "object" && "detail" in body) {
  120          const detail = (body as { detail: unknown }).detail;
  121          message = describeDetail(detail);
  122          common = errorBody(detail);
  123        }
  124      } catch {
  125        /* non-JSON error body */
  126      }
  127      throw new ApiError(message, response.status, common);
  128    }
  129    return (await response.json()) as T;
  130  }
  131  
  132  const post = <T>(path: string, body?: unknown) =>
  133    request<T>(path, { method: "POST", body: body === undefined ? undefined : JSON.stringify(body) });
  134  
  135  export type TeleopCommand = "deadman" | "execute-request" | "cmd-vel" | "stop";
  136  
  137  /** Teleop commands bound to one robot (`api.teleop(robotId)`). */
  138  export interface TeleopClient {
  139    readonly robotId: RobotId;
  140    deadman: (held: boolean) => Promise<CommandResult>;
  141    executeRequest: (requested: boolean) => Promise<CommandResult>;
  142    cmdVel: (vx: number, vy: number, vyaw: number) => Promise<CommandResult>;
  143    stop: () => Promise<CommandResult>;
  144  }
  145  
  146  /**
  147   * Robot-scoped clients name a real robot. Commands must (Stage 06: `active`
  148   * is accepted for reads only); the clients also never read through `active`,
  149   * so a response is always about the robot that was asked.
  150   */
  151  const NOT_A_ROBOT_TARGET = new Set(["", "active"]);
  152  
  153  /** Runs `send` for an explicitly named robot; refuses `active` without a request. */
  154  function forRobot<T>(robotId: RobotId, send: () => Promise<T>): Promise<T> {
  155    if (NOT_A_ROBOT_TARGET.has(robotId)) {
  156      const message = "Commands must name their target robot; 'active' is accepted for reads only";
  157      return Promise.reject(
  158        new ApiError(message, null, {
  159          code: "EXPLICIT_ROBOT_REQUIRED",
  160          message,
  161          robot_id: null,
  162          retryable: false,
  163          details: { robot_id: robotId },
  164        }),
  165      );
  166    }
  167    return send();
  168  }
  169  
  170  const robotUrl = (robotId: RobotId, path: string) => `/api/robots/${encodeURIComponent(robotId)}/${path}`;
  171  
  172  /** The canonical robot-scoped route of a teleop command (Stage 14). */
  173  export function teleopCommandUrl(robotId: RobotId, command: TeleopCommand): string {
  174    return robotUrl(robotId, `teleop/${command}`);
  175  }
  176  
  177  function teleopCommand(robotId: RobotId, command: TeleopCommand, body?: unknown): Promise<CommandResult> {
  178    return forRobot(robotId, () => post<CommandResult>(teleopCommandUrl(robotId, command), body));
  179  }
  180  
  181  /** Motion catalog, requests and log of one robot (`api.motions(robotId)`, Stage 15). */
  182  export interface MotionsClient {
  183    readonly robotId: RobotId;
  184    catalog: () => Promise<MotionCatalog>;
  185    log: (limit?: number) => Promise<MotionRequestRecord[]>;
  186    status: () => Promise<MotionStatus>;
  187    request: (actionId: string, mode?: MotionMode, closure?: number, requestId?: string) => Promise<MotionRequestRecord>;
  188  }
  189  
  190  /** The canonical robot-scoped motion routes (Stage 15). */
  191  export const motionUrls = {
  192    catalog: (robotId: RobotId) => robotUrl(robotId, "motions/catalog"),
  193    log: (robotId: RobotId, limit: number) => robotUrl(robotId, `motions/log?limit=${limit}`),
  194    status: (robotId: RobotId) => robotUrl(robotId, "motions/status"),
  195    request: (robotId: RobotId, actionId: string) => robotUrl(robotId, `motions/${encodeURIComponent(actionId)}/request`),
  196  };
  197  
  198  /** The canonical robot-scoped sensor route (Stage 23). */
  199  export const sensorsUrl = (robotId: RobotId) => robotUrl(robotId, "sensors");
  200  /** The canonical robot-scoped safety status route (Stage 24, read-only). */
  201  export const safetyUrl = (robotId: RobotId) => robotUrl(robotId, "safety");
  202  /** The canonical robot-scoped perception route (Stage 25, read-only). */
  203  export const perceptionUrl = (robotId: RobotId) => robotUrl(robotId, "perception");
  204  export const camerasUrl = (robotId: RobotId) => robotUrl(robotId, "cameras");
  205  /** The robot's microphone; `monitor` holds a capture session on the robot while it is read. */
  206  export const audioUrl = (robotId: RobotId, monitor: boolean) => `${robotUrl(robotId, "audio")}${monitor ? "?monitor=true" : ""}`;
  207  /** The dashboard's own perception functions (status + switching): `GET` / `PUT`. */
  208  export const perceptionRuntimeUrl = (robotId: RobotId) => robotUrl(robotId, "perception/runtime");
  209  
  210  /** Perception functions of one robot (`api.perceptionRuntime(robotId)`): the id is fixed, never `active`. */
  211  export interface PerceptionRuntimeClient {
  212    readonly robotId: RobotId;
  213    status: () => Promise<PerceptionRuntimeStatus>;
  214    /** Switch functions on (true) / off (false); keys left out keep their state. */
  215    configure: (functions: Partial<Record<PerceptionFunctionKey, boolean>>) => Promise<PerceptionRuntimeStatus>;
  216  }
  217  
  218  /**
  219   * The latest frame of a RAW camera stream (Teleop panels): the robot's pixel
  220   * bytes and the response headers that describe them (X-Frame-Seq, X-Image-*).
  221   * `url` is the stream's `frame_url` from `api.cameras`. Null when no frame is available.
  222   */
  223  export async function fetchCameraFrame(url: string): Promise<{ headers: Headers; data: ArrayBuffer } | null> {
  224    const resp = await fetch(url, { cache: "no-store" });
  225    if (!resp.ok) return null;
  226    return { headers: resp.headers, data: await resp.arrayBuffer() };
  227  }
  228  /** RTAB-Map mapping run by the dashboard (Navigation page): status, start / stop, saved maps. */
  229  export const mappingUrls = {
  230    status: (robotId: RobotId) => robotUrl(robotId, "navigation/mapping"),
  231    map: (robotId: RobotId, name: string) => robotUrl(robotId, `navigation/maps/${encodeURIComponent(name)}`),
  232  };
  233  
  234  /** Mapping of one robot (`api.mapping(robotId)`): the id is fixed, never `active`. Reads the robot's sensors only. */
  235  export interface MappingClient {
  236    readonly robotId: RobotId;
  237    status: () => Promise<MappingStatus>;
  238    /** Start a new map, or continue the working map (or the saved map `map`). */
  239    start: (mode: MappingMode, map?: string) => Promise<MappingStatus>;
  240    /** Stop: RTAB-Map writes its database, then exits. */
  241    stop: () => Promise<MappingStatus>;
  242    /** Save the stopped working map under `name`. */
  243    save: (name: string) => Promise<MappingStatus>;
  244    remove: (name: string) => Promise<MappingStatus>;
  245  }
  246  
  247  /**
  248   * Occupancy grid cells (one byte per cell) at `url` (a status `grid.url` or a saved map's
  249   * `grid_url`), with the response headers that describe them (X-Robot-Id, X-Map-*). Null when absent.
  250   */
  251  export async function fetchMapGrid(url: string): Promise<{ headers: Headers; data: ArrayBuffer } | null> {
  252    const resp = await fetch(`${BASE}${url}`, { cache: "no-store" });
  253    if (!resp.ok) return null;
  254    return { headers: resp.headers, data: await resp.arrayBuffer() };
  255  }
  256  
  257  /** The canonical robot-scoped manipulation routes (Stage 27). */
  258  export const manipulationUrls = {
  259    state: (robotId: RobotId) => robotUrl(robotId, "manipulation"),
  260    request: (robotId: RobotId) => robotUrl(robotId, "manipulation/request"),
  261  };
  262  
  263  /** Manipulation of one robot (`api.manipulation(robotId)`, Stage 27): the id is fixed, never `active`. */
  264  export interface ManipulationClient {
  265    readonly robotId: RobotId;
  266    state: () => Promise<ManipulationSnapshot>;
  267    /** One action of that robot's manipulation catalog, in an explicit mode. */
  268    request: (actionId: string, mode: MotionMode, closure?: number, requestId?: string) => Promise<MotionRequestRecord>;
  269  }
  270  
  271  /** The canonical robot-scoped AI routes (Stage 28). */
  272  export const aiUrls = {
  273    context: (robotId: RobotId) => robotUrl(robotId, "ai/context"),
  274    conversation: (robotId: RobotId) => robotUrl(robotId, "ai/conversation"),
  275    tasks: (robotId: RobotId) => robotUrl(robotId, "ai/tasks"),
  276    run: (robotId: RobotId, taskId: string) => robotUrl(robotId, `ai/tasks/${encodeURIComponent(taskId)}/run`),
  277    cancel: (robotId: RobotId, taskId: string) => robotUrl(robotId, `ai/tasks/${encodeURIComponent(taskId)}/cancel`),
  278  };
  279  
  280  /** AI of one robot (`api.ai(robotId)`, Stage 28): the id is fixed, never `active`. */
  281  export interface AiClient {
  282    readonly robotId: RobotId;
  283    context: () => Promise<AiContext>;
  284    conversation: () => Promise<AiState>;
  285    tasks: () => Promise<TaskList>;
  286    /** Plan a task for this robot; nothing runs. Modes the page offers: software only. */
  287    propose: (intent: string, mode: "dry_run" | "simulate") => Promise<Task>;
  288    run: (taskId: string) => Promise<Task>;
  289    cancel: (taskId: string) => Promise<Task>;
  290  }
  291  
  292  /** Recorded-session replay routes (Stage 29): reads plus a data-only import; never a command. */
  293  export const replayUrls = {
  294    sessions: () => "/api/replay/sessions",
  295    state: (sessionId: string, offsetNs: number) =>
  296      `/api/replay/sessions/${encodeURIComponent(sessionId)}/state?offset_ns=${Math.max(0, Math.round(offsetNs))}`,
  297    import: () => "/api/replay/import",
  298  };
  299  
  300  /** Filters of the log query (Stage 30); empty values are left out. `robot_id` "global" = entries of no robot. */
  301  export interface LogQuery {
  302    limit?: number;
  303    min_severity?: Severity;
  304    robot_id?: string;
  305    category?: LogCategory;
  306    subsystem?: string;
  307    search?: string;
  308    request_id?: string;
  309    task_id?: string;
  310    session_id?: string;
  311    before_seq?: number;
  312  }
  313  
  314  export function logQueryUrl(query: LogQuery): string {
  315    const params = new URLSearchParams();
  316    for (const [k, v] of Object.entries(query)) if (v !== undefined && v !== "" && v !== null) params.set(k, String(v));
  317    const qs = params.toString();
  318    return qs ? `/api/logs?${qs}` : "/api/logs";
  319  }
  320  
  321  export const api = {
  322    /** Recorded sessions (Stage 29). Sessions belong to the robot that recorded them, never the active one. */
  323    replay: {
  324      sessions: () => request<ReplaySessionList>(replayUrls.sessions()),
  325      state: (sessionId: string, offsetNs: number) => request<ReplayState>(replayUrls.state(sessionId, offsetNs)),
  326      import: (fileName: string, content: string, robotId?: RobotId) =>
  327        post<ReplayImportResult>(replayUrls.import(), { file_name: fileName, content, ...(robotId ? { robot_id: robotId } : {}) }),
  328    },
  329    /** AI context, conversation and tasks of one explicitly named robot (Stage 28). */
  330    ai: (robotId: RobotId): AiClient => ({
  331      robotId,
  332      context: () => forRobot(robotId, () => request<AiContext>(aiUrls.context(robotId))),
  333      conversation: () => forRobot(robotId, () => request<AiState>(aiUrls.conversation(robotId))),
  334      tasks: () => forRobot(robotId, () => request<TaskList>(aiUrls.tasks(robotId))),
  335      propose: (intent: string, mode: "dry_run" | "simulate") => forRobot(robotId, () => post<Task>(aiUrls.tasks(robotId), { intent, mode })),
  336      run: (taskId: string) => forRobot(robotId, () => post<Task>(aiUrls.run(robotId, taskId))),
  337      cancel: (taskId: string) => forRobot(robotId, () => post<Task>(aiUrls.cancel(robotId, taskId))),
  338    }),
  339    health: () => request<HealthResponse>("/api/health"),
  340    simulationStatus: () => request<SimulationStatus>("/api/simulation/status", { cache: "no-store" }),
  341    simulationMotion: (command: SimulationMotion) => post<{ accepted: boolean }>("/api/simulation/motion", { command }),
  342    simulationTask: () => request<{ task: string; message: string; database: string; observations: string; landmarks: string; accepting_tasks: boolean } | null>("/api/simulation/task", { cache: "no-store" }),
  343    submitSimulationTask: (text: string) => post<{ accepted: boolean }>("/api/simulation/task", { text }),
  344    status: () => request<DashboardSnapshot>("/api/status"),
  345    config: () => request<DashboardConfig>("/api/config"),
  346    /** Robot-neutral configuration (Stage 31): schema with sources, mutability and protected facts. */
  347    configSchema: () => request<ConfigView>("/api/config/schema"),
  348    /** Change editable fields from a named revision (all or nothing; a stale revision is 409). */
  349    configChange: (expectedRevision: number, values: Record<string, ConfigValue>) =>
  350      request<ConfigChangeResult>("/api/config/values", { method: "PATCH", body: JSON.stringify({ expected_revision: expectedRevision, values }) }),
  351    /** Stage 32: safe persisted settings (no secrets, runtime facts or safety state). */
  352    configExport: () => request<ConfigExport>("/api/config/export"),
  353    /** What an import would change and refuse; changes nothing. */
  354    configImportPreview: (content: string) => post<ConfigImportPreview>("/api/config/import/preview", { content }),
  355    /** Apply a previewed import from a named revision: all or nothing. */
  356    configImportApply: (content: string, expectedRevision: number) =>
  357      post<ConfigChangeResult>("/api/config/import/apply", { content, expected_revision: expectedRevision }),
  358    /** Restore the previous persisted configuration from a named revision. */
  359    configRollback: (expectedRevision: number) => post<ConfigChangeResult>("/api/config/rollback", { expected_revision: expectedRevision }),
  360    logs: (afterSeq = 0) => request<LogEntry[]>(`/api/logs?after_seq=${afterSeq}`),
  361    /** Filtered, bounded log query (Stage 30): `seq` ascending, the newest `limit` matches. */
  362    logQuery: (query: LogQuery) => request<LogEntry[]>(logQueryUrl(query)),
  363    /** A robot project's own audit records, read-only (Stage 30). */
  364    audit: (robotId: RobotId, limit = 200) => forRobot(robotId, () => request<NativeAudit>(robotUrl(robotId, `audit?limit=${limit}`))),
  365    /**
  366     * Teleop commands for one explicitly named robot (Stage 14): every request
  367     * goes to `/api/robots/{robotId}/teleop/...`. The id is fixed when the
  368     * client is created, so a request built for one robot is never retargeted.
  369     */
  370    teleop: (robotId: RobotId): TeleopClient => ({
  371      robotId,
  372      deadman: (held: boolean) => teleopCommand(robotId, "deadman", { held }),
  373      executeRequest: (requested: boolean) => teleopCommand(robotId, "execute-request", { requested }),
  374      cmdVel: (vx: number, vy: number, vyaw: number) => teleopCommand(robotId, "cmd-vel", { vx, vy, vyaw }),
  375      stop: () => teleopCommand(robotId, "stop"),
  376    }),
  377    /**
  378     * Motions of one explicitly named robot (Stage 15): catalog, requests,
  379     * log and status (Stage 16) at `/api/robots/{robotId}/motions/...`. The id is fixed
  380     * when the client is created, so a request is never retargeted.
  381     */
  382    motions: (robotId: RobotId): MotionsClient => ({
  383      robotId,
  384      catalog: () => forRobot(robotId, () => request<MotionCatalog>(motionUrls.catalog(robotId))),
  385      log: (limit = 50) => forRobot(robotId, () => request<MotionRequestRecord[]>(motionUrls.log(robotId, limit))),
  386      status: () => forRobot(robotId, () => request<MotionStatus>(motionUrls.status(robotId))),
  387      request: (actionId: string, mode: MotionMode = "dry_run", closure?: number, requestId?: string) =>
  388        forRobot(robotId, () =>
  389          post<MotionRequestRecord>(motionUrls.request(robotId, actionId), {
  390            mode,
  391            ...(closure === undefined ? {} : { closure }),
  392            ...(requestId === undefined ? {} : { request_id: requestId }),
  393          }),
  394        ),
  395    }),
  396    /**
  397     * Sensors of one explicitly named robot in the common model (Stage 23). Never
  398     * read through `active`, so the response is about the robot that was asked.
  399     */
  400    sensors: (robotId: RobotId) => forRobot(robotId, () => request<SensorSnapshot>(sensorsUrl(robotId))),
  401    /** Safety status of one explicitly named robot (Stage 24): a read; nothing on it can be changed. */
  402    safety: (robotId: RobotId) => forRobot(robotId, () => request<SafetySnapshot>(safetyUrl(robotId))),
  403    /** Perception outputs of one explicitly named robot (Stage 25): display only. */
  404    perception: (robotId: RobotId) => forRobot(robotId, () => request<PerceptionSnapshot>(perceptionUrl(robotId))),
  405    /** Camera streams of one explicitly named robot (Teleop panels): state only; images come over MJPEG. */
  406    cameras: (robotId: RobotId) => forRobot(robotId, () => request<CameraList>(camerasUrl(robotId))),
  407    /** Microphone of one explicitly named robot: state and level; `monitor` keeps its capture session open. */
  408    audio: (robotId: RobotId, monitor = false) => forRobot(robotId, () => request<AudioStatus>(audioUrl(robotId, monitor))),
  409    /** The dashboard's own perception functions for one explicitly named robot: only those switched on run. */
  410    perceptionRuntime: (robotId: RobotId): PerceptionRuntimeClient => ({
  411      robotId,
  412      status: () => forRobot(robotId, () => request<PerceptionRuntimeStatus>(perceptionRuntimeUrl(robotId))),
  413      configure: (functions) =>
  414        forRobot(robotId, () => request<PerceptionRuntimeStatus>(perceptionRuntimeUrl(robotId), { method: "PUT", body: JSON.stringify({ functions }) })),
  415    }),
  416    /** RTAB-Map mapping for one explicitly named robot (Navigation page). */
  417    mapping: (robotId: RobotId): MappingClient => {
  418      const put = (body: unknown) => request<MappingStatus>(mappingUrls.status(robotId), { method: "PUT", body: JSON.stringify(body) });
  419      return {
  420        robotId,
  421        status: () => forRobot(robotId, () => request<MappingStatus>(mappingUrls.status(robotId))),
  422        start: (mode, map) => forRobot(robotId, () => put({ run: true, mode, ...(map ? { map } : {}) })),
  423        stop: () => forRobot(robotId, () => put({ run: false })),
  424        save: (name) => forRobot(robotId, () => request<MappingStatus>(mappingUrls.map(robotId, name), { method: "PUT" })),
  425        remove: (name) => forRobot(robotId, () => request<MappingStatus>(mappingUrls.map(robotId, name), { method: "DELETE" })),
  426      };
  427    },
  428    /** Manipulation state and high-level requests of one explicitly named robot (Stage 27). */
  429    manipulation: (robotId: RobotId): ManipulationClient => ({
  430      robotId,
  431      state: () => forRobot(robotId, () => request<ManipulationSnapshot>(manipulationUrls.state(robotId))),
  432      request: (actionId: string, mode: MotionMode, closure?: number, requestId?: string) =>
  433        forRobot(robotId, () =>
  434          post<MotionRequestRecord>(manipulationUrls.request(robotId), {
  435            action_id: actionId,
  436            mode,
  437            ...(closure === undefined ? {} : { closure }),
  438            ...(requestId === undefined ? {} : { request_id: requestId }),
  439          }),
  440        ),
  441    }),
  442    /** Known people of face recognition (dashboard data, not a robot command): rename, merge, delete. */
  443    faces: {
  444      list: () => request<KnownPeople>("/api/faces"),
  445      rename: (personId: number, name: string) =>
  446        request<KnownPerson>(`/api/faces/people/${personId}`, { method: "PATCH", body: JSON.stringify({ name }) }),
  447      merge: (personId: number, into: number) => post<KnownPerson>(`/api/faces/people/${personId}/merge`, { into }),
  448      deletePerson: (personId: number) => request<KnownPeople>(`/api/faces/people/${personId}`, { method: "DELETE" }),
  449      deleteSample: (sampleId: number) => request<KnownPeople>(`/api/faces/samples/${sampleId}`, { method: "DELETE" }),
  450      setAutoSave: (on: boolean) => request<KnownPeople>("/api/faces/settings", { method: "PUT", body: JSON.stringify({ auto_save: on }) }),
  451    },
  452    /** Multi-robot registry (metadata only: never starts a robot runtime). */
  453    robots: {
  454      list: () => request<RobotDescriptor[]>("/api/robots"),
  455      active: () => request<ActiveRobotResponse>("/api/robots/active"),
  456      select: (id: RobotId) => post<ActiveRobotResponse>(`/api/robots/active/${encodeURIComponent(id)}`),
  457    },
  458  };
  459  
  460  export function telemetrySocketUrl(): string {
  461    const override = import.meta.env.VITE_WS_URL as string | undefined;
  462    if (override) return override;
  463    if (BASE) return `${BASE.replace(/^http/, "ws")}/ws/telemetry`;
  464    const scheme = window.location.protocol === "https:" ? "wss:" : "ws:";
  465    return `${scheme}//${window.location.host}/ws/telemetry`;
  466  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Typed REST client. All paths are relative (/api/...) and reach the backend | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * through the Vite proxy in development or the same origin in production. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * Override with the VITE_BACKEND_URL build-time variable if needed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import type { AiState } from "@/types/ai"; | Statement / continuation | Contributes import type { AiState } from "@/types/ai"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { AudioStatus } from "@/types/audio"; | Statement / continuation | Contributes import type { AudioStatus } from "@/types/audio"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { CameraList } from "@/types/cameras"; | Statement / continuation | Contributes import type { CameraList } from "@/types/cameras"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { | Statement / continuation | Contributes import type { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | CommandResult, | Statement / continuation | Contributes CommandResult, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | DashboardConfig, | Statement / continuation | Contributes DashboardConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | DashboardSnapshot, | Statement / continuation | Contributes DashboardSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | HealthResponse, | Statement / continuation | Contributes HealthResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | LogCategory, | Statement / continuation | Contributes LogCategory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | LogEntry, | Statement / continuation | Contributes LogEntry, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | NativeAudit, | Statement / continuation | Contributes NativeAudit, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | Severity, | Statement / continuation | Contributes Severity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | } from "@/types/api"; | Statement / continuation | Contributes } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | import type { ApiErrorBody, ErrorCode } from "@/types/common"; | Statement / continuation | Contributes import type { ApiErrorBody, ErrorCode } from "@/types/common"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | import type { MotionCatalog, MotionMode, MotionRequestRecord, MotionStatus } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionCatalog, MotionMode, MotionRequestRecord, MotionStatus } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | import type { AiContext, Task, TaskList } from "@/types/aiTasks"; | Statement / continuation | Contributes import type { AiContext, Task, TaskList } from "@/types/aiTasks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | import type { ConfigChangeResult, ConfigExport, ConfigImportPreview, ConfigValue, ConfigView } from "@/types/config"; | Statement / continuation | Contributes import type { ConfigChangeResult, ConfigExport, ConfigImportPreview, ConfigValue, ConfigView } from "@/types/config"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | import type { ManipulationSnapshot } from "@/types/manipulation"; | Statement / continuation | Contributes import type { ManipulationSnapshot } from "@/types/manipulation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | import type { ReplayImportResult, ReplaySessionList, ReplayState } from "@/types/replay"; | Statement / continuation | Contributes import type { ReplayImportResult, ReplaySessionList, ReplayState } from "@/types/replay"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | import type { MappingMode, MappingStatus } from "@/types/mapping"; | Statement / continuation | Contributes import type { MappingMode, MappingStatus } from "@/types/mapping"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | import type { PerceptionSnapshot } from "@/types/perception"; | Statement / continuation | Contributes import type { PerceptionSnapshot } from "@/types/perception"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | import type { PerceptionFunctionKey, PerceptionRuntimeStatus } from "@/types/perceptionRuntime"; | Statement / continuation | Contributes import type { PerceptionFunctionKey, PerceptionRuntimeStatus } from "@/types/perceptionRuntime"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | import type { KnownPeople, KnownPerson } from "@/types/faces"; | Statement / continuation | Contributes import type { KnownPeople, KnownPerson } from "@/types/faces"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | import type { SafetySnapshot } from "@/types/safety"; | Statement / continuation | Contributes import type { SafetySnapshot } from "@/types/safety"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | import type { SensorSnapshot } from "@/types/sensors"; | Statement / continuation | Contributes import type { SensorSnapshot } from "@/types/sensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | import type { ActiveRobotResponse, RobotDescriptor, RobotId } from "@/types/robots"; | Statement / continuation | Contributes import type { ActiveRobotResponse, RobotDescriptor, RobotId } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | const BASE = (import.meta.env.VITE_BACKEND_URL as string \| undefined)?.replace(/\\/$/, "") ?? ""; | Assignment / declaration | Sets or initializes state with const BASE = (import.meta.env.VITE_BACKEND_URL as string \| undefined)?.replace(/\\/$/, "") ?? "";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | export type SimulationMotion = "automatic" \| "manual" \| "forward" \| "backward" \| "left" \| "right" \| "stop"; | Assignment / declaration | Sets or initializes state with export type SimulationMotion = "automatic" \| "manual" \| "forward" \| "backward" \| "left" \| "right" \| "stop";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | export type SimulationView = "gazebo" \| "rviz" \| "physical-rviz"; | Assignment / declaration | Sets or initializes state with export type SimulationView = "gazebo" \| "rviz" \| "physical-rviz";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | export type SimulationStatus = Record&lt;SimulationView, boolean&gt; & { | Assignment / declaration | Sets or initializes state with export type SimulationStatus = Record&lt;SimulationView, boolean&gt; & {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | robot: { | Statement / continuation | Contributes robot: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | activity: string; | Statement / continuation | Contributes activity: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | position: [number, number, number]; | Statement / continuation | Contributes position: [number, number, number]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | heading_deg: number; | Statement / continuation | Contributes heading_deg: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | speed_mps: number; | Statement / continuation | Contributes speed_mps: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | sim_seconds: number; | Statement / continuation | Contributes sim_seconds: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | automatic: boolean \| null; | Statement / continuation | Contributes automatic: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | } \| null; | Statement / continuation | Contributes } \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | export function simulationStreamUrl(view: SimulationView): string { | Type, namespace or function declaration | Introduces export function simulationStreamUrl(view: SimulationView): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 50 | return `${BASE}/api/simulation/${view}/stream.mjpg`; | Control transfer | Executes return `${BASE}/api/simulation/${view}/stream.mjpg`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | const TIMEOUT_MS = 5000; | Assignment / declaration | Sets or initializes state with const TIMEOUT_MS = 5000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | export class ApiError extends Error { | Statement / continuation | Contributes export class ApiError extends Error { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | readonly status: number \| null; | Statement / continuation | Contributes readonly status: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | /** Common error code (Stage 06), null for network errors and non-API bodies. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | readonly code: ErrorCode \| null; | Statement / continuation | Contributes readonly code: ErrorCode \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | readonly robotId: ApiErrorBody["robot_id"]; | Statement / continuation | Contributes readonly robotId: ApiErrorBody["robot_id"]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | readonly retryable: boolean; | Statement / continuation | Contributes readonly retryable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | /** Structured details of the common error body (e.g. rejected configuration values), null when none. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | readonly details: Record&lt;string, unknown&gt; \| null; | Statement / continuation | Contributes readonly details: Record&lt;string, unknown&gt; \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | constructor(message: string, status: number \| null, body?: ApiErrorBody) { | Call, signature or argument list | Uses constructor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | constructor |
| 64 | super(message); | Call, signature or argument list | Uses super in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | super |
| 65 | this.name = "ApiError"; | Assignment / declaration | Sets or initializes state with this.name = "ApiError";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | this.status = status; | Assignment / declaration | Sets or initializes state with this.status = status;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | this.code = body?.code ?? null; | Assignment / declaration | Sets or initializes state with this.code = body?.code ?? null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | this.robotId = body?.robot_id ?? null; | Assignment / declaration | Sets or initializes state with this.robotId = body?.robot_id ?? null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | this.details = (body?.details as Record&lt;string, unknown&gt; \| undefined) ?? null; | Assignment / declaration | Sets or initializes state with this.details = (body?.details as Record&lt;string, unknown&gt; \| undefined) ?? null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | // Network errors and timeouts may succeed on retry. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | this.retryable = body ? body.retryable : status === null; | Assignment / declaration | Sets or initializes state with this.retryable = body ? body.retryable : status === null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | /** The common error body `{code, message, ...}` (Stage 06), if `detail` is one. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | function errorBody(detail: unknown): ApiErrorBody \| undefined { | Call, signature or argument list | Uses errorBody in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | errorBody |
| 77 | if (detail && typeof detail === "object" && !Array.isArray(detail) && "code" in detail && "message" in detail) { | Branch, loop or handler | Controls the following block with if (detail && typeof detail === "object" && !Array.isArray(detail) && "code" in detail && "message" in detail) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 78 | const body = detail as ApiErrorBody; | Assignment / declaration | Sets or initializes state with const body = detail as ApiErrorBody;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | if (typeof body.code === "string" && typeof body.message === "string") return body; | Branch, loop or handler | Controls the following block with if (typeof body.code === "string" && typeof body.message === "string") return body;. | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | return undefined; | Control transfer | Executes return undefined; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | function describeDetail(detail: unknown): string { | Call, signature or argument list | Uses describeDetail in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describeDetail |
| 85 | if (typeof detail === "string") return detail; | Branch, loop or handler | Controls the following block with if (typeof detail === "string") return detail;. | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | // Common error body: {code, message, robot_id, retryable, details}. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") { | Branch, loop or handler | Controls the following block with if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 88 | return detail.message; | Control transfer | Executes return detail.message; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | if (Array.isArray(detail)) { | Branch, loop or handler | Controls the following block with if (Array.isArray(detail)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | return detail | Control transfer | Executes return detail to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 92 | .map((d) =&gt; (typeof d === "object" && d && "msg" in d ? String((d as { msg: unknown }).msg) : String(d))) | Call, signature or argument list | Uses .map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .map |
| 93 | .join("; "); | Call, signature or argument list | Uses .join in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .join |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | return "Request failed"; | Control transfer | Executes return "Request failed"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | async function request&lt;T&gt;(path: string, init?: RequestInit): Promise&lt;T&gt; { | Call, signature or argument list | Uses T&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | T&gt; |
| 99 | const controller = new AbortController(); | Assignment / declaration | Sets or initializes state with const controller = new AbortController();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | const timer = setTimeout(() =&gt; controller.abort(), TIMEOUT_MS); | Assignment / declaration | Sets or initializes state with const timer = setTimeout(() =&gt; controller.abort(), TIMEOUT_MS);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | let response: Response; | Statement / continuation | Contributes let response: Response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | response = await fetch(`${BASE}${path}`, { | Assignment / declaration | Sets or initializes state with response = await fetch(`${BASE}${path}`, {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 104 | ...init, | Statement / continuation | Contributes ...init, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | signal: controller.signal, | Statement / continuation | Contributes signal: controller.signal, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | headers: { "Content-Type": "application/json", ...init?.headers }, | Statement / continuation | Contributes headers: { "Content-Type": "application/json", ...init?.headers }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 109 | const aborted = err instanceof DOMException && err.name === "AbortError"; | Assignment / declaration | Sets or initializes state with const aborted = err instanceof DOMException && err.name === "AbortError";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 | throw new ApiError(aborted ? `Timed out after ${TIMEOUT_MS} ms` : "Backend unreachable", null); | Control transfer | Executes throw new ApiError(aborted ? `Timed out after ${TIMEOUT_MS} ms` : "Backend unreachable", null); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 111 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | clearTimeout(timer); | Call, signature or argument list | Uses clearTimeout in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clearTimeout |
| 113 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | if (!response.ok) { | Branch, loop or handler | Controls the following block with if (!response.ok) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 115 | let message = `HTTP ${response.status}`; | Assignment / declaration | Sets or initializes state with let message = `HTTP ${response.status}`;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 | let common: ApiErrorBody \| undefined; | Statement / continuation | Contributes let common: ApiErrorBody \| undefined; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | const body: unknown = await response.json(); | Assignment / declaration | Sets or initializes state with const body: unknown = await response.json();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 119 | if (body && typeof body === "object" && "detail" in body) { | Branch, loop or handler | Controls the following block with if (body && typeof body === "object" && "detail" in body) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 120 | const detail = (body as { detail: unknown }).detail; | Assignment / declaration | Sets or initializes state with const detail = (body as { detail: unknown }).detail;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | message = describeDetail(detail); | Assignment / declaration | Sets or initializes state with message = describeDetail(detail);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | common = errorBody(detail); | Assignment / declaration | Sets or initializes state with common = errorBody(detail);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | } catch { | Statement / continuation | Contributes } catch { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | /* non-JSON error body */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | throw new ApiError(message, response.status, common); | Control transfer | Executes throw new ApiError(message, response.status, common); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | return (await response.json()) as T; | Control transfer | Executes return (await response.json()) as T; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | const post = &lt;T&gt;(path: string, body?: unknown) =&gt; | Assignment / declaration | Sets or initializes state with const post = &lt;T&gt;(path: string, body?: unknown) =&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 133 | request&lt;T&gt;(path, { method: "POST", body: body === undefined ? undefined : JSON.stringify(body) }); | Call, signature or argument list | Uses T&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | T&gt; |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | export type TeleopCommand = "deadman" \| "execute-request" \| "cmd-vel" \| "stop"; | Assignment / declaration | Sets or initializes state with export type TeleopCommand = "deadman" \| "execute-request" \| "cmd-vel" \| "stop";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | /** Teleop commands bound to one robot (`api.teleop(robotId)`). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | export interface TeleopClient { | Statement / continuation | Contributes export interface TeleopClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | readonly robotId: RobotId; | Statement / continuation | Contributes readonly robotId: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | deadman: (held: boolean) =&gt; Promise&lt;CommandResult&gt;; | Call, signature or argument list | Uses deadman: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | deadman: |
| 141 | executeRequest: (requested: boolean) =&gt; Promise&lt;CommandResult&gt;; | Call, signature or argument list | Uses executeRequest: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executeRequest: |
| 142 | cmdVel: (vx: number, vy: number, vyaw: number) =&gt; Promise&lt;CommandResult&gt;; | Call, signature or argument list | Uses cmdVel: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cmdVel: |
| 143 | stop: () =&gt; Promise&lt;CommandResult&gt;; | Call, signature or argument list | Uses stop: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop: |
| 144 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 | * Robot-scoped clients name a real robot. Commands must (Stage 06: `active` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | * is accepted for reads only); the clients also never read through `active`, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | * so a response is always about the robot that was asked. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | const NOT_A_ROBOT_TARGET = new Set(["", "active"]); | Assignment / declaration | Sets or initializes state with const NOT_A_ROBOT_TARGET = new Set(["", "active"]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | /** Runs `send` for an explicitly named robot; refuses `active` without a request. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | function forRobot&lt;T&gt;(robotId: RobotId, send: () =&gt; Promise&lt;T&gt;): Promise&lt;T&gt; { | Call, signature or argument list | Uses T&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | T&gt; |
| 155 | if (NOT_A_ROBOT_TARGET.has(robotId)) { | Branch, loop or handler | Controls the following block with if (NOT_A_ROBOT_TARGET.has(robotId)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 156 | const message = "Commands must name their target robot; 'active' is accepted for reads only"; | Assignment / declaration | Sets or initializes state with const message = "Commands must name their target robot; 'active' is accepted for reads only";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 157 | return Promise.reject( | Control transfer | Executes return Promise.reject( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 158 | new ApiError(message, null, { | Call, signature or argument list | Uses ApiError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApiError |
| 159 | code: "EXPLICIT_ROBOT_REQUIRED", | Statement / continuation | Contributes code: "EXPLICIT_ROBOT_REQUIRED", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | robot_id: null, | Statement / continuation | Contributes robot_id: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | retryable: false, | Statement / continuation | Contributes retryable: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | details: { robot_id: robotId }, | Statement / continuation | Contributes details: { robot_id: robotId }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | return send(); | Control transfer | Executes return send(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | const robotUrl = (robotId: RobotId, path: string) =&gt; `/api/robots/${encodeURIComponent(robotId)}/${path}`; | Assignment / declaration | Sets or initializes state with const robotUrl = (robotId: RobotId, path: string) =&gt; `/api/robots/${encodeURIComponent(robotId)}/${path}`;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | /** The canonical robot-scoped route of a teleop command (Stage 14). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | export function teleopCommandUrl(robotId: RobotId, command: TeleopCommand): string { | Type, namespace or function declaration | Introduces export function teleopCommandUrl(robotId: RobotId, command: TeleopCommand): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 174 | return robotUrl(robotId, `teleop/${command}`); | Control transfer | Executes return robotUrl(robotId, `teleop/${command}`); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 175 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | function teleopCommand(robotId: RobotId, command: TeleopCommand, body?: unknown): Promise&lt;CommandResult&gt; { | Call, signature or argument list | Uses teleopCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleopCommand |
| 178 | return forRobot(robotId, () =&gt; post&lt;CommandResult&gt;(teleopCommandUrl(robotId, command), body)); | Control transfer | Executes return forRobot(robotId, () =&gt; post&lt;CommandResult&gt;(teleopCommandUrl(robotId, command), body)); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | /** Motion catalog, requests and log of one robot (`api.motions(robotId)`, Stage 15). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | export interface MotionsClient { | Statement / continuation | Contributes export interface MotionsClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | readonly robotId: RobotId; | Statement / continuation | Contributes readonly robotId: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | catalog: () =&gt; Promise&lt;MotionCatalog&gt;; | Call, signature or argument list | Uses catalog: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catalog: |
| 185 | log: (limit?: number) =&gt; Promise&lt;MotionRequestRecord[]&gt;; | Call, signature or argument list | Uses log: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | log: |
| 186 | status: () =&gt; Promise&lt;MotionStatus&gt;; | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 187 | request: (actionId: string, mode?: MotionMode, closure?: number, requestId?: string) =&gt; Promise&lt;MotionRequestRecord&gt;; | Call, signature or argument list | Uses request: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | request: |
| 188 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | /** The canonical robot-scoped motion routes (Stage 15). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | export const motionUrls = { | Assignment / declaration | Sets or initializes state with export const motionUrls = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 192 | catalog: (robotId: RobotId) =&gt; robotUrl(robotId, "motions/catalog"), | Call, signature or argument list | Uses catalog: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catalog: |
| 193 | log: (robotId: RobotId, limit: number) =&gt; robotUrl(robotId, `motions/log?limit=${limit}`), | Assignment / declaration | Sets or initializes state with log: (robotId: RobotId, limit: number) =&gt; robotUrl(robotId, `motions/log?limit=${limit}`),. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 194 | status: (robotId: RobotId) =&gt; robotUrl(robotId, "motions/status"), | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 195 | request: (robotId: RobotId, actionId: string) =&gt; robotUrl(robotId, `motions/${encodeURIComponent(actionId)}/request`), | Call, signature or argument list | Uses request: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | request: |
| 196 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | /** The canonical robot-scoped sensor route (Stage 23). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | export const sensorsUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "sensors"); | Assignment / declaration | Sets or initializes state with export const sensorsUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "sensors");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 200 | /** The canonical robot-scoped safety status route (Stage 24, read-only). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 201 | export const safetyUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "safety"); | Assignment / declaration | Sets or initializes state with export const safetyUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "safety");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 | /** The canonical robot-scoped perception route (Stage 25, read-only). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 203 | export const perceptionUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "perception"); | Assignment / declaration | Sets or initializes state with export const perceptionUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "perception");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 204 | export const camerasUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "cameras"); | Assignment / declaration | Sets or initializes state with export const camerasUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "cameras");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 205 | /** The robot's microphone; `monitor` holds a capture session on the robot while it is read. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 206 | export const audioUrl = (robotId: RobotId, monitor: boolean) =&gt; `${robotUrl(robotId, "audio")}${monitor ? "?monitor=true" : ""}`; | Assignment / declaration | Sets or initializes state with export const audioUrl = (robotId: RobotId, monitor: boolean) =&gt; `${robotUrl(robotId, "audio")}${monitor ? "?monitor=true" : ""}`;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 | /** The dashboard's own perception functions (status + switching): `GET` / `PUT`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 208 | export const perceptionRuntimeUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "perception/runtime"); | Assignment / declaration | Sets or initializes state with export const perceptionRuntimeUrl = (robotId: RobotId) =&gt; robotUrl(robotId, "perception/runtime");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | /** Perception functions of one robot (`api.perceptionRuntime(robotId)`): the id is fixed, never `active`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | export interface PerceptionRuntimeClient { | Statement / continuation | Contributes export interface PerceptionRuntimeClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | readonly robotId: RobotId; | Statement / continuation | Contributes readonly robotId: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | status: () =&gt; Promise&lt;PerceptionRuntimeStatus&gt;; | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 214 | /** Switch functions on (true) / off (false); keys left out keep their state. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 215 | configure: (functions: Partial&lt;Record&lt;PerceptionFunctionKey, boolean&gt;&gt;) =&gt; Promise&lt;PerceptionRuntimeStatus&gt;; | Call, signature or argument list | Uses configure: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configure: |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 219 | * The latest frame of a RAW camera stream (Teleop panels): the robot's pixel | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 220 | * bytes and the response headers that describe them (X-Frame-Seq, X-Image-*). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 221 | * `url` is the stream's `frame_url` from `api.cameras`. Null when no frame is available. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 222 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 223 | export async function fetchCameraFrame(url: string): Promise&lt;{ headers: Headers; data: ArrayBuffer } \| null&gt; { | Call, signature or argument list | Uses fetchCameraFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | fetchCameraFrame |
| 224 | const resp = await fetch(url, { cache: "no-store" }); | Assignment / declaration | Sets or initializes state with const resp = await fetch(url, { cache: "no-store" });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 225 | if (!resp.ok) return null; | Branch, loop or handler | Controls the following block with if (!resp.ok) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 226 | return { headers: resp.headers, data: await resp.arrayBuffer() }; | Control transfer | Executes return { headers: resp.headers, data: await resp.arrayBuffer() }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 227 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | /** RTAB-Map mapping run by the dashboard (Navigation page): status, start / stop, saved maps. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 229 | export const mappingUrls = { | Assignment / declaration | Sets or initializes state with export const mappingUrls = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 230 | status: (robotId: RobotId) =&gt; robotUrl(robotId, "navigation/mapping"), | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 231 | map: (robotId: RobotId, name: string) =&gt; robotUrl(robotId, `navigation/maps/${encodeURIComponent(name)}`), | Call, signature or argument list | Uses map: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | map: |
| 232 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | /** Mapping of one robot (`api.mapping(robotId)`): the id is fixed, never `active`. Reads the robot's sensors only. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 | export interface MappingClient { | Statement / continuation | Contributes export interface MappingClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | readonly robotId: RobotId; | Statement / continuation | Contributes readonly robotId: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | status: () =&gt; Promise&lt;MappingStatus&gt;; | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 238 | /** Start a new map, or continue the working map (or the saved map `map`). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 239 | start: (mode: MappingMode, map?: string) =&gt; Promise&lt;MappingStatus&gt;; | Call, signature or argument list | Uses start: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | start: |
| 240 | /** Stop: RTAB-Map writes its database, then exits. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 241 | stop: () =&gt; Promise&lt;MappingStatus&gt;; | Call, signature or argument list | Uses stop: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop: |
| 242 | /** Save the stopped working map under `name`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 243 | save: (name: string) =&gt; Promise&lt;MappingStatus&gt;; | Call, signature or argument list | Uses save: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | save: |
| 244 | remove: (name: string) =&gt; Promise&lt;MappingStatus&gt;; | Call, signature or argument list | Uses remove: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remove: |
| 245 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | * Occupancy grid cells (one byte per cell) at `url` (a status `grid.url` or a saved map's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | * `grid_url`), with the response headers that describe them (X-Robot-Id, X-Map-*). Null when absent. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | export async function fetchMapGrid(url: string): Promise&lt;{ headers: Headers; data: ArrayBuffer } \| null&gt; { | Call, signature or argument list | Uses fetchMapGrid in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | fetchMapGrid |
| 252 | const resp = await fetch(`${BASE}${url}`, { cache: "no-store" }); | Assignment / declaration | Sets or initializes state with const resp = await fetch(`${BASE}${url}`, { cache: "no-store" });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 253 | if (!resp.ok) return null; | Branch, loop or handler | Controls the following block with if (!resp.ok) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 254 | return { headers: resp.headers, data: await resp.arrayBuffer() }; | Control transfer | Executes return { headers: resp.headers, data: await resp.arrayBuffer() }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 255 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | /** The canonical robot-scoped manipulation routes (Stage 27). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 258 | export const manipulationUrls = { | Assignment / declaration | Sets or initializes state with export const manipulationUrls = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 259 | state: (robotId: RobotId) =&gt; robotUrl(robotId, "manipulation"), | Call, signature or argument list | Uses state: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state: |
| 260 | request: (robotId: RobotId) =&gt; robotUrl(robotId, "manipulation/request"), | Call, signature or argument list | Uses request: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | request: |
| 261 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | /** Manipulation of one robot (`api.manipulation(robotId)`, Stage 27): the id is fixed, never `active`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 264 | export interface ManipulationClient { | Statement / continuation | Contributes export interface ManipulationClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | readonly robotId: RobotId; | Statement / continuation | Contributes readonly robotId: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | state: () =&gt; Promise&lt;ManipulationSnapshot&gt;; | Call, signature or argument list | Uses state: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state: |
| 267 | /** One action of that robot's manipulation catalog, in an explicit mode. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 268 | request: (actionId: string, mode: MotionMode, closure?: number, requestId?: string) =&gt; Promise&lt;MotionRequestRecord&gt;; | Call, signature or argument list | Uses request: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | request: |
| 269 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | /** The canonical robot-scoped AI routes (Stage 28). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | export const aiUrls = { | Assignment / declaration | Sets or initializes state with export const aiUrls = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 273 | context: (robotId: RobotId) =&gt; robotUrl(robotId, "ai/context"), | Call, signature or argument list | Uses context: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | context: |
| 274 | conversation: (robotId: RobotId) =&gt; robotUrl(robotId, "ai/conversation"), | Call, signature or argument list | Uses conversation: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | conversation: |
| 275 | tasks: (robotId: RobotId) =&gt; robotUrl(robotId, "ai/tasks"), | Call, signature or argument list | Uses tasks: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tasks: |
| 276 | run: (robotId: RobotId, taskId: string) =&gt; robotUrl(robotId, `ai/tasks/${encodeURIComponent(taskId)}/run`), | Call, signature or argument list | Uses run: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | run: |
| 277 | cancel: (robotId: RobotId, taskId: string) =&gt; robotUrl(robotId, `ai/tasks/${encodeURIComponent(taskId)}/cancel`), | Call, signature or argument list | Uses cancel: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cancel: |
| 278 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | /** AI of one robot (`api.ai(robotId)`, Stage 28): the id is fixed, never `active`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 281 | export interface AiClient { | Statement / continuation | Contributes export interface AiClient { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | readonly robotId: RobotId; | Statement / continuation | Contributes readonly robotId: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | context: () =&gt; Promise&lt;AiContext&gt;; | Call, signature or argument list | Uses context: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | context: |
| 284 | conversation: () =&gt; Promise&lt;AiState&gt;; | Call, signature or argument list | Uses conversation: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | conversation: |
| 285 | tasks: () =&gt; Promise&lt;TaskList&gt;; | Call, signature or argument list | Uses tasks: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tasks: |
| 286 | /** Plan a task for this robot; nothing runs. Modes the page offers: software only. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 287 | propose: (intent: string, mode: "dry_run" \| "simulate") =&gt; Promise&lt;Task&gt;; | Call, signature or argument list | Uses propose: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | propose: |
| 288 | run: (taskId: string) =&gt; Promise&lt;Task&gt;; | Call, signature or argument list | Uses run: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | run: |
| 289 | cancel: (taskId: string) =&gt; Promise&lt;Task&gt;; | Call, signature or argument list | Uses cancel: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cancel: |
| 290 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | /** Recorded-session replay routes (Stage 29): reads plus a data-only import; never a command. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 293 | export const replayUrls = { | Assignment / declaration | Sets or initializes state with export const replayUrls = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 294 | sessions: () =&gt; "/api/replay/sessions", | Call, signature or argument list | Uses sessions: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sessions: |
| 295 | state: (sessionId: string, offsetNs: number) =&gt; | Call, signature or argument list | Uses state: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state: |
| 296 | `/api/replay/sessions/${encodeURIComponent(sessionId)}/state?offset_ns=${Math.max(0, Math.round(offsetNs))}`, | Assignment / declaration | Sets or initializes state with `/api/replay/sessions/${encodeURIComponent(sessionId)}/state?offset_ns=${Math.max(0, Math.round(offsetNs))}`,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 297 | import: () =&gt; "/api/replay/import", | Call, signature or argument list | Uses import: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | import: |
| 298 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | /** Filters of the log query (Stage 30); empty values are left out. `robot_id` "global" = entries of no robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 301 | export interface LogQuery { | Statement / continuation | Contributes export interface LogQuery { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | limit?: number; | Statement / continuation | Contributes limit?: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | min_severity?: Severity; | Statement / continuation | Contributes min_severity?: Severity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | robot_id?: string; | Statement / continuation | Contributes robot_id?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | category?: LogCategory; | Statement / continuation | Contributes category?: LogCategory; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | subsystem?: string; | Statement / continuation | Contributes subsystem?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | search?: string; | Statement / continuation | Contributes search?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | request_id?: string; | Statement / continuation | Contributes request_id?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | task_id?: string; | Statement / continuation | Contributes task_id?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | session_id?: string; | Statement / continuation | Contributes session_id?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | before_seq?: number; | Statement / continuation | Contributes before_seq?: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | export function logQueryUrl(query: LogQuery): string { | Type, namespace or function declaration | Introduces export function logQueryUrl(query: LogQuery): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 315 | const params = new URLSearchParams(); | Assignment / declaration | Sets or initializes state with const params = new URLSearchParams();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 316 | for (const [k, v] of Object.entries(query)) if (v !== undefined && v !== "" && v !== null) params.set(k, String(v)); | Branch, loop or handler | Controls the following block with for (const [k, v] of Object.entries(query)) if (v !== undefined && v !== "" && v !== null) params.set(k, String(v));. | Can change which calls and state updates execute. | Enclosing implementation |
| 317 | const qs = params.toString(); | Assignment / declaration | Sets or initializes state with const qs = params.toString();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 318 | return qs ? `/api/logs?${qs}` : "/api/logs"; | Control transfer | Executes return qs ? `/api/logs?${qs}` : "/api/logs"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 319 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | export const api = { | Assignment / declaration | Sets or initializes state with export const api = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 322 | /** Recorded sessions (Stage 29). Sessions belong to the robot that recorded them, never the active one. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 323 | replay: { | Statement / continuation | Contributes replay: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | sessions: () =&gt; request&lt;ReplaySessionList&gt;(replayUrls.sessions()), | Call, signature or argument list | Uses sessions: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sessions: |
| 325 | state: (sessionId: string, offsetNs: number) =&gt; request&lt;ReplayState&gt;(replayUrls.state(sessionId, offsetNs)), | Call, signature or argument list | Uses state: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state: |
| 326 | import: (fileName: string, content: string, robotId?: RobotId) =&gt; | Call, signature or argument list | Uses import: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | import: |
| 327 | post&lt;ReplayImportResult&gt;(replayUrls.import(), { file_name: fileName, content, ...(robotId ? { robot_id: robotId } : {}) }), | Call, signature or argument list | Uses ReplayImportResult&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayImportResult&gt; |
| 328 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | /** AI context, conversation and tasks of one explicitly named robot (Stage 28). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 330 | ai: (robotId: RobotId): AiClient =&gt; ({ | Call, signature or argument list | Uses ai: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ai: |
| 331 | robotId, | Statement / continuation | Contributes robotId, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | context: () =&gt; forRobot(robotId, () =&gt; request&lt;AiContext&gt;(aiUrls.context(robotId))), | Call, signature or argument list | Uses context: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | context: |
| 333 | conversation: () =&gt; forRobot(robotId, () =&gt; request&lt;AiState&gt;(aiUrls.conversation(robotId))), | Call, signature or argument list | Uses conversation: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | conversation: |
| 334 | tasks: () =&gt; forRobot(robotId, () =&gt; request&lt;TaskList&gt;(aiUrls.tasks(robotId))), | Call, signature or argument list | Uses tasks: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tasks: |
| 335 | propose: (intent: string, mode: "dry_run" \| "simulate") =&gt; forRobot(robotId, () =&gt; post&lt;Task&gt;(aiUrls.tasks(robotId), { intent, mode })), | Call, signature or argument list | Uses propose: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | propose: |
| 336 | run: (taskId: string) =&gt; forRobot(robotId, () =&gt; post&lt;Task&gt;(aiUrls.run(robotId, taskId))), | Call, signature or argument list | Uses run: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | run: |
| 337 | cancel: (taskId: string) =&gt; forRobot(robotId, () =&gt; post&lt;Task&gt;(aiUrls.cancel(robotId, taskId))), | Call, signature or argument list | Uses cancel: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cancel: |
| 338 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | health: () =&gt; request&lt;HealthResponse&gt;("/api/health"), | Call, signature or argument list | Uses health: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | health: |
| 340 | simulationStatus: () =&gt; request&lt;SimulationStatus&gt;("/api/simulation/status", { cache: "no-store" }), | Call, signature or argument list | Uses simulationStatus: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | simulationStatus: |
| 341 | simulationMotion: (command: SimulationMotion) =&gt; post&lt;{ accepted: boolean }&gt;("/api/simulation/motion", { command }), | Call, signature or argument list | Uses simulationMotion: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | simulationMotion: |
| 342 | simulationTask: () =&gt; request&lt;{ task: string; message: string; database: string; observations: string; landmarks: string; accepting_tasks: boolean } \| null&gt;("/api/simulation/task", { cache: "no-store" }), | Call, signature or argument list | Uses simulationTask: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | simulationTask: |
| 343 | submitSimulationTask: (text: string) =&gt; post&lt;{ accepted: boolean }&gt;("/api/simulation/task", { text }), | Call, signature or argument list | Uses submitSimulationTask: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | submitSimulationTask: |
| 344 | status: () =&gt; request&lt;DashboardSnapshot&gt;("/api/status"), | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 345 | config: () =&gt; request&lt;DashboardConfig&gt;("/api/config"), | Call, signature or argument list | Uses config: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config: |
| 346 | /** Robot-neutral configuration (Stage 31): schema with sources, mutability and protected facts. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 347 | configSchema: () =&gt; request&lt;ConfigView&gt;("/api/config/schema"), | Call, signature or argument list | Uses configSchema: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configSchema: |
| 348 | /** Change editable fields from a named revision (all or nothing; a stale revision is 409). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 349 | configChange: (expectedRevision: number, values: Record&lt;string, ConfigValue&gt;) =&gt; | Call, signature or argument list | Uses configChange: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configChange: |
| 350 | request&lt;ConfigChangeResult&gt;("/api/config/values", { method: "PATCH", body: JSON.stringify({ expected_revision: expectedRevision, values }) }), | Call, signature or argument list | Uses ConfigChangeResult&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ConfigChangeResult&gt; |
| 351 | /** Stage 32: safe persisted settings (no secrets, runtime facts or safety state). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 352 | configExport: () =&gt; request&lt;ConfigExport&gt;("/api/config/export"), | Call, signature or argument list | Uses configExport: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configExport: |
| 353 | /** What an import would change and refuse; changes nothing. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 354 | configImportPreview: (content: string) =&gt; post&lt;ConfigImportPreview&gt;("/api/config/import/preview", { content }), | Call, signature or argument list | Uses configImportPreview: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configImportPreview: |
| 355 | /** Apply a previewed import from a named revision: all or nothing. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 356 | configImportApply: (content: string, expectedRevision: number) =&gt; | Call, signature or argument list | Uses configImportApply: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configImportApply: |
| 357 | post&lt;ConfigChangeResult&gt;("/api/config/import/apply", { content, expected_revision: expectedRevision }), | Call, signature or argument list | Uses ConfigChangeResult&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ConfigChangeResult&gt; |
| 358 | /** Restore the previous persisted configuration from a named revision. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 359 | configRollback: (expectedRevision: number) =&gt; post&lt;ConfigChangeResult&gt;("/api/config/rollback", { expected_revision: expectedRevision }), | Call, signature or argument list | Uses configRollback: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configRollback: |
| 360 | logs: (afterSeq = 0) =&gt; request&lt;LogEntry[]&gt;(`/api/logs?after_seq=${afterSeq}`), | Assignment / declaration | Sets or initializes state with logs: (afterSeq = 0) =&gt; request&lt;LogEntry[]&gt;(`/api/logs?after_seq=${afterSeq}`),. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 361 | /** Filtered, bounded log query (Stage 30): `seq` ascending, the newest `limit` matches. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 362 | logQuery: (query: LogQuery) =&gt; request&lt;LogEntry[]&gt;(logQueryUrl(query)), | Call, signature or argument list | Uses logQuery: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logQuery: |
| 363 | /** A robot project's own audit records, read-only (Stage 30). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 364 | audit: (robotId: RobotId, limit = 200) =&gt; forRobot(robotId, () =&gt; request&lt;NativeAudit&gt;(robotUrl(robotId, `audit?limit=${limit}`))), | Assignment / declaration | Sets or initializes state with audit: (robotId: RobotId, limit = 200) =&gt; forRobot(robotId, () =&gt; request&lt;NativeAudit&gt;(robotUrl(robotId, `audit?limit=${limit}`))),. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 365 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 366 | * Teleop commands for one explicitly named robot (Stage 14): every request | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 367 | * goes to `/api/robots/{robotId}/teleop/...`. The id is fixed when the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 368 | * client is created, so a request built for one robot is never retargeted. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 369 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 370 | teleop: (robotId: RobotId): TeleopClient =&gt; ({ | Call, signature or argument list | Uses teleop: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop: |
| 371 | robotId, | Statement / continuation | Contributes robotId, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | deadman: (held: boolean) =&gt; teleopCommand(robotId, "deadman", { held }), | Call, signature or argument list | Uses deadman: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | deadman: |
| 373 | executeRequest: (requested: boolean) =&gt; teleopCommand(robotId, "execute-request", { requested }), | Call, signature or argument list | Uses executeRequest: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executeRequest: |
| 374 | cmdVel: (vx: number, vy: number, vyaw: number) =&gt; teleopCommand(robotId, "cmd-vel", { vx, vy, vyaw }), | Call, signature or argument list | Uses cmdVel: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cmdVel: |
| 375 | stop: () =&gt; teleopCommand(robotId, "stop"), | Call, signature or argument list | Uses stop: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop: |
| 376 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 378 | * Motions of one explicitly named robot (Stage 15): catalog, requests, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 379 | * log and status (Stage 16) at `/api/robots/{robotId}/motions/...`. The id is fixed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 380 | * when the client is created, so a request is never retargeted. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 381 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 382 | motions: (robotId: RobotId): MotionsClient =&gt; ({ | Call, signature or argument list | Uses motions: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | motions: |
| 383 | robotId, | Statement / continuation | Contributes robotId, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | catalog: () =&gt; forRobot(robotId, () =&gt; request&lt;MotionCatalog&gt;(motionUrls.catalog(robotId))), | Call, signature or argument list | Uses catalog: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catalog: |
| 385 | log: (limit = 50) =&gt; forRobot(robotId, () =&gt; request&lt;MotionRequestRecord[]&gt;(motionUrls.log(robotId, limit))), | Assignment / declaration | Sets or initializes state with log: (limit = 50) =&gt; forRobot(robotId, () =&gt; request&lt;MotionRequestRecord[]&gt;(motionUrls.log(robotId, limit))),. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 386 | status: () =&gt; forRobot(robotId, () =&gt; request&lt;MotionStatus&gt;(motionUrls.status(robotId))), | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 387 | request: (actionId: string, mode: MotionMode = "dry_run", closure?: number, requestId?: string) =&gt; | Assignment / declaration | Sets or initializes state with request: (actionId: string, mode: MotionMode = "dry_run", closure?: number, requestId?: string) =&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 388 | forRobot(robotId, () =&gt; | Call, signature or argument list | Uses forRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | forRobot |
| 389 | post&lt;MotionRequestRecord&gt;(motionUrls.request(robotId, actionId), { | Call, signature or argument list | Uses MotionRequestRecord&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MotionRequestRecord&gt; |
| 390 | mode, | Statement / continuation | Contributes mode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | ...(closure === undefined ? {} : { closure }), | Call, signature or argument list | Uses ... in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ... |
| 392 | ...(requestId === undefined ? {} : { request_id: requestId }), | Call, signature or argument list | Uses ... in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ... |
| 393 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 395 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 397 | * Sensors of one explicitly named robot in the common model (Stage 23). Never | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 398 | * read through `active`, so the response is about the robot that was asked. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 399 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 400 | sensors: (robotId: RobotId) =&gt; forRobot(robotId, () =&gt; request&lt;SensorSnapshot&gt;(sensorsUrl(robotId))), | Call, signature or argument list | Uses sensors: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sensors: |
| 401 | /** Safety status of one explicitly named robot (Stage 24): a read; nothing on it can be changed. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 402 | safety: (robotId: RobotId) =&gt; forRobot(robotId, () =&gt; request&lt;SafetySnapshot&gt;(safetyUrl(robotId))), | Call, signature or argument list | Uses safety: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | safety: |
| 403 | /** Perception outputs of one explicitly named robot (Stage 25): display only. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 404 | perception: (robotId: RobotId) =&gt; forRobot(robotId, () =&gt; request&lt;PerceptionSnapshot&gt;(perceptionUrl(robotId))), | Call, signature or argument list | Uses perception: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | perception: |
| 405 | /** Camera streams of one explicitly named robot (Teleop panels): state only; images come over MJPEG. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 406 | cameras: (robotId: RobotId) =&gt; forRobot(robotId, () =&gt; request&lt;CameraList&gt;(camerasUrl(robotId))), | Call, signature or argument list | Uses cameras: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cameras: |
| 407 | /** Microphone of one explicitly named robot: state and level; `monitor` keeps its capture session open. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 408 | audio: (robotId: RobotId, monitor = false) =&gt; forRobot(robotId, () =&gt; request&lt;AudioStatus&gt;(audioUrl(robotId, monitor))), | Assignment / declaration | Sets or initializes state with audio: (robotId: RobotId, monitor = false) =&gt; forRobot(robotId, () =&gt; request&lt;AudioStatus&gt;(audioUrl(robotId, monitor))),. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 409 | /** The dashboard's own perception functions for one explicitly named robot: only those switched on run. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 410 | perceptionRuntime: (robotId: RobotId): PerceptionRuntimeClient =&gt; ({ | Call, signature or argument list | Uses perceptionRuntime: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | perceptionRuntime: |
| 411 | robotId, | Statement / continuation | Contributes robotId, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 412 | status: () =&gt; forRobot(robotId, () =&gt; request&lt;PerceptionRuntimeStatus&gt;(perceptionRuntimeUrl(robotId))), | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 413 | configure: (functions) =&gt; | Call, signature or argument list | Uses configure: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configure: |
| 414 | forRobot(robotId, () =&gt; request&lt;PerceptionRuntimeStatus&gt;(perceptionRuntimeUrl(robotId), { method: "PUT", body: JSON.stringify({ functions }) })), | Call, signature or argument list | Uses forRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | forRobot |
| 415 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 416 | /** RTAB-Map mapping for one explicitly named robot (Navigation page). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 417 | mapping: (robotId: RobotId): MappingClient =&gt; { | Call, signature or argument list | Uses mapping: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapping: |
| 418 | const put = (body: unknown) =&gt; request&lt;MappingStatus&gt;(mappingUrls.status(robotId), { method: "PUT", body: JSON.stringify(body) }); | Assignment / declaration | Sets or initializes state with const put = (body: unknown) =&gt; request&lt;MappingStatus&gt;(mappingUrls.status(robotId), { method: "PUT", body: JSON.stringify(body) });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 419 | return { | Control transfer | Executes return { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 420 | robotId, | Statement / continuation | Contributes robotId, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | status: () =&gt; forRobot(robotId, () =&gt; request&lt;MappingStatus&gt;(mappingUrls.status(robotId))), | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 422 | start: (mode, map) =&gt; forRobot(robotId, () =&gt; put({ run: true, mode, ...(map ? { map } : {}) })), | Call, signature or argument list | Uses start: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | start: |
| 423 | stop: () =&gt; forRobot(robotId, () =&gt; put({ run: false })), | Call, signature or argument list | Uses stop: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop: |
| 424 | save: (name) =&gt; forRobot(robotId, () =&gt; request&lt;MappingStatus&gt;(mappingUrls.map(robotId, name), { method: "PUT" })), | Call, signature or argument list | Uses save: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | save: |
| 425 | remove: (name) =&gt; forRobot(robotId, () =&gt; request&lt;MappingStatus&gt;(mappingUrls.map(robotId, name), { method: "DELETE" })), | Call, signature or argument list | Uses remove: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | remove: |
| 426 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 427 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 428 | /** Manipulation state and high-level requests of one explicitly named robot (Stage 27). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 429 | manipulation: (robotId: RobotId): ManipulationClient =&gt; ({ | Call, signature or argument list | Uses manipulation: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | manipulation: |
| 430 | robotId, | Statement / continuation | Contributes robotId, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | state: () =&gt; forRobot(robotId, () =&gt; request&lt;ManipulationSnapshot&gt;(manipulationUrls.state(robotId))), | Call, signature or argument list | Uses state: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state: |
| 432 | request: (actionId: string, mode: MotionMode, closure?: number, requestId?: string) =&gt; | Call, signature or argument list | Uses request: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | request: |
| 433 | forRobot(robotId, () =&gt; | Call, signature or argument list | Uses forRobot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | forRobot |
| 434 | post&lt;MotionRequestRecord&gt;(manipulationUrls.request(robotId), { | Call, signature or argument list | Uses MotionRequestRecord&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MotionRequestRecord&gt; |
| 435 | action_id: actionId, | Statement / continuation | Contributes action_id: actionId, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 436 | mode, | Statement / continuation | Contributes mode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 437 | ...(closure === undefined ? {} : { closure }), | Call, signature or argument list | Uses ... in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ... |
| 438 | ...(requestId === undefined ? {} : { request_id: requestId }), | Call, signature or argument list | Uses ... in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ... |
| 439 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 441 | }), | Statement / continuation | Contributes }), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | /** Known people of face recognition (dashboard data, not a robot command): rename, merge, delete. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 443 | faces: { | Statement / continuation | Contributes faces: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 444 | list: () =&gt; request&lt;KnownPeople&gt;("/api/faces"), | Call, signature or argument list | Uses list: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | list: |
| 445 | rename: (personId: number, name: string) =&gt; | Call, signature or argument list | Uses rename: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rename: |
| 446 | request&lt;KnownPerson&gt;(`/api/faces/people/${personId}`, { method: "PATCH", body: JSON.stringify({ name }) }), | Call, signature or argument list | Uses KnownPerson&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | KnownPerson&gt; |
| 447 | merge: (personId: number, into: number) =&gt; post&lt;KnownPerson&gt;(`/api/faces/people/${personId}/merge`, { into }), | Call, signature or argument list | Uses merge: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | merge: |
| 448 | deletePerson: (personId: number) =&gt; request&lt;KnownPeople&gt;(`/api/faces/people/${personId}`, { method: "DELETE" }), | Call, signature or argument list | Uses deletePerson: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | deletePerson: |
| 449 | deleteSample: (sampleId: number) =&gt; request&lt;KnownPeople&gt;(`/api/faces/samples/${sampleId}`, { method: "DELETE" }), | Call, signature or argument list | Uses deleteSample: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | deleteSample: |
| 450 | setAutoSave: (on: boolean) =&gt; request&lt;KnownPeople&gt;("/api/faces/settings", { method: "PUT", body: JSON.stringify({ auto_save: on }) }), | Call, signature or argument list | Uses setAutoSave: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setAutoSave: |
| 451 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 452 | /** Multi-robot registry (metadata only: never starts a robot runtime). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 453 | robots: { | Statement / continuation | Contributes robots: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 454 | list: () =&gt; request&lt;RobotDescriptor[]&gt;("/api/robots"), | Call, signature or argument list | Uses list: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | list: |
| 455 | active: () =&gt; request&lt;ActiveRobotResponse&gt;("/api/robots/active"), | Call, signature or argument list | Uses active: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | active: |
| 456 | select: (id: RobotId) =&gt; post&lt;ActiveRobotResponse&gt;(`/api/robots/active/${encodeURIComponent(id)}`), | Call, signature or argument list | Uses select: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | select: |
| 457 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 458 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 459 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 460 | export function telemetrySocketUrl(): string { | Type, namespace or function declaration | Introduces export function telemetrySocketUrl(): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 461 | const override = import.meta.env.VITE_WS_URL as string \| undefined; | Assignment / declaration | Sets or initializes state with const override = import.meta.env.VITE_WS_URL as string \| undefined;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 462 | if (override) return override; | Branch, loop or handler | Controls the following block with if (override) return override;. | Can change which calls and state updates execute. | Enclosing implementation |
| 463 | if (BASE) return `${BASE.replace(/^http/, "ws")}/ws/telemetry`; | Branch, loop or handler | Controls the following block with if (BASE) return `${BASE.replace(/^http/, "ws")}/ws/telemetry`;. | Can change which calls and state updates execute. | Enclosing implementation |
| 464 | const scheme = window.location.protocol === "https:" ? "wss:" : "ws:"; | Assignment / declaration | Sets or initializes state with const scheme = window.location.protocol === "https:" ? "wss:" : "ws:";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 465 | return `${scheme}//${window.location.host}/ws/telemetry`; | Control transfer | Executes return `${scheme}//${window.location.host}/ws/telemetry`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 466 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0e146a4c7a9d1a"></a>

#### 10.579 Booster_T2/dashboard/frontend/src/services/configActions.test.ts

- Package and format — · typescript · browser / Node.js build. 65 lines.
- Role configActions.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 32: an import is previewed first and applied only by an explicit action,
    3   * from the revision on screen; a refused file cannot be applied; rollback and
    4   * apply name the revision. Nothing is changed by a preview.
    5   */
    6  import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
    7  import { useConfigStore } from "@/stores/configStore";
    8  import preview from "@/test/fixtures/config_import_preview.json";
    9  import rejectedPreview from "@/test/fixtures/config_import_rejected.json";
   10  import schema from "@/test/fixtures/config_schema.json";
   11  import type { ConfigView } from "@/types/config";
   12  import { applyImport, discardImport, previewImport, rollbackConfig } from "./configActions";
   13  
   14  const view = structuredClone(schema) as ConfigView;
   15  const CONTENT = '{"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}}';
   16  
   17  function stub(body: unknown, status = 200) {
   18    const sent: { url: string; method: string; body: unknown }[] = [];
   19    vi.stubGlobal("fetch", (url: string, init: RequestInit) => {
   20      sent.push({ url, method: init.method ?? "GET", body: init.body ? JSON.parse(String(init.body)) : null });
   21      return Promise.resolve(new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } }));
   22    });
   23    return sent;
   24  }
   25  
   26  describe("configuration import / rollback", () => {
   27    beforeEach(() => useConfigStore.setState({ view, drafts: {}, rejected: [], result: null, error: null, importText: null, importName: null, preview: null }));
   28    afterEach(() => vi.unstubAllGlobals());
   29  
   30    it("a preview changes nothing and keeps the file text for an explicit apply", async () => {
   31      const sent = stub(preview);
   32      await previewImport("cfg.json", CONTENT);
   33      expect(sent).toEqual([{ url: "/api/config/import/preview", method: "POST", body: { content: CONTENT } }]);
   34      expect(useConfigStore.getState()).toMatchObject({ importName: "cfg.json", importText: CONTENT, preview: { can_apply: true } });
   35      expect(useConfigStore.getState().view?.revision).toBe(view.revision);
   36    });
   37  
   38    it("apply sends the previewed text with the revision on screen", async () => {
   39      stub(preview);
   40      await previewImport("cfg.json", CONTENT);
   41      const sent = stub({ revision: view.revision + 1, applied: ["dashboard.telemetry_hz"], pending_restart: [], environment_overridden: [], view });
   42      await applyImport();
   43      expect(sent).toEqual([{ url: "/api/config/import/apply", method: "POST", body: { content: CONTENT, expected_revision: view.revision } }]);
   44      expect(useConfigStore.getState()).toMatchObject({ preview: null, importText: null, result: { applied: ["dashboard.telemetry_hz"] } });
   45    });
   46  
   47    it("a file with refused values cannot be applied", async () => {
   48      stub(rejectedPreview);
   49      await previewImport("bad.json", CONTENT);
   50      expect(useConfigStore.getState().preview?.rejected.map((r) => r.reason)).toEqual(["protected"]);
   51      const sent = stub({});
   52      await applyImport();
   53      expect(sent).toEqual([]); // nothing sent
   54    });
   55  
   56    it("discard forgets the import; rollback names the revision", async () => {
   57      stub(preview);
   58      await previewImport("cfg.json", CONTENT);
   59      discardImport();
   60      expect(useConfigStore.getState()).toMatchObject({ preview: null, importText: null });
   61      const sent = stub({ revision: view.revision + 1, applied: [], pending_restart: [], environment_overridden: [], view });
   62      await rollbackConfig();
   63      expect(sent).toEqual([{ url: "/api/config/rollback", method: "POST", body: { expected_revision: view.revision } }]);
   64    });
   65  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 32: an import is previewed first and applied only by an explicit action, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * from the revision on screen; a refused file cannot be applied; rollback and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * apply name the revision. Nothing is changed by a preview. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { useConfigStore } from "@/stores/configStore"; | Statement / continuation | Contributes import { useConfigStore } from "@/stores/configStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import preview from "@/test/fixtures/config_import_preview.json"; | Statement / continuation | Contributes import preview from "@/test/fixtures/config_import_preview.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import rejectedPreview from "@/test/fixtures/config_import_rejected.json"; | Statement / continuation | Contributes import rejectedPreview from "@/test/fixtures/config_import_rejected.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import schema from "@/test/fixtures/config_schema.json"; | Statement / continuation | Contributes import schema from "@/test/fixtures/config_schema.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import type { ConfigView } from "@/types/config"; | Statement / continuation | Contributes import type { ConfigView } from "@/types/config"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import { applyImport, discardImport, previewImport, rollbackConfig } from "./configActions"; | Statement / continuation | Contributes import { applyImport, discardImport, previewImport, rollbackConfig } from "./configActions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | const view = structuredClone(schema) as ConfigView; | Assignment / declaration | Sets or initializes state with const view = structuredClone(schema) as ConfigView;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | const CONTENT = '{"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}}'; | Assignment / declaration | Sets or initializes state with const CONTENT = '{"schema_version": 1, "values": {"dashboard": {"telemetry_hz": 6}}}';. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | function stub(body: unknown, status = 200) { | Assignment / declaration | Sets or initializes state with function stub(body: unknown, status = 200) {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | const sent: { url: string; method: string; body: unknown }[] = []; | Assignment / declaration | Sets or initializes state with const sent: { url: string; method: string; body: unknown }[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | vi.stubGlobal("fetch", (url: string, init: RequestInit) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 20 | sent.push({ url, method: init.method ?? "GET", body: init.body ? JSON.parse(String(init.body)) : null }); | Call, signature or argument list | Uses sent.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sent.push |
| 21 | return Promise.resolve(new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } })); | Control transfer | Executes return Promise.resolve(new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } })); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | return sent; | Control transfer | Executes return sent; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | describe("configuration import / rollback", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 27 | beforeEach(() =&gt; useConfigStore.setState({ view, drafts: {}, rejected: [], result: null, error: null, importText: null, importName: null, preview: null })); | Call, signature or argument list | Uses beforeEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | beforeEach |
| 28 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | it("a preview changes nothing and keeps the file text for an explicit apply", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 31 | const sent = stub(preview); | Assignment / declaration | Sets or initializes state with const sent = stub(preview);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | await previewImport("cfg.json", CONTENT); | Call, signature or argument list | Uses previewImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | previewImport |
| 33 | expect(sent).toEqual([{ url: "/api/config/import/preview", method: "POST", body: { content: CONTENT } }]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 34 | expect(useConfigStore.getState()).toMatchObject({ importName: "cfg.json", importText: CONTENT, preview: { can_apply: true } }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 35 | expect(useConfigStore.getState().view?.revision).toBe(view.revision); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 36 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | it("apply sends the previewed text with the revision on screen", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 39 | stub(preview); | Call, signature or argument list | Uses stub in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stub |
| 40 | await previewImport("cfg.json", CONTENT); | Call, signature or argument list | Uses previewImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | previewImport |
| 41 | const sent = stub({ revision: view.revision + 1, applied: ["dashboard.telemetry_hz"], pending_restart: [], environment_overridden: [], view }); | Assignment / declaration | Sets or initializes state with const sent = stub({ revision: view.revision + 1, applied: ["dashboard.telemetry_hz"], pending_restart: [], environment_overridden: [], view });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | await applyImport(); | Call, signature or argument list | Uses applyImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | applyImport |
| 43 | expect(sent).toEqual([{ url: "/api/config/import/apply", method: "POST", body: { content: CONTENT, expected_revision: view.revision } }]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 44 | expect(useConfigStore.getState()).toMatchObject({ preview: null, importText: null, result: { applied: ["dashboard.telemetry_hz"] } }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 45 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | it("a file with refused values cannot be applied", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 48 | stub(rejectedPreview); | Call, signature or argument list | Uses stub in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stub |
| 49 | await previewImport("bad.json", CONTENT); | Call, signature or argument list | Uses previewImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | previewImport |
| 50 | expect(useConfigStore.getState().preview?.rejected.map((r) =&gt; r.reason)).toEqual(["protected"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 51 | const sent = stub({}); | Assignment / declaration | Sets or initializes state with const sent = stub({});. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | await applyImport(); | Call, signature or argument list | Uses applyImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | applyImport |
| 53 | expect(sent).toEqual([]); // nothing sent | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 54 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | it("discard forgets the import; rollback names the revision", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 57 | stub(preview); | Call, signature or argument list | Uses stub in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stub |
| 58 | await previewImport("cfg.json", CONTENT); | Call, signature or argument list | Uses previewImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | previewImport |
| 59 | discardImport(); | Call, signature or argument list | Uses discardImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | discardImport |
| 60 | expect(useConfigStore.getState()).toMatchObject({ preview: null, importText: null }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 61 | const sent = stub({ revision: view.revision + 1, applied: [], pending_restart: [], environment_overridden: [], view }); | Assignment / declaration | Sets or initializes state with const sent = stub({ revision: view.revision + 1, applied: [], pending_restart: [], environment_overridden: [], view });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | await rollbackConfig(); | Call, signature or argument list | Uses rollbackConfig in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rollbackConfig |
| 63 | expect(sent).toEqual([{ url: "/api/config/rollback", method: "POST", body: { expected_revision: view.revision } }]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 64 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-10d76e57c58505"></a>

#### 10.580 Booster_T2/dashboard/frontend/src/services/configActions.ts

- Package and format — · typescript · browser / Node.js build. 99 lines.
- Role configActions — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Settings actions (Stage 31), free of React. Edits are sent as one change from
    3   * the revision they were made on: all applied, or none (rejections are shown).
    4   * Only editable fields can be edited; protected runtime facts have no input.
    5   */
    6  import { api, ApiError } from "@/services/apiClient";
    7  import { useConfigStore } from "@/stores/configStore";
    8  import type { ConfigValue, RejectedValue } from "@/types/config";
    9  
   10  const message = (err: unknown) => (err instanceof ApiError ? err.message : "Configuration request failed");
   11  
   12  export async function loadConfig(): Promise<void> {
   13    try {
   14      useConfigStore.setState({ view: await api.configSchema(), error: null });
   15    } catch (err) {
   16      useConfigStore.setState({ error: message(err) });
   17    }
   18  }
   19  
   20  export function setDraft(key: string, value: ConfigValue): void {
   21    useConfigStore.setState((s) => ({ drafts: { ...s.drafts, [key]: value } }));
   22  }
   23  
   24  export function discardDrafts(): void {
   25    useConfigStore.setState({ drafts: {}, rejected: [] });
   26  }
   27  
   28  export async function applyDrafts(): Promise<void> {
   29    const { view, drafts } = useConfigStore.getState();
   30    if (!view || Object.keys(drafts).length === 0) return;
   31    useConfigStore.setState({ saving: true });
   32    try {
   33      const result = await api.configChange(view.revision, drafts);
   34      useConfigStore.setState({ view: result.view, result, drafts: {}, rejected: [], error: null });
   35    } catch (err) {
   36      const rejected = (err instanceof ApiError ? (err.details?.rejected as RejectedValue[] | undefined) : undefined) ?? [];
   37      useConfigStore.setState({ error: message(err), rejected, result: null });
   38      if (err instanceof ApiError && err.code === "REVISION_CONFLICT") void loadConfig(); // show the newer revision; edits stay
   39    } finally {
   40      useConfigStore.setState({ saving: false });
   41    }
   42  }
   43  
   44  /** Stage 32: download the safe persisted settings as a JSON file. */
   45  export async function exportConfig(): Promise<void> {
   46    try {
   47      const exported = await api.configExport();
   48      const url = URL.createObjectURL(new Blob([JSON.stringify(exported, null, 2)], { type: "application/json" }));
   49      const a = document.createElement("a");
   50      a.href = url;
   51      a.download = `dashboard-config-r${exported.revision}.json`;
   52      a.click();
   53      URL.revokeObjectURL(url);
   54    } catch (err) {
   55      useConfigStore.setState({ error: message(err) });
   56    }
   57  }
   58  
   59  /** Read an import file and preview it. Nothing is applied. */
   60  export async function previewImport(name: string, text: string): Promise<void> {
   61    try {
   62      const preview = await api.configImportPreview(text);
   63      useConfigStore.setState({ importText: text, importName: name, preview, error: null });
   64    } catch (err) {
   65      useConfigStore.setState({ importText: null, importName: name, preview: null, error: message(err) });
   66    }
   67  }
   68  
   69  export function discardImport(): void {
   70    useConfigStore.setState({ importText: null, importName: null, preview: null });
   71  }
   72  
   73  /** Apply the previewed import (explicit operator action) from the revision on screen. */
   74  export async function applyImport(): Promise<void> {
   75    const { view, importText, preview } = useConfigStore.getState();
   76    if (!view || !importText || !preview?.can_apply) return;
   77    useConfigStore.setState({ saving: true });
   78    try {
   79      const result = await api.configImportApply(importText, view.revision);
   80      useConfigStore.setState({ view: result.view, result, importText: null, importName: null, preview: null, error: null });
   81    } catch (err) {
   82      useConfigStore.setState({ error: message(err) });
   83      if (err instanceof ApiError && err.code === "REVISION_CONFLICT") void loadConfig();
   84    } finally {
   85      useConfigStore.setState({ saving: false });
   86    }
   87  }
   88  
   89  export async function rollbackConfig(): Promise<void> {
   90    const { view } = useConfigStore.getState();
   91    if (!view) return;
   92    try {
   93      const result = await api.configRollback(view.revision);
   94      useConfigStore.setState({ view: result.view, result, error: null });
   95    } catch (err) {
   96      useConfigStore.setState({ error: message(err) });
   97    }
   98  }
   99  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Settings actions (Stage 31), free of React. Edits are sent as one change from | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * the revision they were made on: all applied, or none (rejections are shown). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * Only editable fields can be edited; protected runtime facts have no input. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { api, ApiError } from "@/services/apiClient"; | Statement / continuation | Contributes import { api, ApiError } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { useConfigStore } from "@/stores/configStore"; | Statement / continuation | Contributes import { useConfigStore } from "@/stores/configStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { ConfigValue, RejectedValue } from "@/types/config"; | Statement / continuation | Contributes import type { ConfigValue, RejectedValue } from "@/types/config"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | const message = (err: unknown) =&gt; (err instanceof ApiError ? err.message : "Configuration request failed"); | Assignment / declaration | Sets or initializes state with const message = (err: unknown) =&gt; (err instanceof ApiError ? err.message : "Configuration request failed");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | export async function loadConfig(): Promise&lt;void&gt; { | Call, signature or argument list | Uses loadConfig in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadConfig |
| 13 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | useConfigStore.setState({ view: await api.configSchema(), error: null }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 15 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 16 | useConfigStore.setState({ error: message(err) }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | export function setDraft(key: string, value: ConfigValue): void { | Type, namespace or function declaration | Introduces export function setDraft(key: string, value: ConfigValue): void {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | useConfigStore.setState((s) =&gt; ({ drafts: { ...s.drafts, [key]: value } })); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | export function discardDrafts(): void { | Type, namespace or function declaration | Introduces export function discardDrafts(): void {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 25 | useConfigStore.setState({ drafts: {}, rejected: [] }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | export async function applyDrafts(): Promise&lt;void&gt; { | Call, signature or argument list | Uses applyDrafts in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | applyDrafts |
| 29 | const { view, drafts } = useConfigStore.getState(); | Assignment / declaration | Sets or initializes state with const { view, drafts } = useConfigStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | if (!view \|\| Object.keys(drafts).length === 0) return; | Branch, loop or handler | Controls the following block with if (!view \|\| Object.keys(drafts).length === 0) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | useConfigStore.setState({ saving: true }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 32 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | const result = await api.configChange(view.revision, drafts); | Assignment / declaration | Sets or initializes state with const result = await api.configChange(view.revision, drafts);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | useConfigStore.setState({ view: result.view, result, drafts: {}, rejected: [], error: null }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 35 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 36 | const rejected = (err instanceof ApiError ? (err.details?.rejected as RejectedValue[] \| undefined) : undefined) ?? []; | Assignment / declaration | Sets or initializes state with const rejected = (err instanceof ApiError ? (err.details?.rejected as RejectedValue[] \| undefined) : undefined) ?? [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | useConfigStore.setState({ error: message(err), rejected, result: null }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 38 | if (err instanceof ApiError && err.code === "REVISION_CONFLICT") void loadConfig(); // show the newer revision; edits stay | Branch, loop or handler | Controls the following block with if (err instanceof ApiError && err.code === "REVISION_CONFLICT") void loadConfig(); // show the newer revision; edits stay. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | useConfigStore.setState({ saving: false }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | /** Stage 32: download the safe persisted settings as a JSON file. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | export async function exportConfig(): Promise&lt;void&gt; { | Call, signature or argument list | Uses exportConfig in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | exportConfig |
| 46 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | const exported = await api.configExport(); | Assignment / declaration | Sets or initializes state with const exported = await api.configExport();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | const url = URL.createObjectURL(new Blob([JSON.stringify(exported, null, 2)], { type: "application/json" })); | Assignment / declaration | Sets or initializes state with const url = URL.createObjectURL(new Blob([JSON.stringify(exported, null, 2)], { type: "application/json" }));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | const a = document.createElement("a"); | Assignment / declaration | Sets or initializes state with const a = document.createElement("a");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | a.href = url; | Assignment / declaration | Sets or initializes state with a.href = url;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | a.download = `dashboard-config-r${exported.revision}.json`; | Assignment / declaration | Sets or initializes state with a.download = `dashboard-config-r${exported.revision}.json`;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | a.click(); | Call, signature or argument list | Uses a.click in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | a.click |
| 53 | URL.revokeObjectURL(url); | Call, signature or argument list | Uses URL.revokeObjectURL in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | URL.revokeObjectURL |
| 54 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 55 | useConfigStore.setState({ error: message(err) }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | /** Read an import file and preview it. Nothing is applied. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | export async function previewImport(name: string, text: string): Promise&lt;void&gt; { | Call, signature or argument list | Uses previewImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | previewImport |
| 61 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | const preview = await api.configImportPreview(text); | Assignment / declaration | Sets or initializes state with const preview = await api.configImportPreview(text);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | useConfigStore.setState({ importText: text, importName: name, preview, error: null }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 64 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 65 | useConfigStore.setState({ importText: null, importName: name, preview: null, error: message(err) }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | export function discardImport(): void { | Type, namespace or function declaration | Introduces export function discardImport(): void {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 70 | useConfigStore.setState({ importText: null, importName: null, preview: null }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | /** Apply the previewed import (explicit operator action) from the revision on screen. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | export async function applyImport(): Promise&lt;void&gt; { | Call, signature or argument list | Uses applyImport in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | applyImport |
| 75 | const { view, importText, preview } = useConfigStore.getState(); | Assignment / declaration | Sets or initializes state with const { view, importText, preview } = useConfigStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | if (!view \|\| !importText \|\| !preview?.can_apply) return; | Branch, loop or handler | Controls the following block with if (!view \|\| !importText \|\| !preview?.can_apply) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 77 | useConfigStore.setState({ saving: true }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 78 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 79 | const result = await api.configImportApply(importText, view.revision); | Assignment / declaration | Sets or initializes state with const result = await api.configImportApply(importText, view.revision);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | useConfigStore.setState({ view: result.view, result, importText: null, importName: null, preview: null, error: null }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 81 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 82 | useConfigStore.setState({ error: message(err) }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 83 | if (err instanceof ApiError && err.code === "REVISION_CONFLICT") void loadConfig(); | Branch, loop or handler | Controls the following block with if (err instanceof ApiError && err.code === "REVISION_CONFLICT") void loadConfig();. | Can change which calls and state updates execute. | Enclosing implementation |
| 84 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | useConfigStore.setState({ saving: false }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | export async function rollbackConfig(): Promise&lt;void&gt; { | Call, signature or argument list | Uses rollbackConfig in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rollbackConfig |
| 90 | const { view } = useConfigStore.getState(); | Assignment / declaration | Sets or initializes state with const { view } = useConfigStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | if (!view) return; | Branch, loop or handler | Controls the following block with if (!view) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 92 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | const result = await api.configRollback(view.revision); | Assignment / declaration | Sets or initializes state with const result = await api.configRollback(view.revision);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | useConfigStore.setState({ view: result.view, result, error: null }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 95 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 96 | useConfigStore.setState({ error: message(err) }); | Call, signature or argument list | Uses useConfigStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useConfigStore.setState |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-4a83fb6fdf13fe"></a>

#### 10.581 Booster_T2/dashboard/frontend/src/services/logsQuery.test.ts

- Package and format — · typescript · browser / Node.js build. 44 lines.
- Role logsQuery.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /** Stage 30: filters become a bounded query; a reply for older filters is dropped; robot ownership is never inferred. */
    2  import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
    3  import { NO_FILTERS, useLogsStore } from "@/stores/logsStore";
    4  import { useRobotStore } from "@/stores/robotStore";
    5  import mixed from "@/test/fixtures/logs_mixed.json";
    6  import registered from "@/test/fixtures/robots.json";
    7  import type { RobotDescriptor } from "@/types/robots";
    8  import { logQueryUrl } from "./apiClient";
    9  import { correlate, PAGE_LIMIT, refreshLogs, setFilters, toQuery } from "./logsQuery";
   10  
   11  describe("log queries", () => {
   12    beforeEach(() => useLogsStore.setState({ filters: NO_FILTERS, entries: [], error: null }));
   13    afterEach(() => vi.unstubAllGlobals());
   14  
   15    it("maps filters to a bounded query and leaves empty filters out", () => {
   16      expect(logQueryUrl(toQuery(NO_FILTERS))).toBe(`/api/logs?limit=${PAGE_LIMIT}&min_severity=DEBUG`);
   17      const q = toQuery({ ...NO_FILTERS, robot: "global", category: "teleop", search: " stop ", requestId: "r-1", minSeverity: "WARN" });
   18      expect(logQueryUrl(q)).toBe(`/api/logs?limit=${PAGE_LIMIT}&min_severity=WARN&robot_id=global&category=teleop&search=stop&request_id=r-1`);
   19      expect(PAGE_LIMIT).toBeLessThanOrEqual(2000);
   20    });
   21  
   22    it("the active robot never becomes a filter or an owner by itself", () => {
   23      useRobotStore.setState({ robots: registered as RobotDescriptor[], active: (registered as RobotDescriptor[])[1]! });
   24      expect(toQuery(useLogsStore.getState().filters).robot_id).toBeUndefined();
   25    });
   26  
   27    it("drops a reply for filters that changed meanwhile", async () => {
   28      let release!: (r: Response) => void;
   29      vi.stubGlobal("fetch", () => new Promise<Response>((r) => (release = r)));
   30      const old = refreshLogs();
   31      vi.stubGlobal("fetch", () => Promise.resolve(new Response("[]", { status: 200, headers: { "Content-Type": "application/json" } })));
   32      setFilters({ robot: "unitree_r1" });
   33      release(new Response(JSON.stringify(mixed), { status: 200, headers: { "Content-Type": "application/json" } }));
   34      await old;
   35      await vi.waitFor(() => expect(useLogsStore.getState().entries).toEqual([]));
   36    });
   37  
   38    it("correlation shows one id at a time", () => {
   39      vi.stubGlobal("fetch", () => Promise.resolve(new Response("[]", { status: 200, headers: { "Content-Type": "application/json" } })));
   40      setFilters({ requestId: "r-1" });
   41      correlate("taskId", "t-1");
   42      expect(useLogsStore.getState().filters).toMatchObject({ requestId: "", taskId: "t-1", sessionId: "" });
   43    });
   44  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** Stage 30: filters become a bounded query; a reply for older filters is dropped; robot ownership is never inferred. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { NO_FILTERS, useLogsStore } from "@/stores/logsStore"; | Statement / continuation | Contributes import { NO_FILTERS, useLogsStore } from "@/stores/logsStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import mixed from "@/test/fixtures/logs_mixed.json"; | Statement / continuation | Contributes import mixed from "@/test/fixtures/logs_mixed.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import registered from "@/test/fixtures/robots.json"; | Statement / continuation | Contributes import registered from "@/test/fixtures/robots.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { RobotDescriptor } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotDescriptor } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { logQueryUrl } from "./apiClient"; | Statement / continuation | Contributes import { logQueryUrl } from "./apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { correlate, PAGE_LIMIT, refreshLogs, setFilters, toQuery } from "./logsQuery"; | Statement / continuation | Contributes import { correlate, PAGE_LIMIT, refreshLogs, setFilters, toQuery } from "./logsQuery"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | describe("log queries", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 12 | beforeEach(() =&gt; useLogsStore.setState({ filters: NO_FILTERS, entries: [], error: null })); | Call, signature or argument list | Uses beforeEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | beforeEach |
| 13 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | it("maps filters to a bounded query and leaves empty filters out", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 16 | expect(logQueryUrl(toQuery(NO_FILTERS))).toBe(`/api/logs?limit=${PAGE_LIMIT}&min_severity=DEBUG`); | Assignment / declaration | Sets or initializes state with expect(logQueryUrl(toQuery(NO_FILTERS))).toBe(`/api/logs?limit=${PAGE_LIMIT}&min_severity=DEBUG`);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | const q = toQuery({ ...NO_FILTERS, robot: "global", category: "teleop", search: " stop ", requestId: "r-1", minSeverity: "WARN" }); | Assignment / declaration | Sets or initializes state with const q = toQuery({ ...NO_FILTERS, robot: "global", category: "teleop", search: " stop ", requestId: "r-1", minSeverity: "WARN" });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | expect(logQueryUrl(q)).toBe(`/api/logs?limit=${PAGE_LIMIT}&min_severity=WARN&robot_id=global&category=teleop&search=stop&request_id=r-1`); | Assignment / declaration | Sets or initializes state with expect(logQueryUrl(q)).toBe(`/api/logs?limit=${PAGE_LIMIT}&min_severity=WARN&robot_id=global&category=teleop&search=stop&request_id=r-1`);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | expect(PAGE_LIMIT).toBeLessThanOrEqual(2000); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 20 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | it("the active robot never becomes a filter or an owner by itself", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 23 | useRobotStore.setState({ robots: registered as RobotDescriptor[], active: (registered as RobotDescriptor[])[1]! }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 24 | expect(toQuery(useLogsStore.getState().filters).robot_id).toBeUndefined(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 25 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | it("drops a reply for filters that changed meanwhile", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 28 | let release!: (r: Response) =&gt; void; | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 29 | vi.stubGlobal("fetch", () =&gt; new Promise&lt;Response&gt;((r) =&gt; (release = r))); | Assignment / declaration | Sets or initializes state with vi.stubGlobal("fetch", () =&gt; new Promise&lt;Response&gt;((r) =&gt; (release = r)));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | const old = refreshLogs(); | Assignment / declaration | Sets or initializes state with const old = refreshLogs();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | vi.stubGlobal("fetch", () =&gt; Promise.resolve(new Response("[]", { status: 200, headers: { "Content-Type": "application/json" } }))); | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 32 | setFilters({ robot: "unitree_r1" }); | Call, signature or argument list | Uses setFilters in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setFilters |
| 33 | release(new Response(JSON.stringify(mixed), { status: 200, headers: { "Content-Type": "application/json" } })); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 34 | await old; | Statement / continuation | Contributes await old; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | await vi.waitFor(() =&gt; expect(useLogsStore.getState().entries).toEqual([])); | Call, signature or argument list | Uses vi.waitFor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.waitFor |
| 36 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | it("correlation shows one id at a time", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 39 | vi.stubGlobal("fetch", () =&gt; Promise.resolve(new Response("[]", { status: 200, headers: { "Content-Type": "application/json" } }))); | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 40 | setFilters({ requestId: "r-1" }); | Call, signature or argument list | Uses setFilters in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setFilters |
| 41 | correlate("taskId", "t-1"); | Call, signature or argument list | Uses correlate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | correlate |
| 42 | expect(useLogsStore.getState().filters).toMatchObject({ requestId: "", taskId: "t-1", sessionId: "" }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 43 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-958d53be44685f"></a>

#### 10.582 Booster_T2/dashboard/frontend/src/services/logsQuery.ts

- Package and format — · typescript · browser / Node.js build. 55 lines.
- Role logsQuery — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Logs page reads (Stage 30), free of React. Filters become a bounded query;
    3   * a reply for filters that changed meanwhile is dropped.
    4   */
    5  import { api, ApiError, type LogQuery } from "@/services/apiClient";
    6  import { useLogsStore, type LogFilters } from "@/stores/logsStore";
    7  import type { RobotId } from "@/types/robots";
    8  
    9  export const PAGE_LIMIT = 500;
   10  
   11  export function toQuery(f: LogFilters): LogQuery {
   12    return {
   13      limit: PAGE_LIMIT,
   14      min_severity: f.minSeverity,
   15      robot_id: f.robot || undefined,
   16      category: f.category || undefined,
   17      subsystem: f.subsystem.trim() || undefined,
   18      search: f.search.trim() || undefined,
   19      request_id: f.requestId.trim() || undefined,
   20      task_id: f.taskId.trim() || undefined,
   21      session_id: f.sessionId.trim() || undefined,
   22    };
   23  }
   24  
   25  let token = 0;
   26  
   27  export async function refreshLogs(): Promise<void> {
   28    const mine = ++token;
   29    const filters = useLogsStore.getState().filters;
   30    try {
   31      const entries = await api.logQuery(toQuery(filters));
   32      if (mine !== token || useLogsStore.getState().filters !== filters) return;
   33      useLogsStore.setState({ entries, error: null });
   34    } catch (err) {
   35      if (mine === token) useLogsStore.setState({ error: err instanceof ApiError ? err.message : "Log read failed" });
   36    }
   37  }
   38  
   39  export function setFilters(change: Partial<LogFilters>): void {
   40    useLogsStore.setState((s) => ({ filters: { ...s.filters, ...change }, selectedSeq: null }));
   41    void refreshLogs();
   42  }
   43  
   44  /** Show every entry that shares this correlation id. */
   45  export function correlate(kind: "requestId" | "taskId" | "sessionId", id: string): void {
   46    setFilters({ ...{ requestId: "", taskId: "", sessionId: "" }, [kind]: id });
   47  }
   48  
   49  export async function loadAudit(robotId: RobotId): Promise<void> {
   50    try {
   51      useLogsStore.setState({ audit: await api.audit(robotId), auditError: null });
   52    } catch (err) {
   53      useLogsStore.setState({ audit: null, auditError: err instanceof ApiError ? err.message : "Audit read failed" });
   54    }
   55  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Logs page reads (Stage 30), free of React. Filters become a bounded query; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * a reply for filters that changed meanwhile is dropped. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import { api, ApiError, type LogQuery } from "@/services/apiClient"; | Statement / continuation | Contributes import { api, ApiError, type LogQuery } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { useLogsStore, type LogFilters } from "@/stores/logsStore"; | Statement / continuation | Contributes import { useLogsStore, type LogFilters } from "@/stores/logsStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { RobotId } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotId } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | export const PAGE_LIMIT = 500; | Assignment / declaration | Sets or initializes state with export const PAGE_LIMIT = 500;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | export function toQuery(f: LogFilters): LogQuery { | Type, namespace or function declaration | Introduces export function toQuery(f: LogFilters): LogQuery {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | return { | Control transfer | Executes return { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 | limit: PAGE_LIMIT, | Statement / continuation | Contributes limit: PAGE_LIMIT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | min_severity: f.minSeverity, | Statement / continuation | Contributes min_severity: f.minSeverity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | robot_id: f.robot \|\| undefined, | Statement / continuation | Contributes robot_id: f.robot \|\| undefined, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | category: f.category \|\| undefined, | Statement / continuation | Contributes category: f.category \|\| undefined, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | subsystem: f.subsystem.trim() \|\| undefined, | Call, signature or argument list | Uses f.subsystem.trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.subsystem.trim |
| 18 | search: f.search.trim() \|\| undefined, | Call, signature or argument list | Uses f.search.trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.search.trim |
| 19 | request_id: f.requestId.trim() \|\| undefined, | Call, signature or argument list | Uses f.requestId.trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.requestId.trim |
| 20 | task_id: f.taskId.trim() \|\| undefined, | Call, signature or argument list | Uses f.taskId.trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.taskId.trim |
| 21 | session_id: f.sessionId.trim() \|\| undefined, | Call, signature or argument list | Uses f.sessionId.trim in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.sessionId.trim |
| 22 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | let token = 0; | Assignment / declaration | Sets or initializes state with let token = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | export async function refreshLogs(): Promise&lt;void&gt; { | Call, signature or argument list | Uses refreshLogs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | refreshLogs |
| 28 | const mine = ++token; | Assignment / declaration | Sets or initializes state with const mine = ++token;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | const filters = useLogsStore.getState().filters; | Assignment / declaration | Sets or initializes state with const filters = useLogsStore.getState().filters;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | const entries = await api.logQuery(toQuery(filters)); | Assignment / declaration | Sets or initializes state with const entries = await api.logQuery(toQuery(filters));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | if (mine !== token \|\| useLogsStore.getState().filters !== filters) return; | Branch, loop or handler | Controls the following block with if (mine !== token \|\| useLogsStore.getState().filters !== filters) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | useLogsStore.setState({ entries, error: null }); | Call, signature or argument list | Uses useLogsStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useLogsStore.setState |
| 34 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 35 | if (mine === token) useLogsStore.setState({ error: err instanceof ApiError ? err.message : "Log read failed" }); | Branch, loop or handler | Controls the following block with if (mine === token) useLogsStore.setState({ error: err instanceof ApiError ? err.message : "Log read failed" });. | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | export function setFilters(change: Partial&lt;LogFilters&gt;): void { | Type, namespace or function declaration | Introduces export function setFilters(change: Partial&lt;LogFilters&gt;): void {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 40 | useLogsStore.setState((s) =&gt; ({ filters: { ...s.filters, ...change }, selectedSeq: null })); | Call, signature or argument list | Uses useLogsStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useLogsStore.setState |
| 41 | void refreshLogs(); | Call, signature or argument list | Uses refreshLogs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | refreshLogs |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | /** Show every entry that shares this correlation id. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | export function correlate(kind: "requestId" \| "taskId" \| "sessionId", id: string): void { | Type, namespace or function declaration | Introduces export function correlate(kind: "requestId" \| "taskId" \| "sessionId", id: string): void {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 46 | setFilters({ ...{ requestId: "", taskId: "", sessionId: "" }, [kind]: id }); | Call, signature or argument list | Uses setFilters in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setFilters |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | export async function loadAudit(robotId: RobotId): Promise&lt;void&gt; { | Call, signature or argument list | Uses loadAudit in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadAudit |
| 50 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | useLogsStore.setState({ audit: await api.audit(robotId), auditError: null }); | Call, signature or argument list | Uses useLogsStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useLogsStore.setState |
| 52 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 53 | useLogsStore.setState({ audit: null, auditError: err instanceof ApiError ? err.message : "Audit read failed" }); | Call, signature or argument list | Uses useLogsStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useLogsStore.setState |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-ab289fc6733e0f"></a>

#### 10.583 Booster_T2/dashboard/frontend/src/services/motionRecovery.test.ts

- Package and format — · typescript · browser / Node.js build. 121 lines.
- Role motionRecovery.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 20: request identity, retries, stale status and lifecycle display on
    3   * the frontend. Real apiClient and services/robotMotions; fetch is scripted.
    4   */
    5  import { afterEach, describe, expect, it, vi } from "vitest";
    6  import dampingRecord from "@/test/fixtures/motion_record_damping.json";
    7  import statusRunning from "@/test/fixtures/motion_status_running.json";
    8  import type { MotionRequestRecord, MotionState } from "@/types/motions";
    9  import { isActiveState, motionStateView } from "@/utils/motionView";
   10  import { api } from "./apiClient";
   11  import { loadStatus, newRequestId, requestDryRun, requestSimulation, type MotionsTarget, type MotionsView } from "./robotMotions";
   12  
   13  type Step = { status: number; body: unknown } | "network" | "timeout";
   14  let posts: { url: string; body: Record<string, unknown> }[] = [];
   15  let gets: string[] = [];
   16  
   17  /** Each POST takes the next scripted step; GETs answer 200 with `getBody`. */
   18  function script(steps: Step[], getBody: unknown = []) {
   19    posts = [];
   20    gets = [];
   21    vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
   22      if ((init?.method ?? "GET") === "GET") {
   23        gets.push(url);
   24        return Promise.resolve(new Response(JSON.stringify(getBody), { status: 200 }));
   25      }
   26      posts.push({ url, body: JSON.parse(init!.body as string) });
   27      const step = steps.shift() ?? { status: 200, body: dampingRecord };
   28      if (step === "network") return Promise.reject(new TypeError("Failed to fetch"));
   29      if (step === "timeout") return Promise.reject(new DOMException("aborted", "AbortError"));
   30      return Promise.resolve(new Response(JSON.stringify(step.body), { status: step.status }));
   31    });
   32  }
   33  
   34  function view() {
   35    const calls: [string, unknown][] = [];
   36    const at = (name: string) => (v: unknown) => void calls.push([name, v]);
   37    const v: MotionsView = {
   38      catalog: at("catalog"), catalogError: at("catalogError"), loading: at("loading"), log: at("log"), last: at("last"),
   39      pending: at("pending"), requestError: at("requestError"), status: at("status"), statusError: at("statusError"),
   40    };
   41    return { v, calls, value: (name: string) => calls.filter(([n]) => n === name).at(-1)?.[1] };
   42  }
   43  
   44  const target: MotionsTarget = { client: api.motions("booster_t2"), isCurrent: () => true };
   45  
   46  afterEach(() => vi.unstubAllGlobals());
   47  
   48  describe("request identity (Stage 20)", () => {
   49    it("gives every operator action its own request id", async () => {
   50      script([]);
   51      await requestDryRun(target, view().v, "wave_hand");
   52      await requestSimulation(target, view().v, "wave_hand");
   53      const ids = posts.map((p) => p.body.request_id as string);
   54      expect(ids).toHaveLength(2);
   55      expect(ids[0]).not.toBe(ids[1]);
   56      expect(ids.every((id) => /^web-[A-Za-z0-9._:-]+$/.test(id) && id.length <= 64)).toBe(true);
   57      expect(newRequestId()).not.toBe(newRequestId());
   58    });
   59  
   60    it("retries once with the same id when no response arrives, so nothing runs twice", async () => {
   61      for (const failure of ["network", "timeout"] as const) {
   62        script([failure, { status: 200, body: dampingRecord }]);
   63        const { v, value } = view();
   64        await requestSimulation(target, v, "wave_hand");
   65        expect(posts).toHaveLength(2);
   66        expect(posts[0]!.body.request_id).toBe(posts[1]!.body.request_id);
   67        expect(value("last")).toEqual(dampingRecord as MotionRequestRecord);
   68        expect(value("requestError")).toBeNull();
   69      }
   70    });
   71  
   72    it("says the request may have run when no response ever arrives, and reloads its outcome", async () => {
   73      script(["network", "network"]);
   74      const { v, value } = view();
   75      await requestSimulation(target, v, "wave_hand");
   76      const id = posts[0]!.body.request_id as string;
   77      expect(posts.map((p) => p.body.request_id)).toEqual([id, id]);
   78      expect(value("requestError")).toBe(`No response from the backend: request ${id} may have run; the motion status and log show its outcome`);
   79      expect(gets).toEqual(["/api/robots/booster_t2/motions/log?limit=50", "/api/robots/booster_t2/motions/status"]);
   80    });
   81  
   82    it("never retries a refusal: an HTTP answer is final", async () => {
   83      const message = "Wave Hand (a) is still running; one action at a time";
   84      script([{ status: 409, body: { detail: { code: "MOTION_CONFLICT", message, robot_id: "booster_t2", retryable: false, details: null } } }]);
   85      const { v, value } = view();
   86      await requestSimulation(target, v, "handshake");
   87      expect(posts).toHaveLength(1);
   88      expect(value("requestError")).toBe(message);
   89    });
   90  });
   91  
   92  describe("stale status (Stage 20)", () => {
   93    it("keeps the last known status visible but marks it not current, until the backend answers again", async () => {
   94      vi.stubGlobal("fetch", () => Promise.reject(new TypeError("Failed to fetch")));
   95      const { v, calls, value } = view();
   96      await loadStatus(target, v);
   97      expect(calls).toEqual([["statusError", "Backend unreachable"]]); // no status overwrite: last known stays
   98      vi.stubGlobal("fetch", () => Promise.resolve(new Response(JSON.stringify(statusRunning), { status: 200 })));
   99      await loadStatus(target, v);
  100      expect(value("status")).toEqual(statusRunning);
  101      expect(value("statusError")).toBeNull(); // reconnected
  102    });
  103  });
  104  
  105  describe("lifecycle display (Stage 20)", () => {
  106    const ALL: MotionState[] = ["VALIDATED", "REJECTED", "ACCEPTED", "RUNNING", "COMPLETED", "ACKNOWLEDGED", "FAILED", "TIMED_OUT", "UNCONFIRMED"];
  107  
  108    it.each(ALL)("%s has its own label and is active only while in progress", (state) => {
  109      const view = motionStateView(state);
  110      expect(view.label).toBe(state.replace("_", " "));
  111      expect(isActiveState(state)).toBe(state === "ACCEPTED" || state === "RUNNING");
  112      expect(view.text === "Completed").toBe(state === "COMPLETED");
  113    });
  114  
  115    it("never words an unconfirmed or acknowledged outcome as finished", () => {
  116      expect(motionStateView("UNCONFIRMED").text).toBe("Outcome unknown");
  117      expect(motionStateView("ACKNOWLEDGED").text).toBe("Acknowledged (completion not reported)");
  118      expect(motionStateView("FAILED").tone).toBe("error");
  119      expect(motionStateView("TIMED_OUT").tone).toBe("warn");
  120    });
  121  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 20: request identity, retries, stale status and lifecycle display on | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * the frontend. Real apiClient and services/robotMotions; fetch is scripted. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import { afterEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import dampingRecord from "@/test/fixtures/motion_record_damping.json"; | Statement / continuation | Contributes import dampingRecord from "@/test/fixtures/motion_record_damping.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import statusRunning from "@/test/fixtures/motion_status_running.json"; | Statement / continuation | Contributes import statusRunning from "@/test/fixtures/motion_status_running.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { MotionRequestRecord, MotionState } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionRequestRecord, MotionState } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { isActiveState, motionStateView } from "@/utils/motionView"; | Statement / continuation | Contributes import { isActiveState, motionStateView } from "@/utils/motionView"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { api } from "./apiClient"; | Statement / continuation | Contributes import { api } from "./apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import { loadStatus, newRequestId, requestDryRun, requestSimulation, type MotionsTarget, type MotionsView } from "./robotMotions"; | Statement / continuation | Contributes import { loadStatus, newRequestId, requestDryRun, requestSimulation, type MotionsTarget, type MotionsView } from "./robotMotions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | type Step = { status: number; body: unknown } \| "network" \| "timeout"; | Type, namespace or function declaration | Introduces type Step = { status: number; body: unknown } \| "network" \| "timeout";. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | let posts: { url: string; body: Record&lt;string, unknown&gt; }[] = []; | Assignment / declaration | Sets or initializes state with let posts: { url: string; body: Record&lt;string, unknown&gt; }[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | let gets: string[] = []; | Assignment / declaration | Sets or initializes state with let gets: string[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | /** Each POST takes the next scripted step; GETs answer 200 with `getBody`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | function script(steps: Step[], getBody: unknown = []) { | Assignment / declaration | Sets or initializes state with function script(steps: Step[], getBody: unknown = []) {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | posts = []; | Assignment / declaration | Sets or initializes state with posts = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | gets = []; | Assignment / declaration | Sets or initializes state with gets = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | vi.stubGlobal("fetch", (url: string, init?: RequestInit) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 22 | if ((init?.method ?? "GET") === "GET") { | Branch, loop or handler | Controls the following block with if ((init?.method ?? "GET") === "GET") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | gets.push(url); | Call, signature or argument list | Uses gets.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gets.push |
| 24 | return Promise.resolve(new Response(JSON.stringify(getBody), { status: 200 })); | Control transfer | Executes return Promise.resolve(new Response(JSON.stringify(getBody), { status: 200 })); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | posts.push({ url, body: JSON.parse(init!.body as string) }); | Call, signature or argument list | Uses posts.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | posts.push |
| 27 | const step = steps.shift() ?? { status: 200, body: dampingRecord }; | Assignment / declaration | Sets or initializes state with const step = steps.shift() ?? { status: 200, body: dampingRecord };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | if (step === "network") return Promise.reject(new TypeError("Failed to fetch")); | Branch, loop or handler | Controls the following block with if (step === "network") return Promise.reject(new TypeError("Failed to fetch"));. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | if (step === "timeout") return Promise.reject(new DOMException("aborted", "AbortError")); | Branch, loop or handler | Controls the following block with if (step === "timeout") return Promise.reject(new DOMException("aborted", "AbortError"));. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | return Promise.resolve(new Response(JSON.stringify(step.body), { status: step.status })); | Control transfer | Executes return Promise.resolve(new Response(JSON.stringify(step.body), { status: step.status })); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | function view() { | Call, signature or argument list | Uses view in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view |
| 35 | const calls: [string, unknown][] = []; | Assignment / declaration | Sets or initializes state with const calls: [string, unknown][] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | const at = (name: string) =&gt; (v: unknown) =&gt; void calls.push([name, v]); | Assignment / declaration | Sets or initializes state with const at = (name: string) =&gt; (v: unknown) =&gt; void calls.push([name, v]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | const v: MotionsView = { | Assignment / declaration | Sets or initializes state with const v: MotionsView = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | catalog: at("catalog"), catalogError: at("catalogError"), loading: at("loading"), log: at("log"), last: at("last"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 39 | pending: at("pending"), requestError: at("requestError"), status: at("status"), statusError: at("statusError"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 40 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | return { v, calls, value: (name: string) =&gt; calls.filter(([n]) =&gt; n === name).at(-1)?.[1] }; | Control transfer | Executes return { v, calls, value: (name: string) =&gt; calls.filter(([n]) =&gt; n === name).at(-1)?.[1] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | const target: MotionsTarget = { client: api.motions("booster_t2"), isCurrent: () =&gt; true }; | Assignment / declaration | Sets or initializes state with const target: MotionsTarget = { client: api.motions("booster_t2"), isCurrent: () =&gt; true };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | describe("request identity (Stage 20)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 49 | it("gives every operator action its own request id", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 50 | script([]); | Call, signature or argument list | Uses script in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | script |
| 51 | await requestDryRun(target, view().v, "wave_hand"); | Call, signature or argument list | Uses requestDryRun in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestDryRun |
| 52 | await requestSimulation(target, view().v, "wave_hand"); | Call, signature or argument list | Uses requestSimulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestSimulation |
| 53 | const ids = posts.map((p) =&gt; p.body.request_id as string); | Assignment / declaration | Sets or initializes state with const ids = posts.map((p) =&gt; p.body.request_id as string);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | expect(ids).toHaveLength(2); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 55 | expect(ids[0]).not.toBe(ids[1]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 56 | expect(ids.every((id) =&gt; /^web-[A-Za-z0-9._:-]+$/.test(id) && id.length &lt;= 64)).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 57 | expect(newRequestId()).not.toBe(newRequestId()); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 58 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | it("retries once with the same id when no response arrives, so nothing runs twice", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 61 | for (const failure of ["network", "timeout"] as const) { | Branch, loop or handler | Controls the following block with for (const failure of ["network", "timeout"] as const) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | script([failure, { status: 200, body: dampingRecord }]); | Call, signature or argument list | Uses script in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | script |
| 63 | const { v, value } = view(); | Assignment / declaration | Sets or initializes state with const { v, value } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | await requestSimulation(target, v, "wave_hand"); | Call, signature or argument list | Uses requestSimulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestSimulation |
| 65 | expect(posts).toHaveLength(2); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 66 | expect(posts[0]!.body.request_id).toBe(posts[1]!.body.request_id); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 67 | expect(value("last")).toEqual(dampingRecord as MotionRequestRecord); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 68 | expect(value("requestError")).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | it("says the request may have run when no response ever arrives, and reloads its outcome", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 73 | script(["network", "network"]); | Call, signature or argument list | Uses script in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | script |
| 74 | const { v, value } = view(); | Assignment / declaration | Sets or initializes state with const { v, value } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 | await requestSimulation(target, v, "wave_hand"); | Call, signature or argument list | Uses requestSimulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestSimulation |
| 76 | const id = posts[0]!.body.request_id as string; | Assignment / declaration | Sets or initializes state with const id = posts[0]!.body.request_id as string;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | expect(posts.map((p) =&gt; p.body.request_id)).toEqual([id, id]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 78 | expect(value("requestError")).toBe(`No response from the backend: request ${id} may have run; the motion status and log show its outcome`); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 79 | expect(gets).toEqual(["/api/robots/booster_t2/motions/log?limit=50", "/api/robots/booster_t2/motions/status"]); | Assignment / declaration | Sets or initializes state with expect(gets).toEqual(["/api/robots/booster_t2/motions/log?limit=50", "/api/robots/booster_t2/motions/status"]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | it("never retries a refusal: an HTTP answer is final", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 83 | const message = "Wave Hand (a) is still running; one action at a time"; | Assignment / declaration | Sets or initializes state with const message = "Wave Hand (a) is still running; one action at a time";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 | script([{ status: 409, body: { detail: { code: "MOTION_CONFLICT", message, robot_id: "booster_t2", retryable: false, details: null } } }]); | Call, signature or argument list | Uses script in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | script |
| 85 | const { v, value } = view(); | Assignment / declaration | Sets or initializes state with const { v, value } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | await requestSimulation(target, v, "handshake"); | Call, signature or argument list | Uses requestSimulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestSimulation |
| 87 | expect(posts).toHaveLength(1); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 88 | expect(value("requestError")).toBe(message); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 89 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | describe("stale status (Stage 20)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 93 | it("keeps the last known status visible but marks it not current, until the backend answers again", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 94 | vi.stubGlobal("fetch", () =&gt; Promise.reject(new TypeError("Failed to fetch"))); | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 95 | const { v, calls, value } = view(); | Assignment / declaration | Sets or initializes state with const { v, calls, value } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | await loadStatus(target, v); | Call, signature or argument list | Uses loadStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadStatus |
| 97 | expect(calls).toEqual([["statusError", "Backend unreachable"]]); // no status overwrite: last known stays | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 98 | vi.stubGlobal("fetch", () =&gt; Promise.resolve(new Response(JSON.stringify(statusRunning), { status: 200 }))); | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 99 | await loadStatus(target, v); | Call, signature or argument list | Uses loadStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadStatus |
| 100 | expect(value("status")).toEqual(statusRunning); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 101 | expect(value("statusError")).toBeNull(); // reconnected | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 102 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | describe("lifecycle display (Stage 20)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 106 | const ALL: MotionState[] = ["VALIDATED", "REJECTED", "ACCEPTED", "RUNNING", "COMPLETED", "ACKNOWLEDGED", "FAILED", "TIMED_OUT", "UNCONFIRMED"]; | Assignment / declaration | Sets or initializes state with const ALL: MotionState[] = ["VALIDATED", "REJECTED", "ACCEPTED", "RUNNING", "COMPLETED", "ACKNOWLEDGED", "FAILED", "TIMED_OUT", "UNCONFIRMED"];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | it.each(ALL)("%s has its own label and is active only while in progress", (state) =&gt; { | Call, signature or argument list | Uses it.each in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it.each |
| 109 | const view = motionStateView(state); | Assignment / declaration | Sets or initializes state with const view = motionStateView(state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 | expect(view.label).toBe(state.replace("_", " ")); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 111 | expect(isActiveState(state)).toBe(state === "ACCEPTED" \|\| state === "RUNNING"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 112 | expect(view.text === "Completed").toBe(state === "COMPLETED"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 113 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | it("never words an unconfirmed or acknowledged outcome as finished", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 116 | expect(motionStateView("UNCONFIRMED").text).toBe("Outcome unknown"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 117 | expect(motionStateView("ACKNOWLEDGED").text).toBe("Acknowledged (completion not reported)"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 118 | expect(motionStateView("FAILED").tone).toBe("error"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 119 | expect(motionStateView("TIMED_OUT").tone).toBe("warn"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 120 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-363f6fe3ff546b"></a>

#### 10.584 Booster_T2/dashboard/frontend/src/services/motionsRouting.test.ts

- Package and format — · typescript · browser / Node.js build. 212 lines.
- Role motionsRouting.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 15: motion reads and requests name their robot
    3   * (`/api/robots/{robot_id}/motions/...`), never the legacy `/api/motions/*`
    4   * aliases, and a response for a robot that is no longer shown is dropped.
    5   * Requests go through the real apiClient and services/robotMotions with a
    6   * recording (optionally held) fetch; bodies are copied from the backend.
    7   */
    8  import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
    9  import catalogFixture from "@/test/fixtures/motion_catalog.json";
   10  import dampingRecord from "@/test/fixtures/motion_record_damping.json";
   11  import statusFixture from "@/test/fixtures/motion_status.json";
   12  import type { MotionCatalog, MotionRequestRecord } from "@/types/motions";
   13  import type { RobotId } from "@/types/robots";
   14  import { api, ApiError } from "./apiClient";
   15  import { loadCatalog, loadLog, loadStatus, motionsRobot, requestDryRun, requestSimulation, type MotionsTarget, type MotionsView } from "./robotMotions";
   16  
   17  interface Sent {
   18    url: string;
   19    method: string;
   20    body: unknown;
   21  }
   22  let sent: Sent[] = [];
   23  let held: (() => void)[] = [];
   24  
   25  /** Records every request; with `hold`, replies only when release() is called. */
   26  function recordFetch(status = 200, reply: unknown = {}, hold = false) {
   27    sent = [];
   28    held = [];
   29    vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
   30      sent.push({ url, method: init?.method ?? "GET", body: init?.body ? JSON.parse(init.body as string) : undefined });
   31      const response = () => new Response(JSON.stringify(reply), { status, headers: { "Content-Type": "application/json" } });
   32      return hold ? new Promise<Response>((resolve) => held.push(() => resolve(response()))) : Promise.resolve(response());
   33    });
   34  }
   35  const release = async () => {
   36    held.forEach((r) => r());
   37    await new Promise((r) => setTimeout(r, 0));
   38  };
   39  
   40  /** A view that records what it was told, in order. */
   41  function recordingView() {
   42    const calls: [string, unknown][] = [];
   43    const at = (name: string) => (value: unknown) => void calls.push([name, value]);
   44    const view: MotionsView = {
   45      catalog: at("catalog"),
   46      catalogError: at("catalogError"),
   47      loading: at("loading"),
   48      log: at("log"),
   49      last: at("last"),
   50      pending: at("pending"),
   51      requestError: at("requestError"),
   52      status: at("status"),
   53      statusError: at("statusError"),
   54    };
   55    return { view, calls, names: () => calls.map(([n]) => n) };
   56  }
   57  
   58  /** The page shows `shown.robot`; a target for `robotId` is current only while it is that robot. */
   59  const shown = { robot: "booster_t2" as RobotId };
   60  const target = (robotId: RobotId): MotionsTarget => ({ client: api.motions(robotId), isCurrent: () => shown.robot === robotId });
   61  
   62  beforeEach(() => {
   63    shown.robot = "booster_t2";
   64  });
   65  afterEach(() => vi.unstubAllGlobals());
   66  
   67  describe("motions client (Stage 15)", () => {
   68    it("names the robot in every motion route", async () => {
   69      recordFetch(200, []);
   70      const m = api.motions("booster_t2");
   71      await m.catalog();
   72      await m.log(20);
   73      await m.request("wave_hand");
   74      await m.request("hand_grasp_left", "dry_run", 0.4);
   75      await m.status();
   76      expect(sent).toEqual([
   77        { url: "/api/robots/booster_t2/motions/catalog", method: "GET", body: undefined },
   78        { url: "/api/robots/booster_t2/motions/log?limit=20", method: "GET", body: undefined },
   79        { url: "/api/robots/booster_t2/motions/wave_hand/request", method: "POST", body: { mode: "dry_run" } },
   80        { url: "/api/robots/booster_t2/motions/hand_grasp_left/request", method: "POST", body: { mode: "dry_run", closure: 0.4 } },
   81        { url: "/api/robots/booster_t2/motions/status", method: "GET", body: undefined },
   82      ]);
   83      expect(sent.some((s) => s.url.startsWith("/api/motions/"))).toBe(false);
   84    });
   85  
   86    it("refuses 'active' for requests and reads without sending anything", async () => {
   87      recordFetch();
   88      const m = api.motions("active" as RobotId);
   89      for (const call of [() => m.request("wave_hand"), () => m.catalog(), () => m.log(), () => m.status()]) {
   90        const err = (await call().catch((e: unknown) => e)) as ApiError;
   91        expect(err).toBeInstanceOf(ApiError);
   92        expect(err.code).toBe("EXPLICIT_ROBOT_REQUIRED");
   93      }
   94      expect(sent).toEqual([]);
   95    });
   96  
   97    it("escapes robot and action ids into one path segment each", async () => {
   98      recordFetch(200, {});
   99      await api.motions("booster_t2").request("a/../b");
  100      expect(sent[0]!.url).toBe("/api/robots/booster_t2/motions/a%2F..%2Fb/request");
  101    });
  102  });
  103  
  104  describe("robot switch (Stage 15)", () => {
  105    it("reads and requests only for the active robot with a motions path", () => {
  106      expect(motionsRobot("booster_t2", true)).toBe("booster_t2");
  107      expect(motionsRobot("unitree_r1", false)).toBeNull(); // integration pending: no request at all
  108      expect(motionsRobot(null, true)).toBeNull();
  109    });
  110  
  111    it("a dry run for the shown robot updates its view", async () => {
  112      recordFetch(200, dampingRecord);
  113      const { view, calls, names } = recordingView();
  114      await requestDryRun(target("booster_t2"), view, "mode_damping");
  115      expect(names()).toEqual(["pending", "requestError", "last", "log", "status", "statusError", "pending"]);
  116      expect(calls[2]![1]).toEqual(dampingRecord as MotionRequestRecord);
  117      // The page only ever dry-runs: the request body says so.
  118      expect(sent[0]).toMatchObject({ url: "/api/robots/booster_t2/motions/mode_damping/request", body: { mode: "dry_run" } });
  119    });
  120  
  121    it("a request built for robot A stays on A, and A's late result never reaches B's view", async () => {
  122      recordFetch(200, dampingRecord, true);
  123      const { view, names } = recordingView();
  124      const inFlight = requestDryRun(target("booster_t2"), view, "mode_damping");
  125      shown.robot = "unitree_r1"; // the operator switches robots while A's request is in flight
  126      await release();
  127      await inFlight;
  128      expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/motions/mode_damping/request"]);
  129      expect(names()).toEqual(["pending", "requestError"]); // set before sending; nothing after the switch
  130    });
  131  
  132    it("future requests follow the selection", async () => {
  133      recordFetch(409, { detail: { code: "ROBOT_INTEGRATION_PENDING", message: "Unitree R1: motions integration is pending", robot_id: "unitree_r1", retryable: false, details: null } });
  134      shown.robot = "unitree_r1";
  135      const { view, calls } = recordingView();
  136      await loadCatalog(target("unitree_r1"), view);
  137      expect(sent.map((s) => s.url)).toEqual(["/api/robots/unitree_r1/motions/catalog"]);
  138      expect(calls).toContainEqual(["catalogError", "Unitree R1: motions integration is pending"]);
  139    });
  140  
  141    it("a stale catalog, log or error of the previous robot is dropped", async () => {
  142      recordFetch(200, catalogFixture as MotionCatalog, true);
  143      const { view, names } = recordingView();
  144      const catalog = loadCatalog(target("booster_t2"), view);
  145      const log = loadLog(target("booster_t2"), view);
  146      shown.robot = "unitree_r1";
  147      await release();
  148      await Promise.all([catalog, log]);
  149      expect(names()).toEqual(["loading"]); // only the start, before the switch
  150  
  151      recordFetch(200, statusFixture, true);
  152      const stale = recordingView();
  153      const status = loadStatus(target("booster_t2"), stale.view);
  154      shown.robot = "unitree_r1";
  155      await release();
  156      await status;
  157      expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/motions/status"]);
  158      expect(stale.names()).toEqual([]); // A's motion status never reaches B's view
  159  
  160      recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message: "switching", robot_id: "booster_t2", retryable: true, details: null } }, true);
  161      const late = recordingView();
  162      const refused = requestDryRun(target("booster_t2"), late.view, "wave_hand");
  163      await release();
  164      await refused;
  165      expect(late.names()).toEqual(["pending", "requestError"]);
  166    });
  167  });
  168  
  169  describe("backend refusals keep the common error model", () => {
  170    it("a refused dry run shows the backend's message", async () => {
  171      const message = "command refused: booster_t2 is CONNECTING; only STOP is accepted";
  172      recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message, robot_id: "booster_t2", retryable: true, details: { reason: "connection" } } });
  173      const { view, calls } = recordingView();
  174      await requestDryRun(target("booster_t2"), view, "wave_hand");
  175      expect(calls).toContainEqual(["requestError", message]);
  176      expect(calls.at(-1)).toEqual(["pending", null]);
  177    });
  178  
  179    it("an unknown motion is a 404 with the common body", async () => {
  180      recordFetch(404, { detail: { code: "NOT_FOUND", message: "Unknown motion 'backflip'", robot_id: "booster_t2", retryable: false, details: { action_id: "backflip" } } });
  181      const err = (await api.motions("booster_t2").request("backflip").catch((e: unknown) => e)) as ApiError;
  182      expect([err.status, err.code, err.message, err.robotId]).toEqual([404, "NOT_FOUND", "Unknown motion 'backflip'", "booster_t2"]);
  183    });
  184  });
  185  
  186  describe("simulation requests (Stage 18)", () => {
  187    it("sends mode simulate to the robot-scoped route", async () => {
  188      recordFetch(200, dampingRecord);
  189      const { view, names } = recordingView();
  190      await requestSimulation(target("booster_t2"), view, "wave_hand");
  191      expect(sent[0]).toMatchObject({ url: "/api/robots/booster_t2/motions/wave_hand/request", method: "POST", body: { mode: "simulate" } });
  192      expect(names()).toEqual(["pending", "requestError", "last", "log", "status", "statusError", "pending"]);
  193    });
  194  
  195    it("a simulation started for robot A never reports into robot B's view", async () => {
  196      recordFetch(200, dampingRecord, true);
  197      const { view, names } = recordingView();
  198      const inFlight = requestSimulation(target("booster_t2"), view, "wave_hand");
  199      shown.robot = "unitree_r1";
  200      await release();
  201      await inFlight;
  202      expect(names()).toEqual(["pending", "requestError"]);
  203    });
  204  
  205    it("a second motion while one runs shows the backend's conflict", async () => {
  206      const message = "Wave Hand (sim-1) is still running; one action at a time";
  207      recordFetch(409, { detail: { code: "MOTION_CONFLICT", message, robot_id: "booster_t2", retryable: false, details: { reason: "busy", active_request_id: "sim-1" } } });
  208      const { view, calls } = recordingView();
  209      await requestSimulation(target("booster_t2"), view, "handshake");
  210      expect(calls).toContainEqual(["requestError", message]);
  211    });
  212  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 15: motion reads and requests name their robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * (`/api/robots/{robot_id}/motions/...`), never the legacy `/api/motions/*` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * aliases, and a response for a robot that is no longer shown is dropped. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * Requests go through the real apiClient and services/robotMotions with a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * recording (optionally held) fetch; bodies are copied from the backend. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import catalogFixture from "@/test/fixtures/motion_catalog.json"; | Statement / continuation | Contributes import catalogFixture from "@/test/fixtures/motion_catalog.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import dampingRecord from "@/test/fixtures/motion_record_damping.json"; | Statement / continuation | Contributes import dampingRecord from "@/test/fixtures/motion_record_damping.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import statusFixture from "@/test/fixtures/motion_status.json"; | Statement / continuation | Contributes import statusFixture from "@/test/fixtures/motion_status.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import type { MotionCatalog, MotionRequestRecord } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionCatalog, MotionRequestRecord } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | import type { RobotId } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotId } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | import { api, ApiError } from "./apiClient"; | Statement / continuation | Contributes import { api, ApiError } from "./apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | import { loadCatalog, loadLog, loadStatus, motionsRobot, requestDryRun, requestSimulation, type MotionsTarget, type MotionsView } from "./robotMotions"; | Statement / continuation | Contributes import { loadCatalog, loadLog, loadStatus, motionsRobot, requestDryRun, requestSimulation, type MotionsTarget, type MotionsView } from "./robotMotion… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | interface Sent { | Type, namespace or function declaration | Introduces interface Sent {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 18 | url: string; | Statement / continuation | Contributes url: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | method: string; | Statement / continuation | Contributes method: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | body: unknown; | Statement / continuation | Contributes body: unknown; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | let sent: Sent[] = []; | Assignment / declaration | Sets or initializes state with let sent: Sent[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | let held: (() =&gt; void)[] = []; | Assignment / declaration | Sets or initializes state with let held: (() =&gt; void)[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | /** Records every request; with `hold`, replies only when release() is called. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | function recordFetch(status = 200, reply: unknown = {}, hold = false) { | Assignment / declaration | Sets or initializes state with function recordFetch(status = 200, reply: unknown = {}, hold = false) {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | sent = []; | Assignment / declaration | Sets or initializes state with sent = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | held = []; | Assignment / declaration | Sets or initializes state with held = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | vi.stubGlobal("fetch", (url: string, init?: RequestInit) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 30 | sent.push({ url, method: init?.method ?? "GET", body: init?.body ? JSON.parse(init.body as string) : undefined }); | Call, signature or argument list | Uses sent.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sent.push |
| 31 | const response = () =&gt; new Response(JSON.stringify(reply), { status, headers: { "Content-Type": "application/json" } }); | Assignment / declaration | Sets or initializes state with const response = () =&gt; new Response(JSON.stringify(reply), { status, headers: { "Content-Type": "application/json" } });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | return hold ? new Promise&lt;Response&gt;((resolve) =&gt; held.push(() =&gt; resolve(response()))) : Promise.resolve(response()); | Control transfer | Executes return hold ? new Promise&lt;Response&gt;((resolve) =&gt; held.push(() =&gt; resolve(response()))) : Promise.resolve(response()); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | const release = async () =&gt; { | Assignment / declaration | Sets or initializes state with const release = async () =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | held.forEach((r) =&gt; r()); | Call, signature or argument list | Uses held.forEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | held.forEach |
| 37 | await new Promise((r) =&gt; setTimeout(r, 0)); | Call, signature or argument list | Uses Promise in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Promise |
| 38 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | /** A view that records what it was told, in order. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | function recordingView() { | Call, signature or argument list | Uses recordingView in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordingView |
| 42 | const calls: [string, unknown][] = []; | Assignment / declaration | Sets or initializes state with const calls: [string, unknown][] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | const at = (name: string) =&gt; (value: unknown) =&gt; void calls.push([name, value]); | Assignment / declaration | Sets or initializes state with const at = (name: string) =&gt; (value: unknown) =&gt; void calls.push([name, value]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | const view: MotionsView = { | Assignment / declaration | Sets or initializes state with const view: MotionsView = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | catalog: at("catalog"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 46 | catalogError: at("catalogError"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 47 | loading: at("loading"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 48 | log: at("log"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 49 | last: at("last"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 50 | pending: at("pending"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 51 | requestError: at("requestError"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 52 | status: at("status"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 53 | statusError: at("statusError"), | Call, signature or argument list | Uses at in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | at |
| 54 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | return { view, calls, names: () =&gt; calls.map(([n]) =&gt; n) }; | Control transfer | Executes return { view, calls, names: () =&gt; calls.map(([n]) =&gt; n) }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | /** The page shows `shown.robot`; a target for `robotId` is current only while it is that robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | const shown = { robot: "booster_t2" as RobotId }; | Assignment / declaration | Sets or initializes state with const shown = { robot: "booster_t2" as RobotId };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | const target = (robotId: RobotId): MotionsTarget =&gt; ({ client: api.motions(robotId), isCurrent: () =&gt; shown.robot === robotId }); | Assignment / declaration | Sets or initializes state with const target = (robotId: RobotId): MotionsTarget =&gt; ({ client: api.motions(robotId), isCurrent: () =&gt; shown.robot === robotId });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | beforeEach(() =&gt; { | Call, signature or argument list | Uses beforeEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | beforeEach |
| 63 | shown.robot = "booster_t2"; | Assignment / declaration | Sets or initializes state with shown.robot = "booster_t2";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | describe("motions client (Stage 15)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 68 | it("names the robot in every motion route", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 69 | recordFetch(200, []); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 70 | const m = api.motions("booster_t2"); | Assignment / declaration | Sets or initializes state with const m = api.motions("booster_t2");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | await m.catalog(); | Call, signature or argument list | Uses m.catalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | m.catalog |
| 72 | await m.log(20); | Call, signature or argument list | Uses m.log in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | m.log |
| 73 | await m.request("wave_hand"); | Call, signature or argument list | Uses m.request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | m.request |
| 74 | await m.request("hand_grasp_left", "dry_run", 0.4); | Call, signature or argument list | Uses m.request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | m.request |
| 75 | await m.status(); | Call, signature or argument list | Uses m.status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | m.status |
| 76 | expect(sent).toEqual([ | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 77 | { url: "/api/robots/booster_t2/motions/catalog", method: "GET", body: undefined }, | Statement / continuation | Contributes { url: "/api/robots/booster_t2/motions/catalog", method: "GET", body: undefined }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | { url: "/api/robots/booster_t2/motions/log?limit=20", method: "GET", body: undefined }, | Assignment / declaration | Sets or initializes state with { url: "/api/robots/booster_t2/motions/log?limit=20", method: "GET", body: undefined },. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | { url: "/api/robots/booster_t2/motions/wave_hand/request", method: "POST", body: { mode: "dry_run" } }, | Statement / continuation | Contributes { url: "/api/robots/booster_t2/motions/wave_hand/request", method: "POST", body: { mode: "dry_run" } }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | { url: "/api/robots/booster_t2/motions/hand_grasp_left/request", method: "POST", body: { mode: "dry_run", closure: 0.4 } }, | Statement / continuation | Contributes { url: "/api/robots/booster_t2/motions/hand_grasp_left/request", method: "POST", body: { mode: "dry_run", closure: 0.4 } }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | { url: "/api/robots/booster_t2/motions/status", method: "GET", body: undefined }, | Statement / continuation | Contributes { url: "/api/robots/booster_t2/motions/status", method: "GET", body: undefined }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | ]); | Statement / continuation | Contributes ]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | expect(sent.some((s) =&gt; s.url.startsWith("/api/motions/"))).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 84 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | it("refuses 'active' for requests and reads without sending anything", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 87 | recordFetch(); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 88 | const m = api.motions("active" as RobotId); | Assignment / declaration | Sets or initializes state with const m = api.motions("active" as RobotId);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | for (const call of [() =&gt; m.request("wave_hand"), () =&gt; m.catalog(), () =&gt; m.log(), () =&gt; m.status()]) { | Branch, loop or handler | Controls the following block with for (const call of [() =&gt; m.request("wave_hand"), () =&gt; m.catalog(), () =&gt; m.log(), () =&gt; m.status()]) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 90 | const err = (await call().catch((e: unknown) =&gt; e)) as ApiError; | Assignment / declaration | Sets or initializes state with const err = (await call().catch((e: unknown) =&gt; e)) as ApiError;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | expect(err).toBeInstanceOf(ApiError); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 92 | expect(err.code).toBe("EXPLICIT_ROBOT_REQUIRED"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | expect(sent).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 95 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | it("escapes robot and action ids into one path segment each", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 98 | recordFetch(200, {}); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 99 | await api.motions("booster_t2").request("a/../b"); | Call, signature or argument list | Uses api.motions in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.motions |
| 100 | expect(sent[0]!.url).toBe("/api/robots/booster_t2/motions/a%2F..%2Fb/request"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 101 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | describe("robot switch (Stage 15)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 105 | it("reads and requests only for the active robot with a motions path", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 106 | expect(motionsRobot("booster_t2", true)).toBe("booster_t2"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 107 | expect(motionsRobot("unitree_r1", false)).toBeNull(); // integration pending: no request at all | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 108 | expect(motionsRobot(null, true)).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 109 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | it("a dry run for the shown robot updates its view", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 112 | recordFetch(200, dampingRecord); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 113 | const { view, calls, names } = recordingView(); | Assignment / declaration | Sets or initializes state with const { view, calls, names } = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 114 | await requestDryRun(target("booster_t2"), view, "mode_damping"); | Call, signature or argument list | Uses requestDryRun in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestDryRun |
| 115 | expect(names()).toEqual(["pending", "requestError", "last", "log", "status", "statusError", "pending"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 116 | expect(calls[2]![1]).toEqual(dampingRecord as MotionRequestRecord); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 117 | // The page only ever dry-runs: the request body says so. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | expect(sent[0]).toMatchObject({ url: "/api/robots/booster_t2/motions/mode_damping/request", body: { mode: "dry_run" } }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 119 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | it("a request built for robot A stays on A, and A's late result never reaches B's view", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 122 | recordFetch(200, dampingRecord, true); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 123 | const { view, names } = recordingView(); | Assignment / declaration | Sets or initializes state with const { view, names } = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | const inFlight = requestDryRun(target("booster_t2"), view, "mode_damping"); | Assignment / declaration | Sets or initializes state with const inFlight = requestDryRun(target("booster_t2"), view, "mode_damping");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | shown.robot = "unitree_r1"; // the operator switches robots while A's request is in flight | Assignment / declaration | Sets or initializes state with shown.robot = "unitree_r1"; // the operator switches robots while A's request is in flight. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 | await release(); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 127 | await inFlight; | Statement / continuation | Contributes await inFlight; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | expect(sent.map((s) =&gt; s.url)).toEqual(["/api/robots/booster_t2/motions/mode_damping/request"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 129 | expect(names()).toEqual(["pending", "requestError"]); // set before sending; nothing after the switch | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 130 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | it("future requests follow the selection", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 133 | recordFetch(409, { detail: { code: "ROBOT_INTEGRATION_PENDING", message: "Unitree R1: motions integration is pending", robot_id: "unitree_r1", retryable: false, details: null } }); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 134 | shown.robot = "unitree_r1"; | Assignment / declaration | Sets or initializes state with shown.robot = "unitree_r1";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 135 | const { view, calls } = recordingView(); | Assignment / declaration | Sets or initializes state with const { view, calls } = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | await loadCatalog(target("unitree_r1"), view); | Call, signature or argument list | Uses loadCatalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadCatalog |
| 137 | expect(sent.map((s) =&gt; s.url)).toEqual(["/api/robots/unitree_r1/motions/catalog"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 138 | expect(calls).toContainEqual(["catalogError", "Unitree R1: motions integration is pending"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 139 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | it("a stale catalog, log or error of the previous robot is dropped", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 142 | recordFetch(200, catalogFixture as MotionCatalog, true); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 143 | const { view, names } = recordingView(); | Assignment / declaration | Sets or initializes state with const { view, names } = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 144 | const catalog = loadCatalog(target("booster_t2"), view); | Assignment / declaration | Sets or initializes state with const catalog = loadCatalog(target("booster_t2"), view);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 145 | const log = loadLog(target("booster_t2"), view); | Assignment / declaration | Sets or initializes state with const log = loadLog(target("booster_t2"), view);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 | shown.robot = "unitree_r1"; | Assignment / declaration | Sets or initializes state with shown.robot = "unitree_r1";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | await release(); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 148 | await Promise.all([catalog, log]); | Call, signature or argument list | Uses Promise.all in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Promise.all |
| 149 | expect(names()).toEqual(["loading"]); // only the start, before the switch | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | recordFetch(200, statusFixture, true); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 152 | const stale = recordingView(); | Assignment / declaration | Sets or initializes state with const stale = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 153 | const status = loadStatus(target("booster_t2"), stale.view); | Assignment / declaration | Sets or initializes state with const status = loadStatus(target("booster_t2"), stale.view);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 154 | shown.robot = "unitree_r1"; | Assignment / declaration | Sets or initializes state with shown.robot = "unitree_r1";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 155 | await release(); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 156 | await status; | Statement / continuation | Contributes await status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | expect(sent.map((s) =&gt; s.url)).toEqual(["/api/robots/booster_t2/motions/status"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 158 | expect(stale.names()).toEqual([]); // A's motion status never reaches B's view | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message: "switching", robot_id: "booster_t2", retryable: true, details: null } }, true); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 161 | const late = recordingView(); | Assignment / declaration | Sets or initializes state with const late = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 162 | const refused = requestDryRun(target("booster_t2"), late.view, "wave_hand"); | Assignment / declaration | Sets or initializes state with const refused = requestDryRun(target("booster_t2"), late.view, "wave_hand");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 163 | await release(); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 164 | await refused; | Statement / continuation | Contributes await refused; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | expect(late.names()).toEqual(["pending", "requestError"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 166 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | describe("backend refusals keep the common error model", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 170 | it("a refused dry run shows the backend's message", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 171 | const message = "command refused: booster_t2 is CONNECTING; only STOP is accepted"; | Assignment / declaration | Sets or initializes state with const message = "command refused: booster_t2 is CONNECTING; only STOP is accepted";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 172 | recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message, robot_id: "booster_t2", retryable: true, details: { reason: "connection" } } }); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 173 | const { view, calls } = recordingView(); | Assignment / declaration | Sets or initializes state with const { view, calls } = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 174 | await requestDryRun(target("booster_t2"), view, "wave_hand"); | Call, signature or argument list | Uses requestDryRun in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestDryRun |
| 175 | expect(calls).toContainEqual(["requestError", message]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 176 | expect(calls.at(-1)).toEqual(["pending", null]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 177 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | it("an unknown motion is a 404 with the common body", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 180 | recordFetch(404, { detail: { code: "NOT_FOUND", message: "Unknown motion 'backflip'", robot_id: "booster_t2", retryable: false, details: { action_id: "backflip" } } }); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 181 | const err = (await api.motions("booster_t2").request("backflip").catch((e: unknown) =&gt; e)) as ApiError; | Assignment / declaration | Sets or initializes state with const err = (await api.motions("booster_t2").request("backflip").catch((e: unknown) =&gt; e)) as ApiError;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 182 | expect([err.status, err.code, err.message, err.robotId]).toEqual([404, "NOT_FOUND", "Unknown motion 'backflip'", "booster_t2"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 183 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | describe("simulation requests (Stage 18)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 187 | it("sends mode simulate to the robot-scoped route", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 188 | recordFetch(200, dampingRecord); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 189 | const { view, names } = recordingView(); | Assignment / declaration | Sets or initializes state with const { view, names } = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 190 | await requestSimulation(target("booster_t2"), view, "wave_hand"); | Call, signature or argument list | Uses requestSimulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestSimulation |
| 191 | expect(sent[0]).toMatchObject({ url: "/api/robots/booster_t2/motions/wave_hand/request", method: "POST", body: { mode: "simulate" } }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 192 | expect(names()).toEqual(["pending", "requestError", "last", "log", "status", "statusError", "pending"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 193 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | it("a simulation started for robot A never reports into robot B's view", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 196 | recordFetch(200, dampingRecord, true); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 197 | const { view, names } = recordingView(); | Assignment / declaration | Sets or initializes state with const { view, names } = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 198 | const inFlight = requestSimulation(target("booster_t2"), view, "wave_hand"); | Assignment / declaration | Sets or initializes state with const inFlight = requestSimulation(target("booster_t2"), view, "wave_hand");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 199 | shown.robot = "unitree_r1"; | Assignment / declaration | Sets or initializes state with shown.robot = "unitree_r1";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 200 | await release(); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 201 | await inFlight; | Statement / continuation | Contributes await inFlight; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | expect(names()).toEqual(["pending", "requestError"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 203 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | it("a second motion while one runs shows the backend's conflict", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 206 | const message = "Wave Hand (sim-1) is still running; one action at a time"; | Assignment / declaration | Sets or initializes state with const message = "Wave Hand (sim-1) is still running; one action at a time";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 | recordFetch(409, { detail: { code: "MOTION_CONFLICT", message, robot_id: "booster_t2", retryable: false, details: { reason: "busy", active_request_id: "sim-1" } } }); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 208 | const { view, calls } = recordingView(); | Assignment / declaration | Sets or initializes state with const { view, calls } = recordingView();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 209 | await requestSimulation(target("booster_t2"), view, "handshake"); | Call, signature or argument list | Uses requestSimulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestSimulation |
| 210 | expect(calls).toContainEqual(["requestError", message]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 211 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8ed9def2382308"></a>

#### 10.585 Booster_T2/dashboard/frontend/src/services/replayPlayer.test.ts

- Package and format — · typescript · browser / Node.js build. 85 lines.
- Role replayPlayer.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 29: replay playback reads recorded data only; it never touches a live
    3   * store or a command client, a stale state reply never shows, and the active
    4   * robot never changes the selected session or its owner.
    5   */
    6  import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
    7  import { useRobotStore } from "@/stores/robotStore";
    8  import { useReplayStore } from "@/stores/replayStore";
    9  import { useSensorStore } from "@/stores/sensorStore";
   10  import { useTelemetryStore } from "@/stores/telemetryStore";
   11  import registered from "@/test/fixtures/robots.json";
   12  import sessionsFixture from "@/test/fixtures/replay_sessions.json";
   13  import stateMid from "@/test/fixtures/replay_state_booster_mid.json";
   14  import type { RobotDescriptor } from "@/types/robots";
   15  import type { ReplaySessionInfo, ReplaySessionList, ReplayState } from "@/types/replay";
   16  import { idleTimeline } from "@/utils/replayTimeline";
   17  import { loadState, replayControls, selectSession } from "./replayPlayer";
   18  
   19  const sessions = (sessionsFixture as ReplaySessionList).sessions;
   20  const booster = sessions.find((s) => s.session_id === "booster_t2-telemetry")! as ReplaySessionInfo;
   21  const malformed = sessions.find((s) => s.session_id === "malformed")! as ReplaySessionInfo;
   22  const ROBOTS = registered as RobotDescriptor[];
   23  
   24  function respond(body: unknown) {
   25    const urls: string[] = [];
   26    vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
   27      urls.push(`${init?.method ?? "GET"} ${url}`);
   28      return Promise.resolve(new Response(JSON.stringify(body), { status: 200, headers: { "Content-Type": "application/json" } }));
   29    });
   30    return urls;
   31  }
   32  
   33  describe("replay playback", () => {
   34    beforeEach(() => useReplayStore.setState({ sessions: null, selectedId: null, timeline: idleTimeline(), state: null, stateError: null }));
   35    afterEach(() => vi.unstubAllGlobals());
   36  
   37    it("selecting a valid session loads its state at 0; an invalid one is an error and loads nothing", async () => {
   38      const urls = respond(stateMid);
   39      selectSession(booster, () => 0);
   40      await vi.waitFor(() => expect(useReplayStore.getState().state).not.toBeNull());
   41      expect(urls).toEqual([`GET /api/replay/sessions/booster_t2-telemetry/state?offset_ns=0`]);
   42      selectSession(malformed, () => 0);
   43      expect(useReplayStore.getState()).toMatchObject({ state: null, timeline: { status: "ERROR" } });
   44      expect(urls).toHaveLength(1);
   45    });
   46  
   47    it("only GETs replay routes: no command, teleop or live route is ever called", async () => {
   48      const urls = respond(stateMid);
   49      selectSession(booster, () => 0);
   50      replayControls.play(0);
   51      replayControls.tick(() => 400);
   52      replayControls.seek(200_000_000, () => 500);
   53      replayControls.rate(4, 600);
   54      replayControls.pause(700);
   55      replayControls.stop(() => 800);
   56      await vi.waitFor(() => expect(urls.length).toBeGreaterThanOrEqual(4));
   57      expect(urls.every((u) => u.startsWith("GET /api/replay/"))).toBe(true);
   58    });
   59  
   60    it("a late state reply after a seek or another selection is dropped (no state from another position)", async () => {
   61      let release!: (r: Response) => void;
   62      vi.stubGlobal("fetch", () => new Promise<Response>((r) => (release = r)));
   63      useReplayStore.setState({ selectedId: booster.session_id, timeline: idleTimeline(booster.duration_ns!) });
   64      const first = loadState(booster.session_id, 900_000_000, () => 0); // an older position
   65      const later = { ...(stateMid as ReplayState), offset_ns: 100 };
   66      vi.stubGlobal("fetch", () => Promise.resolve(new Response(JSON.stringify(later), { status: 200, headers: { "Content-Type": "application/json" } })));
   67      await loadState(booster.session_id, 100, () => 0); // the current seek
   68      release(new Response(JSON.stringify({ ...(stateMid as ReplayState), offset_ns: 900_000_000 }), { status: 200, headers: { "Content-Type": "application/json" } }));
   69      await first;
   70      expect(useReplayStore.getState().state?.offset_ns).toBe(100);
   71    });
   72  
   73    it("replay never writes live stores and a robot switch does not change the replay", async () => {
   74      respond(stateMid);
   75      useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready" });
   76      const telemetry = useTelemetryStore.getState().snapshot;
   77      const sensors = useSensorStore.getState().snapshot;
   78      selectSession(booster, () => 0);
   79      await vi.waitFor(() => expect(useReplayStore.getState().state).not.toBeNull());
   80      useRobotStore.setState({ active: { ...ROBOTS[1]!, integration_state: "available", selectable: true } });
   81      expect(useReplayStore.getState()).toMatchObject({ selectedId: "booster_t2-telemetry", state: { robot_id: "booster_t2", source: "REPLAY" } });
   82      expect(useTelemetryStore.getState().snapshot).toBe(telemetry);
   83      expect(useSensorStore.getState().snapshot).toBe(sensors);
   84    });
   85  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 29: replay playback reads recorded data only; it never touches a live | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * store or a command client, a stale state reply never shows, and the active | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * robot never changes the selected session or its owner. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { useReplayStore } from "@/stores/replayStore"; | Statement / continuation | Contributes import { useReplayStore } from "@/stores/replayStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { useSensorStore } from "@/stores/sensorStore"; | Statement / continuation | Contributes import { useSensorStore } from "@/stores/sensorStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { useTelemetryStore } from "@/stores/telemetryStore"; | Statement / continuation | Contributes import { useTelemetryStore } from "@/stores/telemetryStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import registered from "@/test/fixtures/robots.json"; | Statement / continuation | Contributes import registered from "@/test/fixtures/robots.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import sessionsFixture from "@/test/fixtures/replay_sessions.json"; | Statement / continuation | Contributes import sessionsFixture from "@/test/fixtures/replay_sessions.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | import stateMid from "@/test/fixtures/replay_state_booster_mid.json"; | Statement / continuation | Contributes import stateMid from "@/test/fixtures/replay_state_booster_mid.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | import type { RobotDescriptor } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotDescriptor } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | import type { ReplaySessionInfo, ReplaySessionList, ReplayState } from "@/types/replay"; | Statement / continuation | Contributes import type { ReplaySessionInfo, ReplaySessionList, ReplayState } from "@/types/replay"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | import { idleTimeline } from "@/utils/replayTimeline"; | Statement / continuation | Contributes import { idleTimeline } from "@/utils/replayTimeline"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | import { loadState, replayControls, selectSession } from "./replayPlayer"; | Statement / continuation | Contributes import { loadState, replayControls, selectSession } from "./replayPlayer"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const sessions = (sessionsFixture as ReplaySessionList).sessions; | Assignment / declaration | Sets or initializes state with const sessions = (sessionsFixture as ReplaySessionList).sessions;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | const booster = sessions.find((s) =&gt; s.session_id === "booster_t2-telemetry")! as ReplaySessionInfo; | Assignment / declaration | Sets or initializes state with const booster = sessions.find((s) =&gt; s.session_id === "booster_t2-telemetry")! as ReplaySessionInfo;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | const malformed = sessions.find((s) =&gt; s.session_id === "malformed")! as ReplaySessionInfo; | Assignment / declaration | Sets or initializes state with const malformed = sessions.find((s) =&gt; s.session_id === "malformed")! as ReplaySessionInfo;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | const ROBOTS = registered as RobotDescriptor[]; | Assignment / declaration | Sets or initializes state with const ROBOTS = registered as RobotDescriptor[];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | function respond(body: unknown) { | Call, signature or argument list | Uses respond in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | respond |
| 25 | const urls: string[] = []; | Assignment / declaration | Sets or initializes state with const urls: string[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | vi.stubGlobal("fetch", (url: string, init?: RequestInit) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 27 | urls.push(`${init?.method ?? "GET"} ${url}`); | Call, signature or argument list | Uses urls.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | urls.push |
| 28 | return Promise.resolve(new Response(JSON.stringify(body), { status: 200, headers: { "Content-Type": "application/json" } })); | Control transfer | Executes return Promise.resolve(new Response(JSON.stringify(body), { status: 200, headers: { "Content-Type": "application/json" } })); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | return urls; | Control transfer | Executes return urls; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | describe("replay playback", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 34 | beforeEach(() =&gt; useReplayStore.setState({ sessions: null, selectedId: null, timeline: idleTimeline(), state: null, stateError: null })); | Call, signature or argument list | Uses beforeEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | beforeEach |
| 35 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | it("selecting a valid session loads its state at 0; an invalid one is an error and loads nothing", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 38 | const urls = respond(stateMid); | Assignment / declaration | Sets or initializes state with const urls = respond(stateMid);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | selectSession(booster, () =&gt; 0); | Call, signature or argument list | Uses selectSession in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | selectSession |
| 40 | await vi.waitFor(() =&gt; expect(useReplayStore.getState().state).not.toBeNull()); | Call, signature or argument list | Uses vi.waitFor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.waitFor |
| 41 | expect(urls).toEqual([`GET /api/replay/sessions/booster_t2-telemetry/state?offset_ns=0`]); | Assignment / declaration | Sets or initializes state with expect(urls).toEqual([`GET /api/replay/sessions/booster_t2-telemetry/state?offset_ns=0`]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | selectSession(malformed, () =&gt; 0); | Call, signature or argument list | Uses selectSession in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | selectSession |
| 43 | expect(useReplayStore.getState()).toMatchObject({ state: null, timeline: { status: "ERROR" } }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 44 | expect(urls).toHaveLength(1); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 45 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | it("only GETs replay routes: no command, teleop or live route is ever called", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 48 | const urls = respond(stateMid); | Assignment / declaration | Sets or initializes state with const urls = respond(stateMid);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | selectSession(booster, () =&gt; 0); | Call, signature or argument list | Uses selectSession in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | selectSession |
| 50 | replayControls.play(0); | Call, signature or argument list | Uses replayControls.play in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | replayControls.play |
| 51 | replayControls.tick(() =&gt; 400); | Call, signature or argument list | Uses replayControls.tick in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | replayControls.tick |
| 52 | replayControls.seek(200_000_000, () =&gt; 500); | Call, signature or argument list | Uses replayControls.seek in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | replayControls.seek |
| 53 | replayControls.rate(4, 600); | Call, signature or argument list | Uses replayControls.rate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | replayControls.rate |
| 54 | replayControls.pause(700); | Call, signature or argument list | Uses replayControls.pause in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | replayControls.pause |
| 55 | replayControls.stop(() =&gt; 800); | Call, signature or argument list | Uses replayControls.stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | replayControls.stop |
| 56 | await vi.waitFor(() =&gt; expect(urls.length).toBeGreaterThanOrEqual(4)); | Call, signature or argument list | Uses vi.waitFor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.waitFor |
| 57 | expect(urls.every((u) =&gt; u.startsWith("GET /api/replay/"))).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 58 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | it("a late state reply after a seek or another selection is dropped (no state from another position)", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 61 | let release!: (r: Response) =&gt; void; | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 62 | vi.stubGlobal("fetch", () =&gt; new Promise&lt;Response&gt;((r) =&gt; (release = r))); | Assignment / declaration | Sets or initializes state with vi.stubGlobal("fetch", () =&gt; new Promise&lt;Response&gt;((r) =&gt; (release = r)));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | useReplayStore.setState({ selectedId: booster.session_id, timeline: idleTimeline(booster.duration_ns!) }); | Call, signature or argument list | Uses useReplayStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useReplayStore.setState |
| 64 | const first = loadState(booster.session_id, 900_000_000, () =&gt; 0); // an older position | Assignment / declaration | Sets or initializes state with const first = loadState(booster.session_id, 900_000_000, () =&gt; 0); // an older position. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | const later = { ...(stateMid as ReplayState), offset_ns: 100 }; | Assignment / declaration | Sets or initializes state with const later = { ...(stateMid as ReplayState), offset_ns: 100 };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | vi.stubGlobal("fetch", () =&gt; Promise.resolve(new Response(JSON.stringify(later), { status: 200, headers: { "Content-Type": "application/json" } }))); | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 67 | await loadState(booster.session_id, 100, () =&gt; 0); // the current seek | Call, signature or argument list | Uses loadState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadState |
| 68 | release(new Response(JSON.stringify({ ...(stateMid as ReplayState), offset_ns: 900_000_000 }), { status: 200, headers: { "Content-Type": "application/json" } })); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 69 | await first; | Statement / continuation | Contributes await first; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | expect(useReplayStore.getState().state?.offset_ns).toBe(100); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 71 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | it("replay never writes live stores and a robot switch does not change the replay", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 74 | respond(stateMid); | Call, signature or argument list | Uses respond in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | respond |
| 75 | useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready" }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 76 | const telemetry = useTelemetryStore.getState().snapshot; | Assignment / declaration | Sets or initializes state with const telemetry = useTelemetryStore.getState().snapshot;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | const sensors = useSensorStore.getState().snapshot; | Assignment / declaration | Sets or initializes state with const sensors = useSensorStore.getState().snapshot;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | selectSession(booster, () =&gt; 0); | Call, signature or argument list | Uses selectSession in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | selectSession |
| 79 | await vi.waitFor(() =&gt; expect(useReplayStore.getState().state).not.toBeNull()); | Call, signature or argument list | Uses vi.waitFor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.waitFor |
| 80 | useRobotStore.setState({ active: { ...ROBOTS[1]!, integration_state: "available", selectable: true } }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 81 | expect(useReplayStore.getState()).toMatchObject({ selectedId: "booster_t2-telemetry", state: { robot_id: "booster_t2", source: "REPLAY" } }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 82 | expect(useTelemetryStore.getState().snapshot).toBe(telemetry); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 83 | expect(useSensorStore.getState().snapshot).toBe(sensors); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 84 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4b67bfa182217c"></a>

#### 10.586 Booster_T2/dashboard/frontend/src/services/replayPlayer.ts

- Package and format — · typescript · browser / Node.js build. 75 lines.
- Role replayPlayer — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Replay playback actions (Stage 29), free of React so they are testable with a
    3   * fake clock. They read recorded data only: there is no command client here.
    4   * A state reply for a session or position that is no longer current is dropped,
    5   * so seeking never shows state from a later (or earlier) position.
    6   */
    7  import { api, ApiError } from "@/services/apiClient";
    8  import { useReplayStore } from "@/stores/replayStore";
    9  import type { ReplaySessionInfo } from "@/types/replay";
   10  import { fail, idleTimeline, pause, play, seek, setRate, settle, stop, tick, type Rate, type Timeline } from "@/utils/replayTimeline";
   11  
   12  const message = (err: unknown) => (err instanceof ApiError ? err.message : "Replay read failed");
   13  let token = 0;
   14  
   15  export async function loadSessions(): Promise<void> {
   16    try {
   17      useReplayStore.setState({ sessions: await api.replay.sessions(), sessionsError: null });
   18    } catch (err) {
   19      useReplayStore.setState({ sessionsError: message(err) });
   20    }
   21  }
   22  
   23  /** Load the replay-visible state at `offsetNs`; replies for an older request are dropped. */
   24  export async function loadState(sessionId: string, offsetNs: number, now: () => number): Promise<void> {
   25    const mine = ++token;
   26    try {
   27      const state = await api.replay.state(sessionId, offsetNs);
   28      const s = useReplayStore.getState();
   29      if (mine !== token || s.selectedId !== sessionId || state.session_id !== sessionId) return;
   30      useReplayStore.setState({ state, stateError: null, timeline: settle(s.timeline, now()) });
   31    } catch (err) {
   32      if (mine === token) useReplayStore.setState({ stateError: message(err) });
   33    }
   34  }
   35  
   36  export function selectSession(session: ReplaySessionInfo | null, now: () => number): void {
   37    token++;
   38    if (!session) {
   39      useReplayStore.setState({ selectedId: null, timeline: idleTimeline(), state: null, stateError: null });
   40      return;
   41    }
   42    const base = idleTimeline(session.duration_ns ?? 0);
   43    if (session.status !== "valid") {
   44      useReplayStore.setState({ selectedId: session.session_id, state: null, stateError: null, timeline: fail(base, `Session is ${session.status}`) });
   45      return;
   46    }
   47    useReplayStore.setState({ selectedId: session.session_id, state: null, stateError: null, timeline: base });
   48    void loadState(session.session_id, 0, now);
   49  }
   50  
   51  /** Change only the timeline. */
   52  const update = (fn: (s: { timeline: Timeline }) => { timeline: Timeline }) => useReplayStore.setState((s) => fn(s));
   53  
   54  export const replayControls = {
   55    play: (now: number) => update((s) => ({ timeline: play(s.timeline, now) })),
   56    pause: (now: number) => update((s) => ({ timeline: pause(s.timeline, now) })),
   57    stop: (now: () => number) => {
   58      update((s) => ({ timeline: stop(s.timeline) }));
   59      const id = useReplayStore.getState().selectedId;
   60      if (id) void loadState(id, 0, now);
   61    },
   62    rate: (rate: Rate, now: number) => update((s) => ({ timeline: setRate(s.timeline, rate, now) })),
   63    seek: (positionNs: number, now: () => number) => {
   64      update((s) => ({ timeline: seek(s.timeline, positionNs) }));
   65      const { selectedId, timeline } = useReplayStore.getState();
   66      if (selectedId) void loadState(selectedId, timeline.positionNs, now);
   67    },
   68    /** One playback step: advance the position and read the state there. */
   69    tick: (now: () => number) => {
   70      const before = useReplayStore.getState().timeline;
   71      update((s) => ({ timeline: tick(s.timeline, now()) }));
   72      const { selectedId, timeline } = useReplayStore.getState();
   73      if (selectedId && timeline.positionNs !== before.positionNs) void loadState(selectedId, timeline.positionNs, now);
   74    },
   75  };
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Replay playback actions (Stage 29), free of React so they are testable with a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * fake clock. They read recorded data only: there is no command client here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * A state reply for a session or position that is no longer current is dropped, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * so seeking never shows state from a later (or earlier) position. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import { api, ApiError } from "@/services/apiClient"; | Statement / continuation | Contributes import { api, ApiError } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { useReplayStore } from "@/stores/replayStore"; | Statement / continuation | Contributes import { useReplayStore } from "@/stores/replayStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { ReplaySessionInfo } from "@/types/replay"; | Statement / continuation | Contributes import type { ReplaySessionInfo } from "@/types/replay"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { fail, idleTimeline, pause, play, seek, setRate, settle, stop, tick, type Rate, type Timeline } from "@/utils/replayTimeline"; | Statement / continuation | Contributes import { fail, idleTimeline, pause, play, seek, setRate, settle, stop, tick, type Rate, type Timeline } from "@/utils/replayTimeline"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | const message = (err: unknown) =&gt; (err instanceof ApiError ? err.message : "Replay read failed"); | Assignment / declaration | Sets or initializes state with const message = (err: unknown) =&gt; (err instanceof ApiError ? err.message : "Replay read failed");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | let token = 0; | Assignment / declaration | Sets or initializes state with let token = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | export async function loadSessions(): Promise&lt;void&gt; { | Call, signature or argument list | Uses loadSessions in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadSessions |
| 16 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | useReplayStore.setState({ sessions: await api.replay.sessions(), sessionsError: null }); | Call, signature or argument list | Uses useReplayStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useReplayStore.setState |
| 18 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 19 | useReplayStore.setState({ sessionsError: message(err) }); | Call, signature or argument list | Uses useReplayStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useReplayStore.setState |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | /** Load the replay-visible state at `offsetNs`; replies for an older request are dropped. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | export async function loadState(sessionId: string, offsetNs: number, now: () =&gt; number): Promise&lt;void&gt; { | Call, signature or argument list | Uses loadState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadState |
| 25 | const mine = ++token; | Assignment / declaration | Sets or initializes state with const mine = ++token;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | const state = await api.replay.state(sessionId, offsetNs); | Assignment / declaration | Sets or initializes state with const state = await api.replay.state(sessionId, offsetNs);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | const s = useReplayStore.getState(); | Assignment / declaration | Sets or initializes state with const s = useReplayStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | if (mine !== token \|\| s.selectedId !== sessionId \|\| state.session_id !== sessionId) return; | Branch, loop or handler | Controls the following block with if (mine !== token \|\| s.selectedId !== sessionId \|\| state.session_id !== sessionId) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | useReplayStore.setState({ state, stateError: null, timeline: settle(s.timeline, now()) }); | Call, signature or argument list | Uses useReplayStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useReplayStore.setState |
| 31 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 32 | if (mine === token) useReplayStore.setState({ stateError: message(err) }); | Branch, loop or handler | Controls the following block with if (mine === token) useReplayStore.setState({ stateError: message(err) });. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | export function selectSession(session: ReplaySessionInfo \| null, now: () =&gt; number): void { | Type, namespace or function declaration | Introduces export function selectSession(session: ReplaySessionInfo \| null, now: () =&gt; number): void {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 37 | token++; | Statement / continuation | Contributes token++; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | if (!session) { | Branch, loop or handler | Controls the following block with if (!session) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | useReplayStore.setState({ selectedId: null, timeline: idleTimeline(), state: null, stateError: null }); | Call, signature or argument list | Uses useReplayStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useReplayStore.setState |
| 40 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | const base = idleTimeline(session.duration_ns ?? 0); | Assignment / declaration | Sets or initializes state with const base = idleTimeline(session.duration_ns ?? 0);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | if (session.status !== "valid") { | Branch, loop or handler | Controls the following block with if (session.status !== "valid") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | useReplayStore.setState({ selectedId: session.session_id, state: null, stateError: null, timeline: fail(base, `Session is ${session.status}`) }); | Call, signature or argument list | Uses useReplayStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useReplayStore.setState |
| 45 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | useReplayStore.setState({ selectedId: session.session_id, state: null, stateError: null, timeline: base }); | Call, signature or argument list | Uses useReplayStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useReplayStore.setState |
| 48 | void loadState(session.session_id, 0, now); | Call, signature or argument list | Uses loadState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadState |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | /** Change only the timeline. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | const update = (fn: (s: { timeline: Timeline }) =&gt; { timeline: Timeline }) =&gt; useReplayStore.setState((s) =&gt; fn(s)); | Assignment / declaration | Sets or initializes state with const update = (fn: (s: { timeline: Timeline }) =&gt; { timeline: Timeline }) =&gt; useReplayStore.setState((s) =&gt; fn(s));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | export const replayControls = { | Assignment / declaration | Sets or initializes state with export const replayControls = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | play: (now: number) =&gt; update((s) =&gt; ({ timeline: play(s.timeline, now) })), | Call, signature or argument list | Uses play: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | play: |
| 56 | pause: (now: number) =&gt; update((s) =&gt; ({ timeline: pause(s.timeline, now) })), | Call, signature or argument list | Uses pause: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | pause: |
| 57 | stop: (now: () =&gt; number) =&gt; { | Call, signature or argument list | Uses stop: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop: |
| 58 | update((s) =&gt; ({ timeline: stop(s.timeline) })); | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 59 | const id = useReplayStore.getState().selectedId; | Assignment / declaration | Sets or initializes state with const id = useReplayStore.getState().selectedId;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | if (id) void loadState(id, 0, now); | Branch, loop or handler | Controls the following block with if (id) void loadState(id, 0, now);. | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | rate: (rate: Rate, now: number) =&gt; update((s) =&gt; ({ timeline: setRate(s.timeline, rate, now) })), | Call, signature or argument list | Uses rate: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rate: |
| 63 | seek: (positionNs: number, now: () =&gt; number) =&gt; { | Call, signature or argument list | Uses seek: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | seek: |
| 64 | update((s) =&gt; ({ timeline: seek(s.timeline, positionNs) })); | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 65 | const { selectedId, timeline } = useReplayStore.getState(); | Assignment / declaration | Sets or initializes state with const { selectedId, timeline } = useReplayStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | if (selectedId) void loadState(selectedId, timeline.positionNs, now); | Branch, loop or handler | Controls the following block with if (selectedId) void loadState(selectedId, timeline.positionNs, now);. | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | /** One playback step: advance the position and read the state there. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | tick: (now: () =&gt; number) =&gt; { | Call, signature or argument list | Uses tick: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tick: |
| 70 | const before = useReplayStore.getState().timeline; | Assignment / declaration | Sets or initializes state with const before = useReplayStore.getState().timeline;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | update((s) =&gt; ({ timeline: tick(s.timeline, now()) })); | Call, signature or argument list | Uses update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | update |
| 72 | const { selectedId, timeline } = useReplayStore.getState(); | Assignment / declaration | Sets or initializes state with const { selectedId, timeline } = useReplayStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | if (selectedId && timeline.positionNs !== before.positionNs) void loadState(selectedId, timeline.positionNs, now); | Branch, loop or handler | Controls the following block with if (selectedId && timeline.positionNs !== before.positionNs) void loadState(selectedId, timeline.positionNs, now);. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e038cb17e2a6a7"></a>

#### 10.587 Booster_T2/dashboard/frontend/src/services/robotManipulation.test.ts

- Package and format — · typescript · browser / Node.js build. 69 lines.
- Role robotManipulation.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 27: manipulation requests are bound to one explicitly named robot,
    3   * one catalog action id and an explicit mode. A late result for a robot that
    4   * is no longer shown is dropped and a result naming another robot is refused.
    5   */
    6  import { afterEach, describe, expect, it, vi } from "vitest";
    7  import simulate from "@/test/fixtures/manipulation_interface_simulate.json";
    8  import type { ManipulationSnapshot } from "@/types/manipulation";
    9  import type { MotionRequestRecord } from "@/types/motions";
   10  import { api, manipulationUrls, type ManipulationClient } from "./apiClient";
   11  import { sendManipulation, type ManipulationResultView } from "./robotManipulation";
   12  
   13  const record = (simulate as ManipulationSnapshot).last_request!;
   14  
   15  function view() {
   16    const calls = { result: [] as MotionRequestRecord[], error: [] as (string | null)[], pending: [] as (string | null)[] };
   17    const v: ManipulationResultView = { result: (r) => calls.result.push(r), error: (e) => calls.error.push(e), pending: (p) => calls.pending.push(p) };
   18    return { v, calls };
   19  }
   20  
   21  const client = (r: MotionRequestRecord | Promise<MotionRequestRecord>): ManipulationClient => ({
   22    robotId: "booster_t2",
   23    state: () => Promise.reject(new Error("unused")),
   24    request: () => Promise.resolve(r),
   25  });
   26  
   27  describe("manipulation requests", () => {
   28    afterEach(() => vi.unstubAllGlobals());
   29  
   30    it("shows the result of the robot it was sent to", async () => {
   31      const { v, calls } = view();
   32      await sendManipulation({ client: client(record), isCurrent: () => true }, v, "hand_open_left", "simulate");
   33      expect(calls.result).toEqual([record]);
   34      expect(calls.pending).toEqual(["hand_open_left", null]);
   35    });
   36  
   37    it("drops a late result after a robot switch (stale result ignored)", async () => {
   38      const { v, calls } = view();
   39      let current = true;
   40      let release!: (r: MotionRequestRecord) => void;
   41      const pending = sendManipulation({ client: client(new Promise((r) => (release = r))), isCurrent: () => current }, v, "hand_open_left", "dry_run");
   42      current = false; // the operator switched robots
   43      release(record);
   44      await pending;
   45      expect(calls.result).toEqual([]);
   46      expect(calls.error).toEqual([]);
   47    });
   48  
   49    it("refuses a result that names another robot (a request stays bound to its robot)", async () => {
   50      const { v, calls } = view();
   51      await sendManipulation({ client: client({ ...record, robot_id: "unitree_r1" }), isCurrent: () => true }, v, "hand_open_left", "dry_run");
   52      expect(calls.result).toEqual([]);
   53      expect(calls.error[0]).toContain("unitree_r1 received for booster_t2");
   54    });
   55  
   56    it("goes to the robot-scoped manipulation route with an explicit action and mode, and refuses `active`", async () => {
   57      const sent: { url: string; body: unknown }[] = [];
   58      vi.stubGlobal("fetch", (url: string, init: RequestInit) => {
   59        sent.push({ url, body: JSON.parse(String(init.body)) });
   60        return Promise.resolve(new Response(JSON.stringify(record), { status: 200, headers: { "Content-Type": "application/json" } }));
   61      });
   62      await api.manipulation("booster_t2").request("hand_grasp_left", "dry_run", 0.4, "web-1");
   63      await expect(api.manipulation("active" as never).request("hand_open_left", "dry_run")).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" });
   64      expect(sent).toEqual([
   65        { url: manipulationUrls.request("booster_t2"), body: { action_id: "hand_grasp_left", mode: "dry_run", closure: 0.4, request_id: "web-1" } },
   66      ]);
   67      expect(JSON.stringify(sent)).not.toMatch(/joint|motor|lowcmd|pose/i);
   68    });
   69  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 27: manipulation requests are bound to one explicitly named robot, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * one catalog action id and an explicit mode. A late result for a robot that | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * is no longer shown is dropped and a result naming another robot is refused. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { afterEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import simulate from "@/test/fixtures/manipulation_interface_simulate.json"; | Statement / continuation | Contributes import simulate from "@/test/fixtures/manipulation_interface_simulate.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { ManipulationSnapshot } from "@/types/manipulation"; | Statement / continuation | Contributes import type { ManipulationSnapshot } from "@/types/manipulation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { MotionRequestRecord } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionRequestRecord } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { api, manipulationUrls, type ManipulationClient } from "./apiClient"; | Statement / continuation | Contributes import { api, manipulationUrls, type ManipulationClient } from "./apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import { sendManipulation, type ManipulationResultView } from "./robotManipulation"; | Statement / continuation | Contributes import { sendManipulation, type ManipulationResultView } from "./robotManipulation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const record = (simulate as ManipulationSnapshot).last_request!; | Assignment / declaration | Sets or initializes state with const record = (simulate as ManipulationSnapshot).last_request!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | function view() { | Call, signature or argument list | Uses view in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view |
| 16 | const calls = { result: [] as MotionRequestRecord[], error: [] as (string \| null)[], pending: [] as (string \| null)[] }; | Assignment / declaration | Sets or initializes state with const calls = { result: [] as MotionRequestRecord[], error: [] as (string \| null)[], pending: [] as (string \| null)[] };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | const v: ManipulationResultView = { result: (r) =&gt; calls.result.push(r), error: (e) =&gt; calls.error.push(e), pending: (p) =&gt; calls.pending.push(p) }; | Assignment / declaration | Sets or initializes state with const v: ManipulationResultView = { result: (r) =&gt; calls.result.push(r), error: (e) =&gt; calls.error.push(e), pending: (p) =&gt; calls.pending.push(p…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | return { v, calls }; | Control transfer | Executes return { v, calls }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const client = (r: MotionRequestRecord \| Promise&lt;MotionRequestRecord&gt;): ManipulationClient =&gt; ({ | Assignment / declaration | Sets or initializes state with const client = (r: MotionRequestRecord \| Promise&lt;MotionRequestRecord&gt;): ManipulationClient =&gt; ({. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | robotId: "booster_t2", | Statement / continuation | Contributes robotId: "booster_t2", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | state: () =&gt; Promise.reject(new Error("unused")), | Call, signature or argument list | Uses state: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state: |
| 24 | request: () =&gt; Promise.resolve(r), | Call, signature or argument list | Uses request: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | request: |
| 25 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | describe("manipulation requests", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 28 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | it("shows the result of the robot it was sent to", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 31 | const { v, calls } = view(); | Assignment / declaration | Sets or initializes state with const { v, calls } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | await sendManipulation({ client: client(record), isCurrent: () =&gt; true }, v, "hand_open_left", "simulate"); | Call, signature or argument list | Uses sendManipulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sendManipulation |
| 33 | expect(calls.result).toEqual([record]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 34 | expect(calls.pending).toEqual(["hand_open_left", null]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 35 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | it("drops a late result after a robot switch (stale result ignored)", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 38 | const { v, calls } = view(); | Assignment / declaration | Sets or initializes state with const { v, calls } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | let current = true; | Assignment / declaration | Sets or initializes state with let current = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | let release!: (r: MotionRequestRecord) =&gt; void; | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 41 | const pending = sendManipulation({ client: client(new Promise((r) =&gt; (release = r))), isCurrent: () =&gt; current }, v, "hand_open_left", "dry_run"); | Assignment / declaration | Sets or initializes state with const pending = sendManipulation({ client: client(new Promise((r) =&gt; (release = r))), isCurrent: () =&gt; current }, v, "hand_open_left", "dry_run"…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | current = false; // the operator switched robots | Assignment / declaration | Sets or initializes state with current = false; // the operator switched robots. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | release(record); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 44 | await pending; | Statement / continuation | Contributes await pending; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | expect(calls.result).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 46 | expect(calls.error).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 47 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | it("refuses a result that names another robot (a request stays bound to its robot)", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 50 | const { v, calls } = view(); | Assignment / declaration | Sets or initializes state with const { v, calls } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | await sendManipulation({ client: client({ ...record, robot_id: "unitree_r1" }), isCurrent: () =&gt; true }, v, "hand_open_left", "dry_run"); | Call, signature or argument list | Uses sendManipulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sendManipulation |
| 52 | expect(calls.result).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 53 | expect(calls.error[0]).toContain("unitree_r1 received for booster_t2"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 54 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | it("goes to the robot-scoped manipulation route with an explicit action and mode, and refuses `active`", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 57 | const sent: { url: string; body: unknown }[] = []; | Assignment / declaration | Sets or initializes state with const sent: { url: string; body: unknown }[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | vi.stubGlobal("fetch", (url: string, init: RequestInit) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 59 | sent.push({ url, body: JSON.parse(String(init.body)) }); | Call, signature or argument list | Uses sent.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sent.push |
| 60 | return Promise.resolve(new Response(JSON.stringify(record), { status: 200, headers: { "Content-Type": "application/json" } })); | Control transfer | Executes return Promise.resolve(new Response(JSON.stringify(record), { status: 200, headers: { "Content-Type": "application/json" } })); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | await api.manipulation("booster_t2").request("hand_grasp_left", "dry_run", 0.4, "web-1"); | Call, signature or argument list | Uses api.manipulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.manipulation |
| 63 | await expect(api.manipulation("active" as never).request("hand_open_left", "dry_run")).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 64 | expect(sent).toEqual([ | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 65 | { url: manipulationUrls.request("booster_t2"), body: { action_id: "hand_grasp_left", mode: "dry_run", closure: 0.4, request_id: "web-1" } }, | Call, signature or argument list | Uses manipulationUrls.request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | manipulationUrls.request |
| 66 | ]); | Statement / continuation | Contributes ]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | expect(JSON.stringify(sent)).not.toMatch(/joint\|motor\|lowcmd\|pose/i); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 68 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6fc68c2089568f"></a>

#### 10.588 Booster_T2/dashboard/frontend/src/services/robotManipulation.ts

- Package and format — · typescript · browser / Node.js build. 52 lines.
- Role robotManipulation — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Manipulation requests for one robot (Stage 27), free of React so the
    3   * robot-switch rules are testable.
    4   *
    5   * A request is built for one explicitly named robot, one action id of that
    6   * robot's manipulation catalog and an explicit mode; it is never retargeted.
    7   * Its result is dropped when that robot is no longer the one the page shows
    8   * (a late reply never updates the newly selected robot), and refused when it
    9   * names another robot. A robot switch sends nothing.
   10   */
   11  import { ApiError, type ManipulationClient } from "@/services/apiClient";
   12  import type { MotionMode, MotionRequestRecord } from "@/types/motions";
   13  
   14  /** The modes this page may request: software only. Physical stays with the backend's Stage 22 policy. */
   15  export type ManipulationMode = "dry_run" | "simulate";
   16  export const isManipulationMode = (m: MotionMode): m is ManipulationMode => m === "dry_run" || m === "simulate";
   17  
   18  export interface ManipulationTarget {
   19    client: ManipulationClient;
   20    isCurrent: () => boolean;
   21  }
   22  
   23  export interface ManipulationResultView {
   24    result: (record: MotionRequestRecord) => void;
   25    error: (message: string | null) => void;
   26    pending: (actionId: string | null) => void;
   27  }
   28  
   29  export async function sendManipulation(
   30    target: ManipulationTarget,
   31    view: ManipulationResultView,
   32    actionId: string,
   33    mode: ManipulationMode,
   34    closure?: number,
   35    requestId?: string,
   36  ): Promise<void> {
   37    view.pending(actionId);
   38    try {
   39      const record = await target.client.request(actionId, mode, closure, requestId);
   40      if (!target.isCurrent()) return;
   41      if (record.robot_id !== target.client.robotId) {
   42        view.error(`Manipulation result of ${record.robot_id} received for ${target.client.robotId}: not shown`);
   43        return;
   44      }
   45      view.result(record);
   46      view.error(null);
   47    } catch (err) {
   48      if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "Manipulation request failed");
   49    } finally {
   50      if (target.isCurrent()) view.pending(null);
   51    }
   52  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Manipulation requests for one robot (Stage 27), free of React so the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * robot-switch rules are testable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | * A request is built for one explicitly named robot, one action id of that | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * robot's manipulation catalog and an explicit mode; it is never retargeted. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * Its result is dropped when that robot is no longer the one the page shows | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * (a late reply never updates the newly selected robot), and refused when it | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | * names another robot. A robot switch sends nothing. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | import { ApiError, type ManipulationClient } from "@/services/apiClient"; | Statement / continuation | Contributes import { ApiError, type ManipulationClient } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import type { MotionMode, MotionRequestRecord } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionMode, MotionRequestRecord } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | /** The modes this page may request: software only. Physical stays with the backend's Stage 22 policy. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | export type ManipulationMode = "dry_run" \| "simulate"; | Assignment / declaration | Sets or initializes state with export type ManipulationMode = "dry_run" \| "simulate";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | export const isManipulationMode = (m: MotionMode): m is ManipulationMode =&gt; m === "dry_run" \|\| m === "simulate"; | Assignment / declaration | Sets or initializes state with export const isManipulationMode = (m: MotionMode): m is ManipulationMode =&gt; m === "dry_run" \|\| m === "simulate";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | export interface ManipulationTarget { | Statement / continuation | Contributes export interface ManipulationTarget { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | client: ManipulationClient; | Statement / continuation | Contributes client: ManipulationClient; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | isCurrent: () =&gt; boolean; | Call, signature or argument list | Uses isCurrent: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isCurrent: |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | export interface ManipulationResultView { | Statement / continuation | Contributes export interface ManipulationResultView { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | result: (record: MotionRequestRecord) =&gt; void; | Call, signature or argument list | Uses result: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result: |
| 25 | error: (message: string \| null) =&gt; void; | Call, signature or argument list | Uses error: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | error: |
| 26 | pending: (actionId: string \| null) =&gt; void; | Call, signature or argument list | Uses pending: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | pending: |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | export async function sendManipulation( | Call, signature or argument list | Uses sendManipulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sendManipulation |
| 30 | target: ManipulationTarget, | Statement / continuation | Contributes target: ManipulationTarget, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | view: ManipulationResultView, | Statement / continuation | Contributes view: ManipulationResultView, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | actionId: string, | Statement / continuation | Contributes actionId: string, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | mode: ManipulationMode, | Statement / continuation | Contributes mode: ManipulationMode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | closure?: number, | Statement / continuation | Contributes closure?: number, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | requestId?: string, | Statement / continuation | Contributes requestId?: string, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ): Promise&lt;void&gt; { | Statement / continuation | Contributes ): Promise&lt;void&gt; { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | view.pending(actionId); | Call, signature or argument list | Uses view.pending in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.pending |
| 38 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | const record = await target.client.request(actionId, mode, closure, requestId); | Assignment / declaration | Sets or initializes state with const record = await target.client.request(actionId, mode, closure, requestId);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | if (!target.isCurrent()) return; | Branch, loop or handler | Controls the following block with if (!target.isCurrent()) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | if (record.robot_id !== target.client.robotId) { | Branch, loop or handler | Controls the following block with if (record.robot_id !== target.client.robotId) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | view.error(`Manipulation result of ${record.robot_id} received for ${target.client.robotId}: not shown`); | Call, signature or argument list | Uses view.error in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.error |
| 43 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | view.result(record); | Call, signature or argument list | Uses view.result in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.result |
| 46 | view.error(null); | Call, signature or argument list | Uses view.error in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.error |
| 47 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 48 | if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "Manipulation request failed"); | Branch, loop or handler | Controls the following block with if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "Manipulation request failed");. | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | if (target.isCurrent()) view.pending(null); | Branch, loop or handler | Controls the following block with if (target.isCurrent()) view.pending(null);. | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-5d00890b67d174"></a>

#### 10.589 Booster_T2/dashboard/frontend/src/services/robotMotions.ts

- Package and format — · typescript · browser / Node.js build. 143 lines.
- Role robotMotions — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Motion reads and dry-run requests for one robot (Stage 15), free of React
    3   * so the robot-switch rules are testable. `useMotions` supplies the view
    4   * (its state setters) and the target.
    5   *
    6   * A target is a client bound to one robot plus `isCurrent()`: whether that
    7   * robot is still the one the page shows. A response for a robot that is no
    8   * longer current is dropped: it never updates the newly selected robot's
    9   * catalog, log, last result, error or pending state.
   10   */
   11  import { ApiError, type MotionsClient } from "@/services/apiClient";
   12  import type { MotionCatalog, MotionRequestRecord, MotionStatus } from "@/types/motions";
   13  
   14  /**
   15   * The robot whose motions the page reads and requests: the active robot,
   16   * only while it has a motions path (`enabled`). Null = no request at all
   17   * (no active robot, or e.g. Unitree R1 while its motions are integration pending).
   18   */
   19  export function motionsRobot<Id extends string>(activeId: Id | null, enabled: boolean): Id | null {
   20    return enabled ? activeId : null;
   21  }
   22  
   23  export interface MotionsTarget {
   24    client: MotionsClient;
   25    isCurrent: () => boolean;
   26  }
   27  
   28  export interface MotionsView {
   29    catalog: (catalog: MotionCatalog) => void;
   30    catalogError: (message: string | null) => void;
   31    loading: (loading: boolean) => void;
   32    log: (log: MotionRequestRecord[]) => void;
   33    last: (record: MotionRequestRecord) => void;
   34    pending: (actionId: string | null) => void;
   35    requestError: (message: string | null) => void;
   36    status: (status: MotionStatus) => void;
   37    /** Why the last status read failed (the last known status stays, marked not current), null when current. */
   38    statusError: (message: string | null) => void;
   39  }
   40  
   41  /** A request id per operator action (Stage 20): a retry of the same action reuses it. */
   42  export function newRequestId(): string {
   43    const random = globalThis.crypto?.randomUUID?.() ?? `${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 12)}`;
   44    return `web-${random}`;
   45  }
   46  
   47  /** No HTTP response at all (network failure or client timeout): the outcome is unknown. */
   48  const noResponse = (err: unknown) => err instanceof ApiError && err.status === null;
   49  
   50  const describe = (err: unknown) => (err instanceof ApiError ? err.message : "Request failed");
   51  
   52  export async function loadCatalog({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise<void> {
   53    view.loading(true);
   54    try {
   55      const catalog = await client.catalog();
   56      if (!isCurrent()) return;
   57      view.catalog(catalog);
   58      view.catalogError(null);
   59    } catch (err) {
   60      if (isCurrent()) view.catalogError(describe(err));
   61    } finally {
   62      if (isCurrent()) view.loading(false);
   63    }
   64  }
   65  
   66  export async function loadLog({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise<void> {
   67    try {
   68      const log = await client.log();
   69      if (isCurrent()) view.log(log);
   70    } catch {
   71      /* the log is secondary; catalog and request errors are surfaced */
   72    }
   73  }
   74  
   75  /** The robot's motion lifecycle status (Stage 16); secondary like the log. */
   76  export async function loadStatus({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise<void> {
   77    try {
   78      const status = await client.status();
   79      if (!isCurrent()) return;
   80      view.status(status);
   81      view.statusError(null);
   82    } catch (err) {
   83      // The last known status stays visible, marked as not current; never presented as live.
   84      if (isCurrent()) view.statusError(describe(err));
   85    }
   86  }
   87  
   88  /**
   89   * The modes the page requests (Stage 18; physical since 2026-10-07). A
   90   * physical request is only ever a request: the backend's physical execution
   91   * policy decides, and refuses it while physical execution is disabled.
   92   */
   93  export type PageMotionMode = "dry_run" | "simulate" | "physical";
   94  
   95  /** A dry run: validate only, nothing dispatched. */
   96  export function requestDryRun(target: MotionsTarget, view: MotionsView, actionId: string, closure?: number): Promise<void> {
   97    return requestMotion(target, view, actionId, "dry_run", closure);
   98  }
   99  
  100  /** A simulation through the robot's action authority: nothing reaches the robot. */
  101  export function requestSimulation(target: MotionsTarget, view: MotionsView, actionId: string): Promise<void> {
  102    return requestMotion(target, view, actionId, "simulate");
  103  }
  104  
  105  /** Execute on the robot: a physical request the backend's policy accepts or refuses (with its reason). */
  106  export function requestExecution(target: MotionsTarget, view: MotionsView, actionId: string): Promise<void> {
  107    return requestMotion(target, view, actionId, "physical");
  108  }
  109  
  110  /**
  111   * One operator action = one request id. If no response arrives (network
  112   * failure, client timeout), the request may still have run: it is retried
  113   * once with the same id, which the backend answers with the original request
  114   * and never runs twice. A refusal (any HTTP answer) is not retried.
  115   */
  116  async function requestMotion(target: MotionsTarget, view: MotionsView, actionId: string, mode: PageMotionMode, closure?: number): Promise<void> {
  117    const { client, isCurrent } = target;
  118    const requestId = newRequestId();
  119    view.pending(actionId);
  120    view.requestError(null);
  121    try {
  122      let record: MotionRequestRecord;
  123      try {
  124        record = await client.request(actionId, mode, closure, requestId);
  125      } catch (err) {
  126        if (!noResponse(err)) throw err;
  127        record = await client.request(actionId, mode, closure, requestId);
  128      }
  129      if (!isCurrent()) return;
  130      view.last(record);
  131      await Promise.all([loadLog(target, view), loadStatus(target, view)]);
  132    } catch (err) {
  133      if (!isCurrent()) return;
  134      view.requestError(
  135        noResponse(err)
  136          ? `No response from the backend: request ${requestId} may have run; the motion status and log show its outcome`
  137          : describe(err),
  138      );
  139      if (noResponse(err)) await Promise.all([loadLog(target, view), loadStatus(target, view)]);
  140    } finally {
  141      if (isCurrent()) view.pending(null);
  142    }
  143  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Motion reads and dry-run requests for one robot (Stage 15), free of React | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * so the robot-switch rules are testable. `useMotions` supplies the view | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * (its state setters) and the target. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | * A target is a client bound to one robot plus `isCurrent()`: whether that | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * robot is still the one the page shows. A response for a robot that is no | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * longer current is dropped: it never updates the newly selected robot's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | * catalog, log, last result, error or pending state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | import { ApiError, type MotionsClient } from "@/services/apiClient"; | Statement / continuation | Contributes import { ApiError, type MotionsClient } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import type { MotionCatalog, MotionRequestRecord, MotionStatus } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionCatalog, MotionRequestRecord, MotionStatus } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | * The robot whose motions the page reads and requests: the active robot, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | * only while it has a motions path (`enabled`). Null = no request at all | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * (no active robot, or e.g. Unitree R1 while its motions are integration pending). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | export function motionsRobot&lt;Id extends string&gt;(activeId: Id \| null, enabled: boolean): Id \| null { | Type, namespace or function declaration | Introduces export function motionsRobot&lt;Id extends string&gt;(activeId: Id \| null, enabled: boolean): Id \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 | return enabled ? activeId : null; | Control transfer | Executes return enabled ? activeId : null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | export interface MotionsTarget { | Statement / continuation | Contributes export interface MotionsTarget { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | client: MotionsClient; | Statement / continuation | Contributes client: MotionsClient; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | isCurrent: () =&gt; boolean; | Call, signature or argument list | Uses isCurrent: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isCurrent: |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | export interface MotionsView { | Statement / continuation | Contributes export interface MotionsView { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | catalog: (catalog: MotionCatalog) =&gt; void; | Call, signature or argument list | Uses catalog: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catalog: |
| 30 | catalogError: (message: string \| null) =&gt; void; | Call, signature or argument list | Uses catalogError: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catalogError: |
| 31 | loading: (loading: boolean) =&gt; void; | Call, signature or argument list | Uses loading: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loading: |
| 32 | log: (log: MotionRequestRecord[]) =&gt; void; | Call, signature or argument list | Uses log: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | log: |
| 33 | last: (record: MotionRequestRecord) =&gt; void; | Call, signature or argument list | Uses last: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | last: |
| 34 | pending: (actionId: string \| null) =&gt; void; | Call, signature or argument list | Uses pending: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | pending: |
| 35 | requestError: (message: string \| null) =&gt; void; | Call, signature or argument list | Uses requestError: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestError: |
| 36 | status: (status: MotionStatus) =&gt; void; | Call, signature or argument list | Uses status: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status: |
| 37 | /** Why the last status read failed (the last known status stays, marked not current), null when current. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | statusError: (message: string \| null) =&gt; void; | Call, signature or argument list | Uses statusError: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | statusError: |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | /** A request id per operator action (Stage 20): a retry of the same action reuses it. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | export function newRequestId(): string { | Type, namespace or function declaration | Introduces export function newRequestId(): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 43 | const random = globalThis.crypto?.randomUUID?.() ?? `${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 12)}`; | Assignment / declaration | Sets or initializes state with const random = globalThis.crypto?.randomUUID?.() ?? `${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 12)}`;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | return `web-${random}`; | Control transfer | Executes return `web-${random}`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | /** No HTTP response at all (network failure or client timeout): the outcome is unknown. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | const noResponse = (err: unknown) =&gt; err instanceof ApiError && err.status === null; | Assignment / declaration | Sets or initializes state with const noResponse = (err: unknown) =&gt; err instanceof ApiError && err.status === null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | const describe = (err: unknown) =&gt; (err instanceof ApiError ? err.message : "Request failed"); | Assignment / declaration | Sets or initializes state with const describe = (err: unknown) =&gt; (err instanceof ApiError ? err.message : "Request failed");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | export async function loadCatalog({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise&lt;void&gt; { | Call, signature or argument list | Uses loadCatalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadCatalog |
| 53 | view.loading(true); | Call, signature or argument list | Uses view.loading in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.loading |
| 54 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | const catalog = await client.catalog(); | Assignment / declaration | Sets or initializes state with const catalog = await client.catalog();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | if (!isCurrent()) return; | Branch, loop or handler | Controls the following block with if (!isCurrent()) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | view.catalog(catalog); | Call, signature or argument list | Uses view.catalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.catalog |
| 58 | view.catalogError(null); | Call, signature or argument list | Uses view.catalogError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.catalogError |
| 59 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 60 | if (isCurrent()) view.catalogError(describe(err)); | Branch, loop or handler | Controls the following block with if (isCurrent()) view.catalogError(describe(err));. | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | if (isCurrent()) view.loading(false); | Branch, loop or handler | Controls the following block with if (isCurrent()) view.loading(false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | export async function loadLog({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise&lt;void&gt; { | Call, signature or argument list | Uses loadLog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadLog |
| 67 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | const log = await client.log(); | Assignment / declaration | Sets or initializes state with const log = await client.log();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | if (isCurrent()) view.log(log); | Branch, loop or handler | Controls the following block with if (isCurrent()) view.log(log);. | Can change which calls and state updates execute. | Enclosing implementation |
| 70 | } catch { | Statement / continuation | Contributes } catch { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | /* the log is secondary; catalog and request errors are surfaced */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | /** The robot's motion lifecycle status (Stage 16); secondary like the log. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | export async function loadStatus({ client, isCurrent }: MotionsTarget, view: MotionsView): Promise&lt;void&gt; { | Call, signature or argument list | Uses loadStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadStatus |
| 77 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 78 | const status = await client.status(); | Assignment / declaration | Sets or initializes state with const status = await client.status();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | if (!isCurrent()) return; | Branch, loop or handler | Controls the following block with if (!isCurrent()) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | view.status(status); | Call, signature or argument list | Uses view.status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.status |
| 81 | view.statusError(null); | Call, signature or argument list | Uses view.statusError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.statusError |
| 82 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 83 | // The last known status stays visible, marked as not current; never presented as live. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | if (isCurrent()) view.statusError(describe(err)); | Branch, loop or handler | Controls the following block with if (isCurrent()) view.statusError(describe(err));. | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | * The modes the page requests (Stage 18; physical since 2026-10-07). A | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | * physical request is only ever a request: the backend's physical execution | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | * policy decides, and refuses it while physical execution is disabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | export type PageMotionMode = "dry_run" \| "simulate" \| "physical"; | Assignment / declaration | Sets or initializes state with export type PageMotionMode = "dry_run" \| "simulate" \| "physical";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | /** A dry run: validate only, nothing dispatched. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | export function requestDryRun(target: MotionsTarget, view: MotionsView, actionId: string, closure?: number): Promise&lt;void&gt; { | Type, namespace or function declaration | Introduces export function requestDryRun(target: MotionsTarget, view: MotionsView, actionId: string, closure?: number): Promise&lt;void&gt; {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 97 | return requestMotion(target, view, actionId, "dry_run", closure); | Control transfer | Executes return requestMotion(target, view, actionId, "dry_run", closure); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | /** A simulation through the robot's action authority: nothing reaches the robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | export function requestSimulation(target: MotionsTarget, view: MotionsView, actionId: string): Promise&lt;void&gt; { | Type, namespace or function declaration | Introduces export function requestSimulation(target: MotionsTarget, view: MotionsView, actionId: string): Promise&lt;void&gt; {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 102 | return requestMotion(target, view, actionId, "simulate"); | Control transfer | Executes return requestMotion(target, view, actionId, "simulate"); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | /** Execute on the robot: a physical request the backend's policy accepts or refuses (with its reason). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | export function requestExecution(target: MotionsTarget, view: MotionsView, actionId: string): Promise&lt;void&gt; { | Type, namespace or function declaration | Introduces export function requestExecution(target: MotionsTarget, view: MotionsView, actionId: string): Promise&lt;void&gt; {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 107 | return requestMotion(target, view, actionId, "physical"); | Control transfer | Executes return requestMotion(target, view, actionId, "physical"); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | * One operator action = one request id. If no response arrives (network | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 | * failure, client timeout), the request may still have run: it is retried | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | * once with the same id, which the backend answers with the original request | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | * and never runs twice. A refusal (any HTTP answer) is not retried. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | async function requestMotion(target: MotionsTarget, view: MotionsView, actionId: string, mode: PageMotionMode, closure?: number): Promise&lt;void&gt; { | Call, signature or argument list | Uses requestMotion in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | requestMotion |
| 117 | const { client, isCurrent } = target; | Assignment / declaration | Sets or initializes state with const { client, isCurrent } = target;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 118 | const requestId = newRequestId(); | Assignment / declaration | Sets or initializes state with const requestId = newRequestId();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 119 | view.pending(actionId); | Call, signature or argument list | Uses view.pending in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.pending |
| 120 | view.requestError(null); | Call, signature or argument list | Uses view.requestError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.requestError |
| 121 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 122 | let record: MotionRequestRecord; | Statement / continuation | Contributes let record: MotionRequestRecord; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 124 | record = await client.request(actionId, mode, closure, requestId); | Assignment / declaration | Sets or initializes state with record = await client.request(actionId, mode, closure, requestId);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 126 | if (!noResponse(err)) throw err; | Branch, loop or handler | Controls the following block with if (!noResponse(err)) throw err;. | Can change which calls and state updates execute. | Enclosing implementation |
| 127 | record = await client.request(actionId, mode, closure, requestId); | Assignment / declaration | Sets or initializes state with record = await client.request(actionId, mode, closure, requestId);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | if (!isCurrent()) return; | Branch, loop or handler | Controls the following block with if (!isCurrent()) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | view.last(record); | Call, signature or argument list | Uses view.last in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.last |
| 131 | await Promise.all([loadLog(target, view), loadStatus(target, view)]); | Call, signature or argument list | Uses Promise.all in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Promise.all |
| 132 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 133 | if (!isCurrent()) return; | Branch, loop or handler | Controls the following block with if (!isCurrent()) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 134 | view.requestError( | Call, signature or argument list | Uses view.requestError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.requestError |
| 135 | noResponse(err) | Call, signature or argument list | Uses noResponse in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | noResponse |
| 136 | ? `No response from the backend: request ${requestId} may have run; the motion status and log show its outcome` | Statement / continuation | Contributes ? `No response from the backend: request ${requestId} may have run; the motion status and log show its outcome` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | : describe(err), | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 138 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | if (noResponse(err)) await Promise.all([loadLog(target, view), loadStatus(target, view)]); | Branch, loop or handler | Controls the following block with if (noResponse(err)) await Promise.all([loadLog(target, view), loadStatus(target, view)]);. | Can change which calls and state updates execute. | Enclosing implementation |
| 140 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | if (isCurrent()) view.pending(null); | Branch, loop or handler | Controls the following block with if (isCurrent()) view.pending(null);. | Can change which calls and state updates execute. | Enclosing implementation |
| 142 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-19c6833b8cf54c"></a>

#### 10.590 Booster_T2/dashboard/frontend/src/services/robotScopedRead.ts

- Package and format — · typescript · browser / Node.js build. 41 lines.
- Role robotScopedRead — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * One read of a robot-scoped snapshot (sensors, safety, perception,
    3   * navigation: Stages 23–26), free of React so the robot-switch rules are
    4   * testable. The hooks supply the target and the store.
    5   *
    6   * A response is dropped when its robot is no longer the one the page shows
    7   * (`isCurrent`), and refused when it names another robot than the one asked:
    8   * one robot's data never lands on another.
    9   */
   10  import { ApiError } from "@/services/apiClient";
   11  import type { RobotId } from "@/types/robots";
   12  
   13  export interface ScopedTarget<T> {
   14    robotId: RobotId;
   15    read: () => Promise<T>;
   16    isCurrent: () => boolean;
   17  }
   18  
   19  export interface ScopedSink<T> {
   20    setSnapshot: (snapshot: T, receivedAt: number) => void;
   21    setError: (error: string | null) => void;
   22  }
   23  
   24  export async function loadRobotScoped<T extends { robot_id: string }>(
   25    target: ScopedTarget<T>,
   26    sink: ScopedSink<T>,
   27    what = "Data",
   28    now: () => number = () => performance.now(),
   29  ): Promise<void> {
   30    try {
   31      const snapshot = await target.read();
   32      if (!target.isCurrent()) return;
   33      if (snapshot.robot_id !== target.robotId) {
   34        sink.setError(`${what} of ${snapshot.robot_id} received for ${target.robotId}: not shown`);
   35        return;
   36      }
   37      sink.setSnapshot(snapshot, now());
   38    } catch (err) {
   39      if (target.isCurrent()) sink.setError(err instanceof ApiError ? err.message : `${what} read failed`);
   40    }
   41  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * One read of a robot-scoped snapshot (sensors, safety, perception, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * navigation: Stages 23–26), free of React so the robot-switch rules are | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * testable. The hooks supply the target and the store. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | * A response is dropped when its robot is no longer the one the page shows | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * (`isCurrent`), and refused when it names another robot than the one asked: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * one robot's data never lands on another. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | import { ApiError } from "@/services/apiClient"; | Statement / continuation | Contributes import { ApiError } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import type { RobotId } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotId } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | export interface ScopedTarget&lt;T&gt; { | Statement / continuation | Contributes export interface ScopedTarget&lt;T&gt; { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | robotId: RobotId; | Statement / continuation | Contributes robotId: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | read: () =&gt; Promise&lt;T&gt;; | Call, signature or argument list | Uses read: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | read: |
| 16 | isCurrent: () =&gt; boolean; | Call, signature or argument list | Uses isCurrent: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isCurrent: |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | export interface ScopedSink&lt;T&gt; { | Statement / continuation | Contributes export interface ScopedSink&lt;T&gt; { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | setSnapshot: (snapshot: T, receivedAt: number) =&gt; void; | Call, signature or argument list | Uses setSnapshot: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setSnapshot: |
| 21 | setError: (error: string \| null) =&gt; void; | Call, signature or argument list | Uses setError: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setError: |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | export async function loadRobotScoped&lt;T extends { robot_id: string }&gt;( | Call, signature or argument list | Uses &gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt; |
| 25 | target: ScopedTarget&lt;T&gt;, | Statement / continuation | Contributes target: ScopedTarget&lt;T&gt;, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | sink: ScopedSink&lt;T&gt;, | Statement / continuation | Contributes sink: ScopedSink&lt;T&gt;, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | what = "Data", | Assignment / declaration | Sets or initializes state with what = "Data",. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | now: () =&gt; number = () =&gt; performance.now(), | Assignment / declaration | Sets or initializes state with now: () =&gt; number = () =&gt; performance.now(),. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | ): Promise&lt;void&gt; { | Statement / continuation | Contributes ): Promise&lt;void&gt; { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | const snapshot = await target.read(); | Assignment / declaration | Sets or initializes state with const snapshot = await target.read();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | if (!target.isCurrent()) return; | Branch, loop or handler | Controls the following block with if (!target.isCurrent()) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | if (snapshot.robot_id !== target.robotId) { | Branch, loop or handler | Controls the following block with if (snapshot.robot_id !== target.robotId) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | sink.setError(`${what} of ${snapshot.robot_id} received for ${target.robotId}: not shown`); | Call, signature or argument list | Uses sink.setError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sink.setError |
| 35 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | sink.setSnapshot(snapshot, now()); | Call, signature or argument list | Uses sink.setSnapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sink.setSnapshot |
| 38 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 39 | if (target.isCurrent()) sink.setError(err instanceof ApiError ? err.message : `${what} read failed`); | Branch, loop or handler | Controls the following block with if (target.isCurrent()) sink.setError(err instanceof ApiError ? err.message : `${what} read failed`);. | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3c422d3298a78d"></a>

#### 10.591 Booster_T2/dashboard/frontend/src/services/robotSensors.test.ts

- Package and format — · typescript · browser / Node.js build. 125 lines.
- Role robotSensors.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 23: sensor reads are robot-scoped. A late reply for the previous
    3   * robot is dropped, a reply naming another robot is refused, a robot switch
    4   * drops the previous robot's snapshot, and freshness ages locally.
    5   */
    6  import { afterEach, describe, expect, it, vi } from "vitest";
    7  import { api, sensorsUrl } from "@/services/apiClient";
    8  import { useRobotStore } from "@/stores/robotStore";
    9  import { useSensorStore } from "@/stores/sensorStore";
   10  import boosterMock from "@/test/fixtures/sensors_booster_mock.json";
   11  import unitreeLive from "@/test/fixtures/sensors_unitree_live.json";
   12  import registered from "@/test/fixtures/robots.json";
   13  import type { Freshness } from "@/types/api";
   14  import type { RobotDescriptor } from "@/types/robots";
   15  import type { SensorSnapshot } from "@/types/sensors";
   16  import { sensorAge, sensorHealth } from "@/utils/sensorView";
   17  import { loadSensors, type SensorsSink } from "./robotSensors";
   18  
   19  const booster = boosterMock as SensorSnapshot;
   20  const unitree = unitreeLive as SensorSnapshot;
   21  
   22  function sink() {
   23    const calls: { snapshot: SensorSnapshot[]; error: (string | null)[] } = { snapshot: [], error: [] };
   24    const s: SensorsSink = { setSnapshot: (snap) => calls.snapshot.push(snap), setError: (e) => calls.error.push(e) };
   25    return { s, calls };
   26  }
   27  
   28  describe("loadSensors", () => {
   29    it("stores the snapshot of the robot it asked for", async () => {
   30      const { s, calls } = sink();
   31      await loadSensors({ robotId: "booster_t2", read: async () => booster, isCurrent: () => true }, s);
   32      expect(calls.snapshot).toEqual([booster]);
   33    });
   34  
   35    it("drops a late reply for a robot that is no longer shown (switch during the read)", async () => {
   36      const { s, calls } = sink();
   37      let current = "booster_t2";
   38      let release!: (v: SensorSnapshot) => void;
   39      const pending = loadSensors(
   40        { robotId: "booster_t2", read: () => new Promise((r) => (release = r)), isCurrent: () => current === "booster_t2" },
   41        s,
   42      );
   43      current = "unitree_r1";
   44      release(booster);
   45      await pending;
   46      expect(calls).toEqual({ snapshot: [], error: [] });
   47    });
   48  
   49    it("refuses a reply that names another robot", async () => {
   50      const { s, calls } = sink();
   51      await loadSensors({ robotId: "unitree_r1", read: async () => booster, isCurrent: () => true }, s);
   52      expect(calls.snapshot).toEqual([]);
   53      expect(calls.error[0]).toContain("booster_t2 received for unitree_r1");
   54    });
   55  
   56    it("reports an error only for the current robot", async () => {
   57      const { s, calls } = sink();
   58      await loadSensors({ robotId: "booster_t2", read: () => Promise.reject(new Error("x")), isCurrent: () => false }, s);
   59      expect(calls.error).toEqual([]);
   60    });
   61  });
   62  
   63  describe("sensor store", () => {
   64    const ROBOTS = (registered as RobotDescriptor[]).map((r) => ({ ...r, integration_state: "available" as const, selectable: true }));
   65  
   66    it("a robot switch drops the previous robot's snapshot", () => {
   67      useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready", pending: null, selectError: null });
   68      useSensorStore.getState().setSnapshot(booster, 1);
   69      useRobotStore.setState({ active: ROBOTS[1]! });
   70      expect(useSensorStore.getState()).toMatchObject({ snapshot: null, receivedAt: null, error: null });
   71    });
   72  });
   73  
   74  describe("sensor client", () => {
   75    afterEach(() => vi.unstubAllGlobals());
   76  
   77    it("reads the robot-scoped route and never `active`", async () => {
   78      const urls: string[] = [];
   79      vi.stubGlobal("fetch", (url: string) => {
   80        urls.push(url);
   81        return Promise.resolve(new Response(JSON.stringify(unitree), { status: 200, headers: { "Content-Type": "application/json" } }));
   82      });
   83      await expect(api.sensors("unitree_r1")).resolves.toMatchObject({ robot_id: "unitree_r1" });
   84      await expect(api.sensors("active" as never)).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" });
   85      expect(urls).toEqual([sensorsUrl("unitree_r1")]);
   86      expect(sensorsUrl("unitree_r1")).toBe("/api/robots/unitree_r1/sensors");
   87    });
   88  });
   89  
   90  describe("sensor freshness", () => {
   91    const f = (age: number | null, after = 1000, received = true): Freshness => ({
   92      received,
   93      last_update: null,
   94      age_ms: age,
   95      stale: received ? after > 0 && age! > after : true,
   96      stale_after_ms: after,
   97    });
   98    const live = { label: "IMU", state: "LIVE" as const, origin: "ROBOT" as const, source: "rt/secondary_imu", freshness: f(100) };
   99    const opts = { paused: false, capability: "supported" as const };
  100  
  101    it("ages between responses: live data past its threshold reads Stale", () => {
  102      expect(sensorAge(f(100), 200, false)).toEqual({ received: true, ageMs: 300, stale: false });
  103      expect(sensorAge(f(100), 1200, false)!.stale).toBe(true);
  104      expect(sensorHealth(live, sensorAge(f(100), 200, false), opts)).toMatchObject({ label: "Live", live: true });
  105      expect(sensorHealth(live, sensorAge(f(100), 1200, false), opts)).toMatchObject({ state: "STALE", label: "Stale", live: false });
  106    });
  107  
  108    it("an event source is never stale by age, but is when reads stopped", () => {
  109      expect(sensorAge(f(60_000, 0), 5_000, false)!.stale).toBe(false);
  110      expect(sensorAge(f(60_000, 0), 5_000, true)!.stale).toBe(true);
  111    });
  112  
  113    it("nothing received is not live; mock data says so; paused data is not live", () => {
  114      expect(sensorAge(f(null, 1000, false), 0, false)).toEqual({ received: false, ageMs: null, stale: true });
  115      expect(sensorHealth({ ...live, origin: "MOCK" }, sensorAge(f(10), 0, false), opts)).toMatchObject({ label: "Mock", tone: "mock" });
  116      expect(sensorHealth(live, sensorAge(f(10), 0, false), { ...opts, paused: true })).toMatchObject({ label: "Paused", live: false });
  117    });
  118  
  119    it("states without data say why, test-later robots say so", () => {
  120      const missing = { ...live, state: "UNAVAILABLE" as const, freshness: null, reason: "runtime not loaded" };
  121      expect(sensorHealth(missing, null, opts)).toMatchObject({ label: "Not available", detail: "runtime not loaded", live: false });
  122      expect(sensorHealth(missing, null, { ...opts, capability: "test_later" }).detail).toBe("runtime not loaded · hardware test later");
  123      expect(sensorHealth({ ...missing, state: "NOT_REPORTED", reason: "" }, null, opts).label).toBe("Not reported");
  124    });
  125  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 23: sensor reads are robot-scoped. A late reply for the previous | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * robot is dropped, a reply naming another robot is refused, a robot switch | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * drops the previous robot's snapshot, and freshness ages locally. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { afterEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { api, sensorsUrl } from "@/services/apiClient"; | Statement / continuation | Contributes import { api, sensorsUrl } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { useSensorStore } from "@/stores/sensorStore"; | Statement / continuation | Contributes import { useSensorStore } from "@/stores/sensorStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import boosterMock from "@/test/fixtures/sensors_booster_mock.json"; | Statement / continuation | Contributes import boosterMock from "@/test/fixtures/sensors_booster_mock.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import unitreeLive from "@/test/fixtures/sensors_unitree_live.json"; | Statement / continuation | Contributes import unitreeLive from "@/test/fixtures/sensors_unitree_live.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import registered from "@/test/fixtures/robots.json"; | Statement / continuation | Contributes import registered from "@/test/fixtures/robots.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | import type { Freshness } from "@/types/api"; | Statement / continuation | Contributes import type { Freshness } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | import type { RobotDescriptor } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotDescriptor } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | import type { SensorSnapshot } from "@/types/sensors"; | Statement / continuation | Contributes import type { SensorSnapshot } from "@/types/sensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | import { sensorAge, sensorHealth } from "@/utils/sensorView"; | Statement / continuation | Contributes import { sensorAge, sensorHealth } from "@/utils/sensorView"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | import { loadSensors, type SensorsSink } from "./robotSensors"; | Statement / continuation | Contributes import { loadSensors, type SensorsSink } from "./robotSensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const booster = boosterMock as SensorSnapshot; | Assignment / declaration | Sets or initializes state with const booster = boosterMock as SensorSnapshot;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | const unitree = unitreeLive as SensorSnapshot; | Assignment / declaration | Sets or initializes state with const unitree = unitreeLive as SensorSnapshot;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | function sink() { | Call, signature or argument list | Uses sink in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sink |
| 23 | const calls: { snapshot: SensorSnapshot[]; error: (string \| null)[] } = { snapshot: [], error: [] }; | Assignment / declaration | Sets or initializes state with const calls: { snapshot: SensorSnapshot[]; error: (string \| null)[] } = { snapshot: [], error: [] };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | const s: SensorsSink = { setSnapshot: (snap) =&gt; calls.snapshot.push(snap), setError: (e) =&gt; calls.error.push(e) }; | Assignment / declaration | Sets or initializes state with const s: SensorsSink = { setSnapshot: (snap) =&gt; calls.snapshot.push(snap), setError: (e) =&gt; calls.error.push(e) };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | return { s, calls }; | Control transfer | Executes return { s, calls }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | describe("loadSensors", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 29 | it("stores the snapshot of the robot it asked for", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 30 | const { s, calls } = sink(); | Assignment / declaration | Sets or initializes state with const { s, calls } = sink();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | await loadSensors({ robotId: "booster_t2", read: async () =&gt; booster, isCurrent: () =&gt; true }, s); | Call, signature or argument list | Uses loadSensors in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadSensors |
| 32 | expect(calls.snapshot).toEqual([booster]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 33 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | it("drops a late reply for a robot that is no longer shown (switch during the read)", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 36 | const { s, calls } = sink(); | Assignment / declaration | Sets or initializes state with const { s, calls } = sink();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | let current = "booster_t2"; | Assignment / declaration | Sets or initializes state with let current = "booster_t2";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | let release!: (v: SensorSnapshot) =&gt; void; | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 39 | const pending = loadSensors( | Assignment / declaration | Sets or initializes state with const pending = loadSensors(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | { robotId: "booster_t2", read: () =&gt; new Promise((r) =&gt; (release = r)), isCurrent: () =&gt; current === "booster_t2" }, | Assignment / declaration | Sets or initializes state with { robotId: "booster_t2", read: () =&gt; new Promise((r) =&gt; (release = r)), isCurrent: () =&gt; current === "booster_t2" },. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | s, | Statement / continuation | Contributes s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | current = "unitree_r1"; | Assignment / declaration | Sets or initializes state with current = "unitree_r1";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | release(booster); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 45 | await pending; | Statement / continuation | Contributes await pending; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | expect(calls).toEqual({ snapshot: [], error: [] }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 47 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | it("refuses a reply that names another robot", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 50 | const { s, calls } = sink(); | Assignment / declaration | Sets or initializes state with const { s, calls } = sink();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | await loadSensors({ robotId: "unitree_r1", read: async () =&gt; booster, isCurrent: () =&gt; true }, s); | Call, signature or argument list | Uses loadSensors in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadSensors |
| 52 | expect(calls.snapshot).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 53 | expect(calls.error[0]).toContain("booster_t2 received for unitree_r1"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 54 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | it("reports an error only for the current robot", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 57 | const { s, calls } = sink(); | Assignment / declaration | Sets or initializes state with const { s, calls } = sink();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | await loadSensors({ robotId: "booster_t2", read: () =&gt; Promise.reject(new Error("x")), isCurrent: () =&gt; false }, s); | Call, signature or argument list | Uses loadSensors in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadSensors |
| 59 | expect(calls.error).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 60 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | describe("sensor store", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 64 | const ROBOTS = (registered as RobotDescriptor[]).map((r) =&gt; ({ ...r, integration_state: "available" as const, selectable: true })); | Assignment / declaration | Sets or initializes state with const ROBOTS = (registered as RobotDescriptor[]).map((r) =&gt; ({ ...r, integration_state: "available" as const, selectable: true }));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | it("a robot switch drops the previous robot's snapshot", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 67 | useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready", pending: null, selectError: null }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 68 | useSensorStore.getState().setSnapshot(booster, 1); | Call, signature or argument list | Uses useSensorStore.getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useSensorStore.getState |
| 69 | useRobotStore.setState({ active: ROBOTS[1]! }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 70 | expect(useSensorStore.getState()).toMatchObject({ snapshot: null, receivedAt: null, error: null }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 71 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | describe("sensor client", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 75 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | it("reads the robot-scoped route and never `active`", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 78 | const urls: string[] = []; | Assignment / declaration | Sets or initializes state with const urls: string[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | vi.stubGlobal("fetch", (url: string) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 80 | urls.push(url); | Call, signature or argument list | Uses urls.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | urls.push |
| 81 | return Promise.resolve(new Response(JSON.stringify(unitree), { status: 200, headers: { "Content-Type": "application/json" } })); | Control transfer | Executes return Promise.resolve(new Response(JSON.stringify(unitree), { status: 200, headers: { "Content-Type": "application/json" } })); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 82 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | await expect(api.sensors("unitree_r1")).resolves.toMatchObject({ robot_id: "unitree_r1" }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 84 | await expect(api.sensors("active" as never)).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 85 | expect(urls).toEqual([sensorsUrl("unitree_r1")]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 86 | expect(sensorsUrl("unitree_r1")).toBe("/api/robots/unitree_r1/sensors"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 87 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | describe("sensor freshness", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 91 | const f = (age: number \| null, after = 1000, received = true): Freshness =&gt; ({ | Assignment / declaration | Sets or initializes state with const f = (age: number \| null, after = 1000, received = true): Freshness =&gt; ({. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | received, | Statement / continuation | Contributes received, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | last_update: null, | Statement / continuation | Contributes last_update: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | age_ms: age, | Statement / continuation | Contributes age_ms: age, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | stale: received ? after &gt; 0 && age! &gt; after : true, | Statement / continuation | Contributes stale: received ? after &gt; 0 && age! &gt; after : true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | stale_after_ms: after, | Statement / continuation | Contributes stale_after_ms: after, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | const live = { label: "IMU", state: "LIVE" as const, origin: "ROBOT" as const, source: "rt/secondary_imu", freshness: f(100) }; | Assignment / declaration | Sets or initializes state with const live = { label: "IMU", state: "LIVE" as const, origin: "ROBOT" as const, source: "rt/secondary_imu", freshness: f(100) };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | const opts = { paused: false, capability: "supported" as const }; | Assignment / declaration | Sets or initializes state with const opts = { paused: false, capability: "supported" as const };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | it("ages between responses: live data past its threshold reads Stale", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 102 | expect(sensorAge(f(100), 200, false)).toEqual({ received: true, ageMs: 300, stale: false }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 103 | expect(sensorAge(f(100), 1200, false)!.stale).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 104 | expect(sensorHealth(live, sensorAge(f(100), 200, false), opts)).toMatchObject({ label: "Live", live: true }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 105 | expect(sensorHealth(live, sensorAge(f(100), 1200, false), opts)).toMatchObject({ state: "STALE", label: "Stale", live: false }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 106 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | it("an event source is never stale by age, but is when reads stopped", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 109 | expect(sensorAge(f(60_000, 0), 5_000, false)!.stale).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 110 | expect(sensorAge(f(60_000, 0), 5_000, true)!.stale).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 111 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | it("nothing received is not live; mock data says so; paused data is not live", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 114 | expect(sensorAge(f(null, 1000, false), 0, false)).toEqual({ received: false, ageMs: null, stale: true }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 115 | expect(sensorHealth({ ...live, origin: "MOCK" }, sensorAge(f(10), 0, false), opts)).toMatchObject({ label: "Mock", tone: "mock" }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 116 | expect(sensorHealth(live, sensorAge(f(10), 0, false), { ...opts, paused: true })).toMatchObject({ label: "Paused", live: false }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 117 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | it("states without data say why, test-later robots say so", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 120 | const missing = { ...live, state: "UNAVAILABLE" as const, freshness: null, reason: "runtime not loaded" }; | Assignment / declaration | Sets or initializes state with const missing = { ...live, state: "UNAVAILABLE" as const, freshness: null, reason: "runtime not loaded" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | expect(sensorHealth(missing, null, opts)).toMatchObject({ label: "Not available", detail: "runtime not loaded", live: false }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 122 | expect(sensorHealth(missing, null, { ...opts, capability: "test_later" }).detail).toBe("runtime not loaded · hardware test later"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 123 | expect(sensorHealth({ ...missing, state: "NOT_REPORTED", reason: "" }, null, opts).label).toBe("Not reported"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 124 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9d938470d4fb4e"></a>

#### 10.592 Booster_T2/dashboard/frontend/src/services/robotSensors.ts

- Package and format — · typescript · browser / Node.js build. 9 lines.
- Role robotSensors — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /** Sensor reads for one robot (Stage 23): the shared robot-scoped read rules. */
    2  import type { SensorSnapshot } from "@/types/sensors";
    3  import { loadRobotScoped, type ScopedSink, type ScopedTarget } from "./robotScopedRead";
    4  
    5  export type SensorsTarget = ScopedTarget<SensorSnapshot>;
    6  export type SensorsSink = ScopedSink<SensorSnapshot>;
    7  
    8  export const loadSensors = (target: SensorsTarget, sink: SensorsSink, now?: () => number) =>
    9    loadRobotScoped(target, sink, "Sensor data", now);
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** Sensor reads for one robot (Stage 23): the shared robot-scoped read rules. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | import type { SensorSnapshot } from "@/types/sensors"; | Statement / continuation | Contributes import type { SensorSnapshot } from "@/types/sensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { loadRobotScoped, type ScopedSink, type ScopedTarget } from "./robotScopedRead"; | Statement / continuation | Contributes import { loadRobotScoped, type ScopedSink, type ScopedTarget } from "./robotScopedRead"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | export type SensorsTarget = ScopedTarget&lt;SensorSnapshot&gt;; | Assignment / declaration | Sets or initializes state with export type SensorsTarget = ScopedTarget&lt;SensorSnapshot&gt;;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 6 | export type SensorsSink = ScopedSink&lt;SensorSnapshot&gt;; | Assignment / declaration | Sets or initializes state with export type SensorsSink = ScopedSink&lt;SensorSnapshot&gt;;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export const loadSensors = (target: SensorsTarget, sink: SensorsSink, now?: () =&gt; number) =&gt; | Assignment / declaration | Sets or initializes state with export const loadSensors = (target: SensorsTarget, sink: SensorsSink, now?: () =&gt; number) =&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 | loadRobotScoped(target, sink, "Sensor data", now); | Call, signature or argument list | Uses loadRobotScoped in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loadRobotScoped |

<a id="f-c72584447b27b5"></a>

#### 10.593 Booster_T2/dashboard/frontend/src/services/robotTasks.test.ts

- Package and format — · typescript · browser / Node.js build. 72 lines.
- Role robotTasks.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 28: AI task commands are bound to one explicitly named robot. A late
    3   * result for a robot that is no longer shown is dropped, a task naming another
    4   * robot is refused, and only software modes can be proposed.
    5   */
    6  import { afterEach, describe, expect, it, vi } from "vitest";
    7  import tasks from "@/test/fixtures/ai_tasks_booster.json";
    8  import type { Task, TaskList } from "@/types/aiTasks";
    9  import { aiUrls, api, type AiClient } from "./apiClient";
   10  import { cancelTask, proposeTask, runTask, type TaskResultView } from "./robotTasks";
   11  
   12  const task = (tasks as TaskList).tasks[0]!;
   13  
   14  function view() {
   15    const calls = { result: [] as Task[], error: [] as (string | null)[] };
   16    const v: TaskResultView = { result: (t) => calls.result.push(t), error: (e) => calls.error.push(e), pending: () => undefined };
   17    return { v, calls };
   18  }
   19  
   20  const client = (t: Task | Promise<Task>): AiClient => ({
   21    robotId: "booster_t2",
   22    context: () => Promise.reject(new Error("unused")),
   23    conversation: () => Promise.reject(new Error("unused")),
   24    tasks: () => Promise.reject(new Error("unused")),
   25    propose: () => Promise.resolve(t),
   26    run: () => Promise.resolve(t),
   27    cancel: () => Promise.resolve(t),
   28  });
   29  
   30  describe("AI task commands", () => {
   31    afterEach(() => vi.unstubAllGlobals());
   32  
   33    it("shows the task of the robot it was sent to", async () => {
   34      const { v, calls } = view();
   35      await runTask({ client: client(task), isCurrent: () => true }, v, task.task_id);
   36      expect(calls.result).toEqual([task]);
   37    });
   38  
   39    it("drops a late result after a robot switch (the task stays with its robot)", async () => {
   40      const { v, calls } = view();
   41      let current = true;
   42      let release!: (t: Task) => void;
   43      const pending = proposeTask({ client: client(new Promise((r) => (release = r))), isCurrent: () => current }, v, "wave", "simulate");
   44      current = false;
   45      release(task);
   46      await pending;
   47      expect(calls.result).toEqual([]);
   48      expect(calls.error).toEqual([]);
   49    });
   50  
   51    it("refuses a task that names another robot (task A never shown as B's)", async () => {
   52      const { v, calls } = view();
   53      await cancelTask({ client: client({ ...task, robot_id: "unitree_r1" }), isCurrent: () => true }, v, task.task_id);
   54      expect(calls.result).toEqual([]);
   55      expect(calls.error[0]).toContain("unitree_r1 received for booster_t2");
   56    });
   57  
   58    it("goes to the robot-scoped AI routes with intent and a software mode, and refuses `active`", async () => {
   59      const sent: { url: string; body: unknown }[] = [];
   60      vi.stubGlobal("fetch", (url: string, init: RequestInit) => {
   61        sent.push({ url, body: init.body ? JSON.parse(String(init.body)) : null });
   62        return Promise.resolve(new Response(JSON.stringify(task), { status: 200, headers: { "Content-Type": "application/json" } }));
   63      });
   64      await api.ai("booster_t2").propose("wave", "simulate");
   65      await api.ai("booster_t2").run("t-1");
   66      await expect(api.ai("active" as never).propose("wave", "dry_run")).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" });
   67      expect(sent).toEqual([
   68        { url: aiUrls.tasks("booster_t2"), body: { intent: "wave", mode: "simulate" } },
   69        { url: aiUrls.run("booster_t2", "t-1"), body: null },
   70      ]);
   71    });
   72  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 28: AI task commands are bound to one explicitly named robot. A late | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * result for a robot that is no longer shown is dropped, a task naming another | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * robot is refused, and only software modes can be proposed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { afterEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import tasks from "@/test/fixtures/ai_tasks_booster.json"; | Statement / continuation | Contributes import tasks from "@/test/fixtures/ai_tasks_booster.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { Task, TaskList } from "@/types/aiTasks"; | Statement / continuation | Contributes import type { Task, TaskList } from "@/types/aiTasks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { aiUrls, api, type AiClient } from "./apiClient"; | Statement / continuation | Contributes import { aiUrls, api, type AiClient } from "./apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { cancelTask, proposeTask, runTask, type TaskResultView } from "./robotTasks"; | Statement / continuation | Contributes import { cancelTask, proposeTask, runTask, type TaskResultView } from "./robotTasks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | const task = (tasks as TaskList).tasks[0]!; | Assignment / declaration | Sets or initializes state with const task = (tasks as TaskList).tasks[0]!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | function view() { | Call, signature or argument list | Uses view in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view |
| 15 | const calls = { result: [] as Task[], error: [] as (string \| null)[] }; | Assignment / declaration | Sets or initializes state with const calls = { result: [] as Task[], error: [] as (string \| null)[] };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | const v: TaskResultView = { result: (t) =&gt; calls.result.push(t), error: (e) =&gt; calls.error.push(e), pending: () =&gt; undefined }; | Assignment / declaration | Sets or initializes state with const v: TaskResultView = { result: (t) =&gt; calls.result.push(t), error: (e) =&gt; calls.error.push(e), pending: () =&gt; undefined };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | return { v, calls }; | Control transfer | Executes return { v, calls }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | const client = (t: Task \| Promise&lt;Task&gt;): AiClient =&gt; ({ | Assignment / declaration | Sets or initializes state with const client = (t: Task \| Promise&lt;Task&gt;): AiClient =&gt; ({. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | robotId: "booster_t2", | Statement / continuation | Contributes robotId: "booster_t2", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | context: () =&gt; Promise.reject(new Error("unused")), | Call, signature or argument list | Uses context: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | context: |
| 23 | conversation: () =&gt; Promise.reject(new Error("unused")), | Call, signature or argument list | Uses conversation: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | conversation: |
| 24 | tasks: () =&gt; Promise.reject(new Error("unused")), | Call, signature or argument list | Uses tasks: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tasks: |
| 25 | propose: () =&gt; Promise.resolve(t), | Call, signature or argument list | Uses propose: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | propose: |
| 26 | run: () =&gt; Promise.resolve(t), | Call, signature or argument list | Uses run: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | run: |
| 27 | cancel: () =&gt; Promise.resolve(t), | Call, signature or argument list | Uses cancel: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cancel: |
| 28 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | describe("AI task commands", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 31 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | it("shows the task of the robot it was sent to", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 34 | const { v, calls } = view(); | Assignment / declaration | Sets or initializes state with const { v, calls } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | await runTask({ client: client(task), isCurrent: () =&gt; true }, v, task.task_id); | Call, signature or argument list | Uses runTask in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | runTask |
| 36 | expect(calls.result).toEqual([task]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 37 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | it("drops a late result after a robot switch (the task stays with its robot)", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 40 | const { v, calls } = view(); | Assignment / declaration | Sets or initializes state with const { v, calls } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | let current = true; | Assignment / declaration | Sets or initializes state with let current = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | let release!: (t: Task) =&gt; void; | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 43 | const pending = proposeTask({ client: client(new Promise((r) =&gt; (release = r))), isCurrent: () =&gt; current }, v, "wave", "simulate"); | Assignment / declaration | Sets or initializes state with const pending = proposeTask({ client: client(new Promise((r) =&gt; (release = r))), isCurrent: () =&gt; current }, v, "wave", "simulate");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | current = false; | Assignment / declaration | Sets or initializes state with current = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | release(task); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 46 | await pending; | Statement / continuation | Contributes await pending; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | expect(calls.result).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 48 | expect(calls.error).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 49 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | it("refuses a task that names another robot (task A never shown as B's)", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 52 | const { v, calls } = view(); | Assignment / declaration | Sets or initializes state with const { v, calls } = view();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | await cancelTask({ client: client({ ...task, robot_id: "unitree_r1" }), isCurrent: () =&gt; true }, v, task.task_id); | Call, signature or argument list | Uses cancelTask in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cancelTask |
| 54 | expect(calls.result).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 55 | expect(calls.error[0]).toContain("unitree_r1 received for booster_t2"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 56 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | it("goes to the robot-scoped AI routes with intent and a software mode, and refuses `active`", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 59 | const sent: { url: string; body: unknown }[] = []; | Assignment / declaration | Sets or initializes state with const sent: { url: string; body: unknown }[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | vi.stubGlobal("fetch", (url: string, init: RequestInit) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 61 | sent.push({ url, body: init.body ? JSON.parse(String(init.body)) : null }); | Call, signature or argument list | Uses sent.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sent.push |
| 62 | return Promise.resolve(new Response(JSON.stringify(task), { status: 200, headers: { "Content-Type": "application/json" } })); | Control transfer | Executes return Promise.resolve(new Response(JSON.stringify(task), { status: 200, headers: { "Content-Type": "application/json" } })); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | await api.ai("booster_t2").propose("wave", "simulate"); | Call, signature or argument list | Uses api.ai in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.ai |
| 65 | await api.ai("booster_t2").run("t-1"); | Call, signature or argument list | Uses api.ai in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.ai |
| 66 | await expect(api.ai("active" as never).propose("wave", "dry_run")).rejects.toMatchObject({ code: "EXPLICIT_ROBOT_REQUIRED" }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 67 | expect(sent).toEqual([ | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 68 | { url: aiUrls.tasks("booster_t2"), body: { intent: "wave", mode: "simulate" } }, | Call, signature or argument list | Uses aiUrls.tasks in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | aiUrls.tasks |
| 69 | { url: aiUrls.run("booster_t2", "t-1"), body: null }, | Call, signature or argument list | Uses aiUrls.run in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | aiUrls.run |
| 70 | ]); | Statement / continuation | Contributes ]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-54ffd0a8745cff"></a>

#### 10.594 Booster_T2/dashboard/frontend/src/services/robotTasks.ts

- Package and format — · typescript · browser / Node.js build. 49 lines.
- Role robotTasks — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * AI task commands for one robot (Stage 28), free of React so the robot-switch
    3   * rules are testable.
    4   *
    5   * A task is proposed for one explicitly named robot and stays that robot's; a
    6   * run or cancel names it again. A late result for a robot that is no longer
    7   * shown is dropped, and a result naming another robot is refused. Only the
    8   * software modes can be proposed from the page; a robot switch sends nothing.
    9   */
   10  import { ApiError, type AiClient } from "@/services/apiClient";
   11  import type { Task } from "@/types/aiTasks";
   12  
   13  export type TaskMode = "dry_run" | "simulate";
   14  
   15  export interface TaskTarget {
   16    client: AiClient;
   17    isCurrent: () => boolean;
   18  }
   19  
   20  export interface TaskResultView {
   21    result: (task: Task) => void;
   22    error: (message: string | null) => void;
   23    pending: (pending: boolean) => void;
   24  }
   25  
   26  async function send(target: TaskTarget, view: TaskResultView, call: () => Promise<Task>): Promise<void> {
   27    view.pending(true);
   28    try {
   29      const task = await call();
   30      if (!target.isCurrent()) return;
   31      if (task.robot_id !== target.client.robotId) {
   32        view.error(`Task of ${task.robot_id} received for ${target.client.robotId}: not shown`);
   33        return;
   34      }
   35      view.result(task);
   36      view.error(null);
   37    } catch (err) {
   38      if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "AI task request failed");
   39    } finally {
   40      if (target.isCurrent()) view.pending(false);
   41    }
   42  }
   43  
   44  export const proposeTask = (target: TaskTarget, view: TaskResultView, intent: string, mode: TaskMode) =>
   45    send(target, view, () => target.client.propose(intent, mode));
   46  
   47  export const runTask = (target: TaskTarget, view: TaskResultView, taskId: string) => send(target, view, () => target.client.run(taskId));
   48  
   49  export const cancelTask = (target: TaskTarget, view: TaskResultView, taskId: string) => send(target, view, () => target.client.cancel(taskId));
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * AI task commands for one robot (Stage 28), free of React so the robot-switch | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * rules are testable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | * A task is proposed for one explicitly named robot and stays that robot's; a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * run or cancel names it again. A late result for a robot that is no longer | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * shown is dropped, and a result naming another robot is refused. Only the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * software modes can be proposed from the page; a robot switch sends nothing. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | import { ApiError, type AiClient } from "@/services/apiClient"; | Statement / continuation | Contributes import { ApiError, type AiClient } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import type { Task } from "@/types/aiTasks"; | Statement / continuation | Contributes import type { Task } from "@/types/aiTasks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | export type TaskMode = "dry_run" \| "simulate"; | Assignment / declaration | Sets or initializes state with export type TaskMode = "dry_run" \| "simulate";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | export interface TaskTarget { | Statement / continuation | Contributes export interface TaskTarget { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | client: AiClient; | Statement / continuation | Contributes client: AiClient; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | isCurrent: () =&gt; boolean; | Call, signature or argument list | Uses isCurrent: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isCurrent: |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | export interface TaskResultView { | Statement / continuation | Contributes export interface TaskResultView { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | result: (task: Task) =&gt; void; | Call, signature or argument list | Uses result: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result: |
| 22 | error: (message: string \| null) =&gt; void; | Call, signature or argument list | Uses error: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | error: |
| 23 | pending: (pending: boolean) =&gt; void; | Call, signature or argument list | Uses pending: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | pending: |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | async function send(target: TaskTarget, view: TaskResultView, call: () =&gt; Promise&lt;Task&gt;): Promise&lt;void&gt; { | Call, signature or argument list | Uses send in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | send |
| 27 | view.pending(true); | Call, signature or argument list | Uses view.pending in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.pending |
| 28 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | const task = await call(); | Assignment / declaration | Sets or initializes state with const task = await call();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | if (!target.isCurrent()) return; | Branch, loop or handler | Controls the following block with if (!target.isCurrent()) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | if (task.robot_id !== target.client.robotId) { | Branch, loop or handler | Controls the following block with if (task.robot_id !== target.client.robotId) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | view.error(`Task of ${task.robot_id} received for ${target.client.robotId}: not shown`); | Call, signature or argument list | Uses view.error in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.error |
| 33 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | view.result(task); | Call, signature or argument list | Uses view.result in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.result |
| 36 | view.error(null); | Call, signature or argument list | Uses view.error in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.error |
| 37 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 38 | if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "AI task request failed"); | Branch, loop or handler | Controls the following block with if (target.isCurrent()) view.error(err instanceof ApiError ? err.message : "AI task request failed");. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | if (target.isCurrent()) view.pending(false); | Branch, loop or handler | Controls the following block with if (target.isCurrent()) view.pending(false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | export const proposeTask = (target: TaskTarget, view: TaskResultView, intent: string, mode: TaskMode) =&gt; | Assignment / declaration | Sets or initializes state with export const proposeTask = (target: TaskTarget, view: TaskResultView, intent: string, mode: TaskMode) =&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | send(target, view, () =&gt; target.client.propose(intent, mode)); | Call, signature or argument list | Uses send in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | send |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | export const runTask = (target: TaskTarget, view: TaskResultView, taskId: string) =&gt; send(target, view, () =&gt; target.client.run(taskId)); | Assignment / declaration | Sets or initializes state with export const runTask = (target: TaskTarget, view: TaskResultView, taskId: string) =&gt; send(target, view, () =&gt; target.client.run(taskId));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | export const cancelTask = (target: TaskTarget, view: TaskResultView, taskId: string) =&gt; send(target, view, () =&gt; target.client.cancel(taskId)); | Assignment / declaration | Sets or initializes state with export const cancelTask = (target: TaskTarget, view: TaskResultView, taskId: string) =&gt; send(target, view, () =&gt; target.client.cancel(taskId));. | Evaluated when the enclosing implementation reaches it. | Referenced values |

<a id="f-692f9336478372"></a>

#### 10.595 Booster_T2/dashboard/frontend/src/services/telemetrySocket.ts

- Package and format — · typescript · browser / Node.js build. 122 lines.
- Role telemetrySocket — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * WebSocket client for /ws/telemetry with backoff reconnect and liveness.
    3   *
    4   * The server pushes a snapshot at the telemetry rate, which doubles as a
    5   * heartbeat: if nothing arrives for LIVENESS_TIMEOUT_MS the socket is treated
    6   * as dead and reconnected, so a silently broken link is never shown as live.
    7   */
    8  import { SCHEMA_VERSION, type TelemetryMessage } from "@/types/api";
    9  import { backoffDelay } from "@/utils/backoff";
   10  
   11  export const LIVENESS_TIMEOUT_MS = 4000;
   12  
   13  export interface TelemetrySocketHandlers {
   14    onMessage: (msg: TelemetryMessage) => void;
   15    onOpen: () => void;
   16    onClose: (reason: string, attempt: number, retryInMs: number) => void;
   17    onProtocolError: (message: string) => void;
   18  }
   19  
   20  function isTelemetryMessage(value: unknown): value is TelemetryMessage {
   21    if (!value || typeof value !== "object") return false;
   22    const v = value as { type?: unknown; data?: unknown };
   23    return (v.type === "hello" || v.type === "snapshot" || v.type === "logs") && v.data !== undefined;
   24  }
   25  
   26  export class TelemetrySocket {
   27    private ws: WebSocket | null = null;
   28    private attempt = 0;
   29    private retryTimer: ReturnType<typeof setTimeout> | null = null;
   30    private livenessTimer: ReturnType<typeof setInterval> | null = null;
   31    private lastMessageAt = 0;
   32    private stopped = true;
   33  
   34    constructor(
   35      private readonly url: string,
   36      private readonly handlers: TelemetrySocketHandlers,
   37    ) {}
   38  
   39    start(): void {
   40      if (!this.stopped) return;
   41      this.stopped = false;
   42      this.connect();
   43    }
   44  
   45    stop(): void {
   46      this.stopped = true;
   47      this.clearTimers();
   48      this.ws?.close(1000, "client stop");
   49      this.ws = null;
   50    }
   51  
   52    private clearTimers(): void {
   53      if (this.retryTimer) clearTimeout(this.retryTimer);
   54      if (this.livenessTimer) clearInterval(this.livenessTimer);
   55      this.retryTimer = null;
   56      this.livenessTimer = null;
   57    }
   58  
   59    private connect(): void {
   60      if (this.stopped) return;
   61      let ws: WebSocket;
   62      try {
   63        ws = new WebSocket(this.url);
   64      } catch (err) {
   65        this.scheduleReconnect(err instanceof Error ? err.message : "WebSocket construction failed");
   66        return;
   67      }
   68      this.ws = ws;
   69  
   70      ws.onopen = () => {
   71        this.attempt = 0;
   72        this.lastMessageAt = performance.now();
   73        this.livenessTimer = setInterval(() => {
   74          if (performance.now() - this.lastMessageAt > LIVENESS_TIMEOUT_MS) {
   75            ws.close(4000, "liveness timeout");
   76          }
   77        }, 1000);
   78        this.handlers.onOpen();
   79      };
   80  
   81      ws.onmessage = (event: MessageEvent<string>) => {
   82        this.lastMessageAt = performance.now();
   83        let parsed: unknown;
   84        try {
   85          parsed = JSON.parse(event.data);
   86        } catch {
   87          this.handlers.onProtocolError("Received non-JSON telemetry frame");
   88          return;
   89        }
   90        if (!isTelemetryMessage(parsed)) {
   91          this.handlers.onProtocolError("Received unknown telemetry message");
   92          return;
   93        }
   94        if (parsed.type === "hello" && parsed.data.schema_version !== SCHEMA_VERSION) {
   95          this.handlers.onProtocolError(
   96            `Schema mismatch: backend v${parsed.data.schema_version}, frontend v${SCHEMA_VERSION}`,
   97          );
   98        }
   99        this.handlers.onMessage(parsed);
  100      };
  101  
  102      ws.onclose = (event) => {
  103        if (this.ws !== ws) return;
  104        this.ws = null;
  105        const reason =
  106          event.code === 4000 ? "No telemetry received (liveness timeout)" : `Connection closed (${event.code})`;
  107        this.scheduleReconnect(reason);
  108      };
  109  
  110      // onerror is always followed by onclose; reconnect is handled there.
  111      ws.onerror = () => undefined;
  112    }
  113  
  114    private scheduleReconnect(reason: string): void {
  115      this.clearTimers();
  116      if (this.stopped) return;
  117      this.attempt += 1;
  118      const delay = backoffDelay(this.attempt);
  119      this.handlers.onClose(reason, this.attempt, delay);
  120      this.retryTimer = setTimeout(() => this.connect(), delay);
  121    }
  122  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * WebSocket client for /ws/telemetry with backoff reconnect and liveness. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | * The server pushes a snapshot at the telemetry rate, which doubles as a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * heartbeat: if nothing arrives for LIVENESS_TIMEOUT_MS the socket is treated | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * as dead and reconnected, so a silently broken link is never shown as live. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | import { SCHEMA_VERSION, type TelemetryMessage } from "@/types/api"; | Statement / continuation | Contributes import { SCHEMA_VERSION, type TelemetryMessage } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { backoffDelay } from "@/utils/backoff"; | Statement / continuation | Contributes import { backoffDelay } from "@/utils/backoff"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | export const LIVENESS_TIMEOUT_MS = 4000; | Assignment / declaration | Sets or initializes state with export const LIVENESS_TIMEOUT_MS = 4000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | export interface TelemetrySocketHandlers { | Statement / continuation | Contributes export interface TelemetrySocketHandlers { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | onMessage: (msg: TelemetryMessage) =&gt; void; | Call, signature or argument list | Uses onMessage: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onMessage: |
| 15 | onOpen: () =&gt; void; | Call, signature or argument list | Uses onOpen: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onOpen: |
| 16 | onClose: (reason: string, attempt: number, retryInMs: number) =&gt; void; | Call, signature or argument list | Uses onClose: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onClose: |
| 17 | onProtocolError: (message: string) =&gt; void; | Call, signature or argument list | Uses onProtocolError: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onProtocolError: |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | function isTelemetryMessage(value: unknown): value is TelemetryMessage { | Call, signature or argument list | Uses isTelemetryMessage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | isTelemetryMessage |
| 21 | if (!value \|\| typeof value !== "object") return false; | Branch, loop or handler | Controls the following block with if (!value \|\| typeof value !== "object") return false;. | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | const v = value as { type?: unknown; data?: unknown }; | Assignment / declaration | Sets or initializes state with const v = value as { type?: unknown; data?: unknown };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | return (v.type === "hello" \|\| v.type === "snapshot" \|\| v.type === "logs") && v.data !== undefined; | Control transfer | Executes return (v.type === "hello" \|\| v.type === "snapshot" \|\| v.type === "logs") && v.data !== undefined; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | export class TelemetrySocket { | Statement / continuation | Contributes export class TelemetrySocket { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | private ws: WebSocket \| null = null; | Assignment / declaration | Sets or initializes state with private ws: WebSocket \| null = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | private attempt = 0; | Assignment / declaration | Sets or initializes state with private attempt = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | private retryTimer: ReturnType&lt;typeof setTimeout&gt; \| null = null; | Assignment / declaration | Sets or initializes state with private retryTimer: ReturnType&lt;typeof setTimeout&gt; \| null = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | private livenessTimer: ReturnType&lt;typeof setInterval&gt; \| null = null; | Assignment / declaration | Sets or initializes state with private livenessTimer: ReturnType&lt;typeof setInterval&gt; \| null = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | private lastMessageAt = 0; | Assignment / declaration | Sets or initializes state with private lastMessageAt = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | private stopped = true; | Assignment / declaration | Sets or initializes state with private stopped = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | constructor( | Call, signature or argument list | Uses constructor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | constructor |
| 35 | private readonly url: string, | Statement / continuation | Contributes private readonly url: string, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | private readonly handlers: TelemetrySocketHandlers, | Statement / continuation | Contributes private readonly handlers: TelemetrySocketHandlers, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ) {} | Statement / continuation | Contributes ) {} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | start(): void { | Call, signature or argument list | Uses start in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | start |
| 40 | if (!this.stopped) return; | Branch, loop or handler | Controls the following block with if (!this.stopped) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | this.stopped = false; | Assignment / declaration | Sets or initializes state with this.stopped = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | this.connect(); | Call, signature or argument list | Uses this.connect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.connect |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | stop(): void { | Call, signature or argument list | Uses stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop |
| 46 | this.stopped = true; | Assignment / declaration | Sets or initializes state with this.stopped = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | this.clearTimers(); | Call, signature or argument list | Uses this.clearTimers in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.clearTimers |
| 48 | this.ws?.close(1000, "client stop"); | Call, signature or argument list | Uses .close in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .close |
| 49 | this.ws = null; | Assignment / declaration | Sets or initializes state with this.ws = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | private clearTimers(): void { | Call, signature or argument list | Uses clearTimers in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clearTimers |
| 53 | if (this.retryTimer) clearTimeout(this.retryTimer); | Branch, loop or handler | Controls the following block with if (this.retryTimer) clearTimeout(this.retryTimer);. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | if (this.livenessTimer) clearInterval(this.livenessTimer); | Branch, loop or handler | Controls the following block with if (this.livenessTimer) clearInterval(this.livenessTimer);. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | this.retryTimer = null; | Assignment / declaration | Sets or initializes state with this.retryTimer = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | this.livenessTimer = null; | Assignment / declaration | Sets or initializes state with this.livenessTimer = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | private connect(): void { | Call, signature or argument list | Uses connect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | connect |
| 60 | if (this.stopped) return; | Branch, loop or handler | Controls the following block with if (this.stopped) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | let ws: WebSocket; | Statement / continuation | Contributes let ws: WebSocket; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | ws = new WebSocket(this.url); | Assignment / declaration | Sets or initializes state with ws = new WebSocket(this.url);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | } catch (err) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 65 | this.scheduleReconnect(err instanceof Error ? err.message : "WebSocket construction failed"); | Call, signature or argument list | Uses this.scheduleReconnect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.scheduleReconnect |
| 66 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | this.ws = ws; | Assignment / declaration | Sets or initializes state with this.ws = ws;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | ws.onopen = () =&gt; { | Assignment / declaration | Sets or initializes state with ws.onopen = () =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | this.attempt = 0; | Assignment / declaration | Sets or initializes state with this.attempt = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | this.lastMessageAt = performance.now(); | Assignment / declaration | Sets or initializes state with this.lastMessageAt = performance.now();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | this.livenessTimer = setInterval(() =&gt; { | Assignment / declaration | Sets or initializes state with this.livenessTimer = setInterval(() =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | if (performance.now() - this.lastMessageAt &gt; LIVENESS_TIMEOUT_MS) { | Branch, loop or handler | Controls the following block with if (performance.now() - this.lastMessageAt &gt; LIVENESS_TIMEOUT_MS) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 75 | ws.close(4000, "liveness timeout"); | Call, signature or argument list | Uses ws.close in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ws.close |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | }, 1000); | Statement / continuation | Contributes }, 1000); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | this.handlers.onOpen(); | Call, signature or argument list | Uses this.handlers.onOpen in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.handlers.onOpen |
| 79 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | ws.onmessage = (event: MessageEvent&lt;string&gt;) =&gt; { | Assignment / declaration | Sets or initializes state with ws.onmessage = (event: MessageEvent&lt;string&gt;) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | this.lastMessageAt = performance.now(); | Assignment / declaration | Sets or initializes state with this.lastMessageAt = performance.now();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | let parsed: unknown; | Statement / continuation | Contributes let parsed: unknown; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | parsed = JSON.parse(event.data); | Assignment / declaration | Sets or initializes state with parsed = JSON.parse(event.data);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | } catch { | Statement / continuation | Contributes } catch { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | this.handlers.onProtocolError("Received non-JSON telemetry frame"); | Call, signature or argument list | Uses this.handlers.onProtocolError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.handlers.onProtocolError |
| 88 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | if (!isTelemetryMessage(parsed)) { | Branch, loop or handler | Controls the following block with if (!isTelemetryMessage(parsed)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | this.handlers.onProtocolError("Received unknown telemetry message"); | Call, signature or argument list | Uses this.handlers.onProtocolError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.handlers.onProtocolError |
| 92 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | if (parsed.type === "hello" && parsed.data.schema_version !== SCHEMA_VERSION) { | Branch, loop or handler | Controls the following block with if (parsed.type === "hello" && parsed.data.schema_version !== SCHEMA_VERSION) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | this.handlers.onProtocolError( | Call, signature or argument list | Uses this.handlers.onProtocolError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.handlers.onProtocolError |
| 96 | `Schema mismatch: backend v${parsed.data.schema_version}, frontend v${SCHEMA_VERSION}`, | Statement / continuation | Contributes `Schema mismatch: backend v${parsed.data.schema_version}, frontend v${SCHEMA_VERSION}`, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | this.handlers.onMessage(parsed); | Call, signature or argument list | Uses this.handlers.onMessage in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.handlers.onMessage |
| 100 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | ws.onclose = (event) =&gt; { | Assignment / declaration | Sets or initializes state with ws.onclose = (event) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 103 | if (this.ws !== ws) return; | Branch, loop or handler | Controls the following block with if (this.ws !== ws) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | this.ws = null; | Assignment / declaration | Sets or initializes state with this.ws = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | const reason = | Statement / continuation | Contributes const reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | event.code === 4000 ? "No telemetry received (liveness timeout)" : `Connection closed (${event.code})`; | Call, signature or argument list | Uses received in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | received |
| 107 | this.scheduleReconnect(reason); | Call, signature or argument list | Uses this.scheduleReconnect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.scheduleReconnect |
| 108 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | // onerror is always followed by onclose; reconnect is handled there. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | ws.onerror = () =&gt; undefined; | Assignment / declaration | Sets or initializes state with ws.onerror = () =&gt; undefined;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | private scheduleReconnect(reason: string): void { | Call, signature or argument list | Uses scheduleReconnect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | scheduleReconnect |
| 115 | this.clearTimers(); | Call, signature or argument list | Uses this.clearTimers in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.clearTimers |
| 116 | if (this.stopped) return; | Branch, loop or handler | Controls the following block with if (this.stopped) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 117 | this.attempt += 1; | Assignment / declaration | Sets or initializes state with this.attempt += 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 118 | const delay = backoffDelay(this.attempt); | Assignment / declaration | Sets or initializes state with const delay = backoffDelay(this.attempt);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 119 | this.handlers.onClose(reason, this.attempt, delay); | Call, signature or argument list | Uses this.handlers.onClose in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | this.handlers.onClose |
| 120 | this.retryTimer = setTimeout(() =&gt; this.connect(), delay); | Assignment / declaration | Sets or initializes state with this.retryTimer = setTimeout(() =&gt; this.connect(), delay);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-99dcc993bc6672"></a>

#### 10.596 Booster_T2/dashboard/frontend/src/services/teleopRouting.test.ts

- Package and format — · typescript · browser / Node.js build. 97 lines.
- Role teleopRouting.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 14: the frontend teleop client names its robot in every request
    3   * (`/api/robots/{robot_id}/teleop/...`) and never uses the legacy
    4   * `/api/teleop/*` aliases. Requests go through the real apiClient with a
    5   * recording fetch; error bodies are copied from the backend.
    6   */
    7  import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
    8  import { useRobotStore } from "@/stores/robotStore";
    9  import registered from "@/test/fixtures/robots.json";
   10  import type { RobotDescriptor, RobotId } from "@/types/robots";
   11  import { api, ApiError, teleopCommandUrl } from "./apiClient";
   12  
   13  const ROBOTS = registered as RobotDescriptor[];
   14  const [booster, unitree] = [ROBOTS[0]!, ROBOTS[1]!];
   15  
   16  interface Sent {
   17    url: string;
   18    method: string;
   19    body: unknown;
   20  }
   21  let sent: Sent[] = [];
   22  
   23  function recordFetch(status = 200, reply: unknown = { accepted: true }) {
   24    sent = [];
   25    vi.stubGlobal("fetch", (url: string, init?: RequestInit) => {
   26      sent.push({ url, method: init?.method ?? "GET", body: init?.body ? JSON.parse(init.body as string) : undefined });
   27      return Promise.resolve(new Response(JSON.stringify(reply), { status, headers: { "Content-Type": "application/json" } }));
   28    });
   29  }
   30  
   31  afterEach(() => vi.unstubAllGlobals());
   32  
   33  describe("teleop client (Stage 14)", () => {
   34    beforeEach(() => recordFetch());
   35  
   36    it("sends every teleop command to the robot-scoped route of the named robot", async () => {
   37      const t = api.teleop("booster_t2");
   38      await t.cmdVel(0.08, 0, 0.15);
   39      await t.deadman(true);
   40      await t.executeRequest(true);
   41      await t.stop();
   42      expect(sent).toEqual([
   43        { url: "/api/robots/booster_t2/teleop/cmd-vel", method: "POST", body: { vx: 0.08, vy: 0, vyaw: 0.15 } },
   44        { url: "/api/robots/booster_t2/teleop/deadman", method: "POST", body: { held: true } },
   45        { url: "/api/robots/booster_t2/teleop/execute-request", method: "POST", body: { requested: true } },
   46        { url: "/api/robots/booster_t2/teleop/stop", method: "POST", body: undefined },
   47      ]);
   48      expect(sent.some((s) => s.url.startsWith("/api/teleop/"))).toBe(false);
   49    });
   50  
   51    it("refuses 'active' as a command target without sending anything", async () => {
   52      const err = await api.teleop("active" as RobotId).stop().catch((e: unknown) => e);
   53      expect(err).toBeInstanceOf(ApiError);
   54      expect((err as ApiError).code).toBe("EXPLICIT_ROBOT_REQUIRED");
   55      expect((err as ApiError).retryable).toBe(false);
   56      expect(sent).toEqual([]);
   57    });
   58  
   59    it("keeps a request built for one robot on that robot after the selection changes", async () => {
   60      useRobotStore.setState({ robots: ROBOTS, active: booster });
   61      const forBooster = api.teleop(useRobotStore.getState().active!.id);
   62      useRobotStore.setState({ active: unitree });
   63      await forBooster.stop();
   64      expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/teleop/stop"]);
   65      // Future requests are built for the newly selected robot.
   66      await api.teleop(useRobotStore.getState().active!.id).stop();
   67      expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/teleop/stop", "/api/robots/unitree_r1/teleop/stop"]);
   68    });
   69  
   70    it("escapes the robot id into one path segment", () => {
   71      expect(teleopCommandUrl("x/../y" as RobotId, "stop")).toBe("/api/robots/x%2F..%2Fy/teleop/stop");
   72    });
   73  });
   74  
   75  describe("backend refusals keep the common error model", () => {
   76    it("a connecting robot refuses motion: retryable, with the backend's reason", async () => {
   77      const message = "command refused: booster_t2 is CONNECTING; only STOP is accepted";
   78      recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message, robot_id: "booster_t2", retryable: true, details: { reason: "connection", connection_state: "CONNECTING" } } });
   79      const err = (await api.teleop("booster_t2").cmdVel(0.1, 0, 0).catch((e: unknown) => e)) as ApiError;
   80      expect([err.status, err.code, err.message, err.robotId, err.retryable]).toEqual([503, "RUNTIME_UNAVAILABLE", message, "booster_t2", true]);
   81    });
   82  
   83    it("an integration-pending robot refuses teleop with its own id", async () => {
   84      const message = "Unitree R1: teleop integration is pending";
   85      recordFetch(409, { detail: { code: "ROBOT_INTEGRATION_PENDING", message, robot_id: "unitree_r1", retryable: false, details: { capability: "teleop", integration_state: "integration_pending" } } });
   86      const err = (await api.teleop("unitree_r1").stop().catch((e: unknown) => e)) as ApiError;
   87      expect([err.status, err.code, err.message, err.robotId]).toEqual([409, "ROBOT_INTEGRATION_PENDING", message, "unitree_r1"]);
   88    });
   89  
   90    it("a request for a robot that is no longer active is refused, not redirected", async () => {
   91      const message = "cmd_vel refused: the active robot is unitree_r1, but this command path serves booster_t2";
   92      recordFetch(409, { detail: { code: "ROBOT_COMMAND_TARGET_MISMATCH", message, robot_id: "booster_t2", retryable: false, details: null } });
   93      const err = (await api.teleop("booster_t2").cmdVel(0.1, 0, 0).catch((e: unknown) => e)) as ApiError;
   94      expect([err.code, err.robotId]).toEqual(["ROBOT_COMMAND_TARGET_MISMATCH", "booster_t2"]);
   95      expect(sent.map((s) => s.url)).toEqual(["/api/robots/booster_t2/teleop/cmd-vel"]);
   96    });
   97  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 14: the frontend teleop client names its robot in every request | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * (`/api/robots/{robot_id}/teleop/...`) and never uses the legacy | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * `/api/teleop/*` aliases. Requests go through the real apiClient with a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * recording fetch; error bodies are copied from the backend. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import registered from "@/test/fixtures/robots.json"; | Statement / continuation | Contributes import registered from "@/test/fixtures/robots.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import type { RobotDescriptor, RobotId } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotDescriptor, RobotId } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import { api, ApiError, teleopCommandUrl } from "./apiClient"; | Statement / continuation | Contributes import { api, ApiError, teleopCommandUrl } from "./apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const ROBOTS = registered as RobotDescriptor[]; | Assignment / declaration | Sets or initializes state with const ROBOTS = registered as RobotDescriptor[];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | const [booster, unitree] = [ROBOTS[0]!, ROBOTS[1]!]; | Assignment / declaration | Sets or initializes state with const [booster, unitree] = [ROBOTS[0]!, ROBOTS[1]!];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | interface Sent { | Type, namespace or function declaration | Introduces interface Sent {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 | url: string; | Statement / continuation | Contributes url: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | method: string; | Statement / continuation | Contributes method: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | body: unknown; | Statement / continuation | Contributes body: unknown; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | let sent: Sent[] = []; | Assignment / declaration | Sets or initializes state with let sent: Sent[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | function recordFetch(status = 200, reply: unknown = { accepted: true }) { | Assignment / declaration | Sets or initializes state with function recordFetch(status = 200, reply: unknown = { accepted: true }) {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | sent = []; | Assignment / declaration | Sets or initializes state with sent = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | vi.stubGlobal("fetch", (url: string, init?: RequestInit) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 26 | sent.push({ url, method: init?.method ?? "GET", body: init?.body ? JSON.parse(init.body as string) : undefined }); | Call, signature or argument list | Uses sent.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sent.push |
| 27 | return Promise.resolve(new Response(JSON.stringify(reply), { status, headers: { "Content-Type": "application/json" } })); | Control transfer | Executes return Promise.resolve(new Response(JSON.stringify(reply), { status, headers: { "Content-Type": "application/json" } })); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | afterEach(() =&gt; vi.unstubAllGlobals()); | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | describe("teleop client (Stage 14)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 34 | beforeEach(() =&gt; recordFetch()); | Call, signature or argument list | Uses beforeEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | beforeEach |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | it("sends every teleop command to the robot-scoped route of the named robot", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 37 | const t = api.teleop("booster_t2"); | Assignment / declaration | Sets or initializes state with const t = api.teleop("booster_t2");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | await t.cmdVel(0.08, 0, 0.15); | Call, signature or argument list | Uses t.cmdVel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | t.cmdVel |
| 39 | await t.deadman(true); | Call, signature or argument list | Uses t.deadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | t.deadman |
| 40 | await t.executeRequest(true); | Call, signature or argument list | Uses t.executeRequest in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | t.executeRequest |
| 41 | await t.stop(); | Call, signature or argument list | Uses t.stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | t.stop |
| 42 | expect(sent).toEqual([ | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 43 | { url: "/api/robots/booster_t2/teleop/cmd-vel", method: "POST", body: { vx: 0.08, vy: 0, vyaw: 0.15 } }, | Statement / continuation | Contributes { url: "/api/robots/booster_t2/teleop/cmd-vel", method: "POST", body: { vx: 0.08, vy: 0, vyaw: 0.15 } }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | { url: "/api/robots/booster_t2/teleop/deadman", method: "POST", body: { held: true } }, | Statement / continuation | Contributes { url: "/api/robots/booster_t2/teleop/deadman", method: "POST", body: { held: true } }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | { url: "/api/robots/booster_t2/teleop/execute-request", method: "POST", body: { requested: true } }, | Statement / continuation | Contributes { url: "/api/robots/booster_t2/teleop/execute-request", method: "POST", body: { requested: true } }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | { url: "/api/robots/booster_t2/teleop/stop", method: "POST", body: undefined }, | Statement / continuation | Contributes { url: "/api/robots/booster_t2/teleop/stop", method: "POST", body: undefined }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | ]); | Statement / continuation | Contributes ]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | expect(sent.some((s) =&gt; s.url.startsWith("/api/teleop/"))).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 49 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | it("refuses 'active' as a command target without sending anything", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 52 | const err = await api.teleop("active" as RobotId).stop().catch((e: unknown) =&gt; e); | Assignment / declaration | Sets or initializes state with const err = await api.teleop("active" as RobotId).stop().catch((e: unknown) =&gt; e);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | expect(err).toBeInstanceOf(ApiError); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 54 | expect((err as ApiError).code).toBe("EXPLICIT_ROBOT_REQUIRED"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 55 | expect((err as ApiError).retryable).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 56 | expect(sent).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 57 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | it("keeps a request built for one robot on that robot after the selection changes", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 60 | useRobotStore.setState({ robots: ROBOTS, active: booster }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 61 | const forBooster = api.teleop(useRobotStore.getState().active!.id); | Assignment / declaration | Sets or initializes state with const forBooster = api.teleop(useRobotStore.getState().active!.id);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | useRobotStore.setState({ active: unitree }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 63 | await forBooster.stop(); | Call, signature or argument list | Uses forBooster.stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | forBooster.stop |
| 64 | expect(sent.map((s) =&gt; s.url)).toEqual(["/api/robots/booster_t2/teleop/stop"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 65 | // Future requests are built for the newly selected robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | await api.teleop(useRobotStore.getState().active!.id).stop(); | Call, signature or argument list | Uses api.teleop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.teleop |
| 67 | expect(sent.map((s) =&gt; s.url)).toEqual(["/api/robots/booster_t2/teleop/stop", "/api/robots/unitree_r1/teleop/stop"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 68 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | it("escapes the robot id into one path segment", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 71 | expect(teleopCommandUrl("x/../y" as RobotId, "stop")).toBe("/api/robots/x%2F..%2Fy/teleop/stop"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 72 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | describe("backend refusals keep the common error model", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 76 | it("a connecting robot refuses motion: retryable, with the backend's reason", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 77 | const message = "command refused: booster_t2 is CONNECTING; only STOP is accepted"; | Assignment / declaration | Sets or initializes state with const message = "command refused: booster_t2 is CONNECTING; only STOP is accepted";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | recordFetch(503, { detail: { code: "RUNTIME_UNAVAILABLE", message, robot_id: "booster_t2", retryable: true, details: { reason: "connection", connection_state: "CONNECTING" } } }); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 79 | const err = (await api.teleop("booster_t2").cmdVel(0.1, 0, 0).catch((e: unknown) =&gt; e)) as ApiError; | Assignment / declaration | Sets or initializes state with const err = (await api.teleop("booster_t2").cmdVel(0.1, 0, 0).catch((e: unknown) =&gt; e)) as ApiError;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | expect([err.status, err.code, err.message, err.robotId, err.retryable]).toEqual([503, "RUNTIME_UNAVAILABLE", message, "booster_t2", true]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 81 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | it("an integration-pending robot refuses teleop with its own id", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 84 | const message = "Unitree R1: teleop integration is pending"; | Assignment / declaration | Sets or initializes state with const message = "Unitree R1: teleop integration is pending";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | recordFetch(409, { detail: { code: "ROBOT_INTEGRATION_PENDING", message, robot_id: "unitree_r1", retryable: false, details: { capability: "teleop", integration_state: "integration_pending" } } }); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 86 | const err = (await api.teleop("unitree_r1").stop().catch((e: unknown) =&gt; e)) as ApiError; | Assignment / declaration | Sets or initializes state with const err = (await api.teleop("unitree_r1").stop().catch((e: unknown) =&gt; e)) as ApiError;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | expect([err.status, err.code, err.message, err.robotId]).toEqual([409, "ROBOT_INTEGRATION_PENDING", message, "unitree_r1"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 88 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | it("a request for a robot that is no longer active is refused, not redirected", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 91 | const message = "cmd_vel refused: the active robot is unitree_r1, but this command path serves booster_t2"; | Assignment / declaration | Sets or initializes state with const message = "cmd_vel refused: the active robot is unitree_r1, but this command path serves booster_t2";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | recordFetch(409, { detail: { code: "ROBOT_COMMAND_TARGET_MISMATCH", message, robot_id: "booster_t2", retryable: false, details: null } }); | Call, signature or argument list | Uses recordFetch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | recordFetch |
| 93 | const err = (await api.teleop("booster_t2").cmdVel(0.1, 0, 0).catch((e: unknown) =&gt; e)) as ApiError; | Assignment / declaration | Sets or initializes state with const err = (await api.teleop("booster_t2").cmdVel(0.1, 0, 0).catch((e: unknown) =&gt; e)) as ApiError;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | expect([err.code, err.robotId]).toEqual(["ROBOT_COMMAND_TARGET_MISMATCH", "booster_t2"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 95 | expect(sent.map((s) =&gt; s.url)).toEqual(["/api/robots/booster_t2/teleop/cmd-vel"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 96 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-40087b4d248d5f"></a>

#### 10.597 Booster_T2/dashboard/frontend/src/stores/aiStore.ts

- Package and format — · typescript · browser / Node.js build. 12 lines.
- Role aiStore — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * The active robot's AI context, tasks and conversation (Stage 28). Robot-scoped:
    3   * a robot switch drops them, so one robot's tasks or context are never shown for
    4   * another (the tasks stay with their robot on the backend).
    5   */
    6  import type { AiState } from "@/types/ai";
    7  import type { AiContext, TaskList } from "@/types/aiTasks";
    8  import { createRobotScopedStore } from "./robotScopedStore";
    9  
   10  export const useAiContextStore = createRobotScopedStore<AiContext>();
   11  export const useAiTasksStore = createRobotScopedStore<TaskList>();
   12  export const useAiConversationStore = createRobotScopedStore<AiState>();
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * The active robot's AI context, tasks and conversation (Stage 28). Robot-scoped: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * a robot switch drops them, so one robot's tasks or context are never shown for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * another (the tasks stay with their robot on the backend). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import type { AiState } from "@/types/ai"; | Statement / continuation | Contributes import type { AiState } from "@/types/ai"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { AiContext, TaskList } from "@/types/aiTasks"; | Statement / continuation | Contributes import type { AiContext, TaskList } from "@/types/aiTasks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { createRobotScopedStore } from "./robotScopedStore"; | Statement / continuation | Contributes import { createRobotScopedStore } from "./robotScopedStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | export const useAiContextStore = createRobotScopedStore&lt;AiContext&gt;(); | Assignment / declaration | Sets or initializes state with export const useAiContextStore = createRobotScopedStore&lt;AiContext&gt;();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | export const useAiTasksStore = createRobotScopedStore&lt;TaskList&gt;(); | Assignment / declaration | Sets or initializes state with export const useAiTasksStore = createRobotScopedStore&lt;TaskList&gt;();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | export const useAiConversationStore = createRobotScopedStore&lt;AiState&gt;(); | Assignment / declaration | Sets or initializes state with export const useAiConversationStore = createRobotScopedStore&lt;AiState&gt;();. | Evaluated when the enclosing implementation reaches it. | Referenced values |

<a id="f-6163ff88a7b06c"></a>

#### 10.598 Booster_T2/dashboard/frontend/src/stores/audioStore.ts

- Package and format — · typescript · browser / Node.js build. 8 lines.
- Role audioStore — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * The active robot's microphone status (`GET /api/robots/{robot_id}/audio`).
    3   * Reset on every robot switch, so one robot's level is never shown for another.
    4   */
    5  import type { AudioStatus } from "@/types/audio";
    6  import { createRobotScopedStore } from "./robotScopedStore";
    7  
    8  export const useAudioStore = createRobotScopedStore<AudioStatus>();
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * The active robot's microphone status (`GET /api/robots/{robot_id}/audio`). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Reset on every robot switch, so one robot's level is never shown for another. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import type { AudioStatus } from "@/types/audio"; | Statement / continuation | Contributes import type { AudioStatus } from "@/types/audio"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { createRobotScopedStore } from "./robotScopedStore"; | Statement / continuation | Contributes import { createRobotScopedStore } from "./robotScopedStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export const useAudioStore = createRobotScopedStore&lt;AudioStatus&gt;(); | Assignment / declaration | Sets or initializes state with export const useAudioStore = createRobotScopedStore&lt;AudioStatus&gt;();. | Evaluated when the enclosing implementation reaches it. | Referenced values |

<a id="f-c773dab2576c9a"></a>

#### 10.599 Booster_T2/dashboard/frontend/src/stores/cameraStore.ts

- Package and format — · typescript · browser / Node.js build. 8 lines.
- Role cameraStore — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * The active robot's camera stream list (Teleop camera panels), from
    3   * `GET /api/robots/{robot_id}/cameras`. Reset on every robot switch.
    4   */
    5  import type { CameraList } from "@/types/cameras";
    6  import { createRobotScopedStore } from "./robotScopedStore";
    7  
    8  export const useCameraStore = createRobotScopedStore<CameraList>();
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * The active robot's camera stream list (Teleop camera panels), from | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * `GET /api/robots/{robot_id}/cameras`. Reset on every robot switch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import type { CameraList } from "@/types/cameras"; | Statement / continuation | Contributes import type { CameraList } from "@/types/cameras"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { createRobotScopedStore } from "./robotScopedStore"; | Statement / continuation | Contributes import { createRobotScopedStore } from "./robotScopedStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export const useCameraStore = createRobotScopedStore&lt;CameraList&gt;(); | Assignment / declaration | Sets or initializes state with export const useCameraStore = createRobotScopedStore&lt;CameraList&gt;();. | Evaluated when the enclosing implementation reaches it. | Referenced values |

<a id="f-9d96b63eb041cb"></a>

#### 10.600 Booster_T2/dashboard/frontend/src/stores/configStore.ts

- Package and format — · typescript · browser / Node.js build. 32 lines.
- Role configStore — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Settings page state (Stage 31): the configuration schema, unsaved edits and
    3   * the last result. Global (not robot-scoped): robot sections are labelled with
    4   * their robot; the active selection changes nothing here.
    5   */
    6  import { create } from "zustand";
    7  import type { ConfigChangeResult, ConfigImportPreview, ConfigValue, ConfigView, RejectedValue } from "@/types/config";
    8  
    9  export interface ConfigState {
   10    view: ConfigView | null;
   11    error: string | null;
   12    drafts: Record<string, ConfigValue>;
   13    result: ConfigChangeResult | null;
   14    rejected: RejectedValue[];
   15    saving: boolean;
   16    /** Stage 32: the import being previewed (its text is kept until applied or discarded). */
   17    importText: string | null;
   18    importName: string | null;
   19    preview: ConfigImportPreview | null;
   20  }
   21  
   22  export const useConfigStore = create<ConfigState>()(() => ({
   23    view: null,
   24    error: null,
   25    drafts: {},
   26    result: null,
   27    rejected: [],
   28    saving: false,
   29    importText: null,
   30    importName: null,
   31    preview: null,
   32  }));
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Settings page state (Stage 31): the configuration schema, unsaved edits and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * the last result. Global (not robot-scoped): robot sections are labelled with | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * their robot; the active selection changes nothing here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { create } from "zustand"; | Statement / continuation | Contributes import { create } from "zustand"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { ConfigChangeResult, ConfigImportPreview, ConfigValue, ConfigView, RejectedValue } from "@/types/config"; | Statement / continuation | Contributes import type { ConfigChangeResult, ConfigImportPreview, ConfigValue, ConfigView, RejectedValue } from "@/types/config"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | export interface ConfigState { | Statement / continuation | Contributes export interface ConfigState { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | view: ConfigView \| null; | Statement / continuation | Contributes view: ConfigView \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | error: string \| null; | Statement / continuation | Contributes error: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | drafts: Record&lt;string, ConfigValue&gt;; | Statement / continuation | Contributes drafts: Record&lt;string, ConfigValue&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | result: ConfigChangeResult \| null; | Statement / continuation | Contributes result: ConfigChangeResult \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | rejected: RejectedValue[]; | Statement / continuation | Contributes rejected: RejectedValue[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | saving: boolean; | Statement / continuation | Contributes saving: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | /** Stage 32: the import being previewed (its text is kept until applied or discarded). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | importText: string \| null; | Statement / continuation | Contributes importText: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | importName: string \| null; | Statement / continuation | Contributes importName: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | preview: ConfigImportPreview \| null; | Statement / continuation | Contributes preview: ConfigImportPreview \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | export const useConfigStore = create&lt;ConfigState&gt;()(() =&gt; ({ | Assignment / declaration | Sets or initializes state with export const useConfigStore = create&lt;ConfigState&gt;()(() =&gt; ({. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | view: null, | Statement / continuation | Contributes view: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | error: null, | Statement / continuation | Contributes error: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | drafts: {}, | Statement / continuation | Contributes drafts: {}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | result: null, | Statement / continuation | Contributes result: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | rejected: [], | Statement / continuation | Contributes rejected: [], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | saving: false, | Statement / continuation | Contributes saving: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | importText: null, | Statement / continuation | Contributes importText: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | importName: null, | Statement / continuation | Contributes importName: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | preview: null, | Statement / continuation | Contributes preview: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | })); | Statement / continuation | Contributes })); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-71347914e7484d"></a>

#### 10.601 Booster_T2/dashboard/frontend/src/stores/facesStore.ts

- Package and format — · typescript · browser / Node.js build. 14 lines.
- Role facesStore — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Known people of face recognition (`GET /api/faces`). Dashboard data, the same
    3   * for every robot, so it is not reset on a robot switch.
    4   */
    5  import { create } from "zustand";
    6  import type { KnownPeople } from "@/types/faces";
    7  
    8  export interface FacesState {
    9    data: KnownPeople | null;
   10    /** Why the last read failed, null otherwise (the last data stays). */
   11    error: string | null;
   12  }
   13  
   14  export const useFacesStore = create<FacesState>()(() => ({ data: null, error: null }));
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Known people of face recognition (`GET /api/faces`). Dashboard data, the same | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * for every robot, so it is not reset on a robot switch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import { create } from "zustand"; | Statement / continuation | Contributes import { create } from "zustand"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import type { KnownPeople } from "@/types/faces"; | Statement / continuation | Contributes import type { KnownPeople } from "@/types/faces"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export interface FacesState { | Statement / continuation | Contributes export interface FacesState { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | data: KnownPeople \| null; | Statement / continuation | Contributes data: KnownPeople \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | /** Why the last read failed, null otherwise (the last data stays). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | error: string \| null; | Statement / continuation | Contributes error: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | export const useFacesStore = create&lt;FacesState&gt;()(() =&gt; ({ data: null, error: null })); | Assignment / declaration | Sets or initializes state with export const useFacesStore = create&lt;FacesState&gt;()(() =&gt; ({ data: null, error: null }));. | Evaluated when the enclosing implementation reaches it. | Referenced values |

<a id="f-51d74e41e524a0"></a>

#### 10.602 Booster_T2/dashboard/frontend/src/stores/healthStore.test.ts

- Package and format — · typescript · browser / Node.js build. 113 lines.
- Role healthStore.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 11 health store: one shared source for backend + robot health.
    3   * Fixture health_mock.json is the backend's real /api/health body (mock mode).
    4   */
    5  import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
    6  import healthJson from "@/test/fixtures/health_mock.json";
    7  import registered from "@/test/fixtures/robots.json";
    8  import type { HealthResponse } from "@/types/api";
    9  import type { RobotDescriptor } from "@/types/robots";
   10  import { HEALTH_STALE_MS, healthStaleReason, robotHealth, startHealthPolling, useHealthStore } from "./healthStore";
   11  import { useRobotStore } from "./robotStore";
   12  
   13  const HEALTH = healthJson as HealthResponse;
   14  const ROBOTS = registered as RobotDescriptor[];
   15  
   16  let calls: string[] = [];
   17  let body: unknown = HEALTH;
   18  let status = 200;
   19  let gate: Promise<void> | null = null;
   20  
   21  function serve() {
   22    vi.stubGlobal("fetch", async (url: string) => {
   23      calls.push(url);
   24      if (gate) await gate;
   25      if (url === "/api/robots") return new Response(JSON.stringify(ROBOTS), { status: 200 });
   26      if (url === "/api/robots/active") return new Response(JSON.stringify({ robot: ROBOTS[1] }), { status: 200 });
   27      return new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });
   28    });
   29  }
   30  
   31  describe("health store", () => {
   32    beforeEach(() => {
   33      calls = [];
   34      body = HEALTH;
   35      status = 200;
   36      gate = null;
   37      useHealthStore.setState({ health: null, receivedAt: null, error: null });
   38      useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready", error: null, pending: null, selectError: null });
   39      serve();
   40    });
   41    afterEach(() => {
   42      vi.unstubAllGlobals();
   43      vi.useRealTimers();
   44    });
   45  
   46    it("reads /api/health into the one shared store", async () => {
   47      await useHealthStore.getState().refresh();
   48      const { health, receivedAt, error } = useHealthStore.getState();
   49      expect(calls).toEqual(["/api/health"]);
   50      expect(health?.active_robot_id).toBe("booster_t2");
   51      expect(receivedAt).not.toBeNull();
   52      expect(error).toBeNull();
   53    });
   54  
   55    it("keeps the last good health on an error and reports it", async () => {
   56      await useHealthStore.getState().refresh();
   57      body = { detail: { code: "HTTP_ERROR", message: "backend sad", robot_id: null, retryable: true, details: null } };
   58      status = 500;
   59      await useHealthStore.getState().refresh();
   60      const state = useHealthStore.getState();
   61      expect(state.health?.robots).toHaveLength(2);
   62      expect(state.error).toBe("backend sad");
   63    });
   64  
   65    it("never overlaps requests", async () => {
   66      let open!: () => void;
   67      gate = new Promise((resolve) => (open = resolve));
   68      const first = useHealthStore.getState().refresh();
   69      const second = useHealthStore.getState().refresh();
   70      expect(second).toBe(first);
   71      open();
   72      await first;
   73      expect(calls).toEqual(["/api/health"]);
   74    });
   75  
   76    it("polls from one timer and stops", async () => {
   77      vi.useFakeTimers();
   78      const stop = startHealthPolling(1000);
   79      await vi.advanceTimersByTimeAsync(3000);
   80      stop();
   81      const count = calls.length;
   82      await vi.advanceTimersByTimeAsync(3000);
   83      expect(count).toBeGreaterThanOrEqual(3);
   84      expect(calls.length).toBe(count);
   85    });
   86  
   87    it("reloads the robot store when the backend reports another active robot (G21)", async () => {
   88      body = { ...HEALTH, active_robot_id: "unitree_r1" };
   89      await useHealthStore.getState().refresh();
   90      await vi.waitFor(() => expect(useRobotStore.getState().active?.id).toBe("unitree_r1"));
   91      expect(calls).toContain("/api/robots/active");
   92    });
   93  
   94    it("does not reconcile while a selection is in flight", async () => {
   95      useRobotStore.setState({ pending: "booster_t2" });
   96      body = { ...HEALTH, active_robot_id: "unitree_r1" };
   97      await useHealthStore.getState().refresh();
   98      expect(calls).toEqual(["/api/health"]);
   99    });
  100  
  101    it("finds a robot's health without mixing robots", () => {
  102      expect(robotHealth(HEALTH, "unitree_r1")?.status).toBe("OFFLINE"); // Stage 19: available, runtime not loaded here
  103      expect(robotHealth(HEALTH, "booster_t2")?.status).toBe("CONNECTED");
  104      expect(robotHealth(HEALTH, undefined)).toBeNull();
  105      expect(robotHealth(null, "booster_t2")).toBeNull();
  106    });
  107  
  108    it("marks old or missing health as not current", () => {
  109      expect(healthStaleReason(null, 0, null)).toBe("No status received yet");
  110      expect(healthStaleReason(1000, 1000 + HEALTH_STALE_MS - 1, null)).toBeNull();
  111      expect(healthStaleReason(1000, 1000 + HEALTH_STALE_MS + 1, "Backend unreachable")).toBe("Status delayed: Backend unreachable");
  112    });
  113  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 11 health store: one shared source for backend + robot health. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Fixture health_mock.json is the backend's real /api/health body (mock mode). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; | Statement / continuation | Contributes import { afterEach, beforeEach, describe, expect, it, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import healthJson from "@/test/fixtures/health_mock.json"; | Statement / continuation | Contributes import healthJson from "@/test/fixtures/health_mock.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import registered from "@/test/fixtures/robots.json"; | Statement / continuation | Contributes import registered from "@/test/fixtures/robots.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { HealthResponse } from "@/types/api"; | Statement / continuation | Contributes import type { HealthResponse } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { RobotDescriptor } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotDescriptor } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { HEALTH_STALE_MS, healthStaleReason, robotHealth, startHealthPolling, useHealthStore } from "./healthStore"; | Statement / continuation | Contributes import { HEALTH_STALE_MS, healthStaleReason, robotHealth, startHealthPolling, useHealthStore } from "./healthStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import { useRobotStore } from "./robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "./robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const HEALTH = healthJson as HealthResponse; | Assignment / declaration | Sets or initializes state with const HEALTH = healthJson as HealthResponse;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | const ROBOTS = registered as RobotDescriptor[]; | Assignment / declaration | Sets or initializes state with const ROBOTS = registered as RobotDescriptor[];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | let calls: string[] = []; | Assignment / declaration | Sets or initializes state with let calls: string[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | let body: unknown = HEALTH; | Assignment / declaration | Sets or initializes state with let body: unknown = HEALTH;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | let status = 200; | Assignment / declaration | Sets or initializes state with let status = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | let gate: Promise&lt;void&gt; \| null = null; | Assignment / declaration | Sets or initializes state with let gate: Promise&lt;void&gt; \| null = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | function serve() { | Call, signature or argument list | Uses serve in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | serve |
| 22 | vi.stubGlobal("fetch", async (url: string) =&gt; { | Call, signature or argument list | Uses vi.stubGlobal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.stubGlobal |
| 23 | calls.push(url); | Call, signature or argument list | Uses calls.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | calls.push |
| 24 | if (gate) await gate; | Branch, loop or handler | Controls the following block with if (gate) await gate;. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | if (url === "/api/robots") return new Response(JSON.stringify(ROBOTS), { status: 200 }); | Branch, loop or handler | Controls the following block with if (url === "/api/robots") return new Response(JSON.stringify(ROBOTS), { status: 200 });. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | if (url === "/api/robots/active") return new Response(JSON.stringify({ robot: ROBOTS[1] }), { status: 200 }); | Branch, loop or handler | Controls the following block with if (url === "/api/robots/active") return new Response(JSON.stringify({ robot: ROBOTS[1] }), { status: 200 });. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | return new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } }); | Control transfer | Executes return new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } }); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | describe("health store", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 32 | beforeEach(() =&gt; { | Call, signature or argument list | Uses beforeEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | beforeEach |
| 33 | calls = []; | Assignment / declaration | Sets or initializes state with calls = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | body = HEALTH; | Assignment / declaration | Sets or initializes state with body = HEALTH;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | status = 200; | Assignment / declaration | Sets or initializes state with status = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | gate = null; | Assignment / declaration | Sets or initializes state with gate = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | useHealthStore.setState({ health: null, receivedAt: null, error: null }); | Call, signature or argument list | Uses useHealthStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useHealthStore.setState |
| 38 | useRobotStore.setState({ robots: ROBOTS, active: ROBOTS[0]!, status: "ready", error: null, pending: null, selectError: null }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 39 | serve(); | Call, signature or argument list | Uses serve in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | serve |
| 40 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | afterEach(() =&gt; { | Call, signature or argument list | Uses afterEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | afterEach |
| 42 | vi.unstubAllGlobals(); | Call, signature or argument list | Uses vi.unstubAllGlobals in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.unstubAllGlobals |
| 43 | vi.useRealTimers(); | Call, signature or argument list | Uses vi.useRealTimers in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.useRealTimers |
| 44 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | it("reads /api/health into the one shared store", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 47 | await useHealthStore.getState().refresh(); | Call, signature or argument list | Uses useHealthStore.getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useHealthStore.getState |
| 48 | const { health, receivedAt, error } = useHealthStore.getState(); | Assignment / declaration | Sets or initializes state with const { health, receivedAt, error } = useHealthStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | expect(calls).toEqual(["/api/health"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 50 | expect(health?.active_robot_id).toBe("booster_t2"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 51 | expect(receivedAt).not.toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 52 | expect(error).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 53 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | it("keeps the last good health on an error and reports it", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 56 | await useHealthStore.getState().refresh(); | Call, signature or argument list | Uses useHealthStore.getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useHealthStore.getState |
| 57 | body = { detail: { code: "HTTP_ERROR", message: "backend sad", robot_id: null, retryable: true, details: null } }; | Assignment / declaration | Sets or initializes state with body = { detail: { code: "HTTP_ERROR", message: "backend sad", robot_id: null, retryable: true, details: null } };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | status = 500; | Assignment / declaration | Sets or initializes state with status = 500;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | await useHealthStore.getState().refresh(); | Call, signature or argument list | Uses useHealthStore.getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useHealthStore.getState |
| 60 | const state = useHealthStore.getState(); | Assignment / declaration | Sets or initializes state with const state = useHealthStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | expect(state.health?.robots).toHaveLength(2); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 62 | expect(state.error).toBe("backend sad"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 63 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | it("never overlaps requests", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 66 | let open!: () =&gt; void; | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 67 | gate = new Promise((resolve) =&gt; (open = resolve)); | Assignment / declaration | Sets or initializes state with gate = new Promise((resolve) =&gt; (open = resolve));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | const first = useHealthStore.getState().refresh(); | Assignment / declaration | Sets or initializes state with const first = useHealthStore.getState().refresh();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | const second = useHealthStore.getState().refresh(); | Assignment / declaration | Sets or initializes state with const second = useHealthStore.getState().refresh();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | expect(second).toBe(first); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 71 | open(); | Call, signature or argument list | Uses open in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | open |
| 72 | await first; | Statement / continuation | Contributes await first; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | expect(calls).toEqual(["/api/health"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 74 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | it("polls from one timer and stops", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 77 | vi.useFakeTimers(); | Call, signature or argument list | Uses vi.useFakeTimers in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.useFakeTimers |
| 78 | const stop = startHealthPolling(1000); | Assignment / declaration | Sets or initializes state with const stop = startHealthPolling(1000);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | await vi.advanceTimersByTimeAsync(3000); | Call, signature or argument list | Uses vi.advanceTimersByTimeAsync in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.advanceTimersByTimeAsync |
| 80 | stop(); | Call, signature or argument list | Uses stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop |
| 81 | const count = calls.length; | Assignment / declaration | Sets or initializes state with const count = calls.length;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | await vi.advanceTimersByTimeAsync(3000); | Call, signature or argument list | Uses vi.advanceTimersByTimeAsync in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.advanceTimersByTimeAsync |
| 83 | expect(count).toBeGreaterThanOrEqual(3); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 84 | expect(calls.length).toBe(count); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 85 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | it("reloads the robot store when the backend reports another active robot (G21)", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 88 | body = { ...HEALTH, active_robot_id: "unitree_r1" }; | Assignment / declaration | Sets or initializes state with body = { ...HEALTH, active_robot_id: "unitree_r1" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | await useHealthStore.getState().refresh(); | Call, signature or argument list | Uses useHealthStore.getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useHealthStore.getState |
| 90 | await vi.waitFor(() =&gt; expect(useRobotStore.getState().active?.id).toBe("unitree_r1")); | Call, signature or argument list | Uses vi.waitFor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.waitFor |
| 91 | expect(calls).toContain("/api/robots/active"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 92 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | it("does not reconcile while a selection is in flight", async () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 95 | useRobotStore.setState({ pending: "booster_t2" }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 96 | body = { ...HEALTH, active_robot_id: "unitree_r1" }; | Assignment / declaration | Sets or initializes state with body = { ...HEALTH, active_robot_id: "unitree_r1" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | await useHealthStore.getState().refresh(); | Call, signature or argument list | Uses useHealthStore.getState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useHealthStore.getState |
| 98 | expect(calls).toEqual(["/api/health"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 99 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | it("finds a robot's health without mixing robots", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 102 | expect(robotHealth(HEALTH, "unitree_r1")?.status).toBe("OFFLINE"); // Stage 19: available, runtime not loaded here | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 103 | expect(robotHealth(HEALTH, "booster_t2")?.status).toBe("CONNECTED"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 104 | expect(robotHealth(HEALTH, undefined)).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 105 | expect(robotHealth(null, "booster_t2")).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 106 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | it("marks old or missing health as not current", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 109 | expect(healthStaleReason(null, 0, null)).toBe("No status received yet"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 110 | expect(healthStaleReason(1000, 1000 + HEALTH_STALE_MS - 1, null)).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 111 | expect(healthStaleReason(1000, 1000 + HEALTH_STALE_MS + 1, "Backend unreachable")).toBe("Status delayed: Backend unreachable"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 112 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

