# Source atlas · Part 67

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_066.md) · [Next part](part_068.md)

<a id="f-8fb18001b06c24"></a>

#### 10.693 Booster_T2/dashboard/frontend/src/types/manipulation.ts

- Package and format — · typescript · browser / Node.js build. 125 lines.
- Role manipulation — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Robot-neutral manipulation (Stage 27): `GET /api/robots/{robot_id}/manipulation`
    3   * and `POST .../manipulation/request` (explicit robot only). Mirror of
    4   * dashboard/backend/app/models/manipulation.py. The dashboard has no arm
    5   * controller, IK or grasp planner: it requests the robot's own high-level actions.
    6   */
    7  import type { CapabilityState } from "./api";
    8  import type { MotionExecution, MotionMode, MotionRequestRecord } from "./motions";
    9  import type { Pose } from "./navigation";
   10  import type { BoundingBox } from "./perception";
   11  import type { RobotId } from "./robots";
   12  import type { JointReading, SensorGroup, SensorState } from "./sensors";
   13  
   14  export type ManipulationCapability = "available" | "test_later" | "integration_pending" | "unavailable" | "unsupported";
   15  export type Side = "left" | "right" | "single";
   16  export type Effector = "arm" | "gripper" | "dexterous_hand" | "hand";
   17  export type ActionKind =
   18    | "open"
   19    | "close"
   20    | "grasp"
   21    | "release"
   22    | "reach_preset"
   23    | "carry_posture"
   24    | "arm_preset"
   25    | "cartesian"
   26    | "custom"
   27    | "stop"
   28    | "other";
   29  
   30  export interface ArmValues {
   31    side: Side | null;
   32    /** Joints as the robot names them; any count. */
   33    joints: JointReading[];
   34    end_effector: Pose | null;
   35  }
   36  
   37  export interface HandValues {
   38    side: Side | null;
   39    kind: Effector;
   40    /** 0 = open, 1 = closed. */
   41    closure: number | null;
   42    holding: boolean | null;
   43    action: string | null;
   44  }
   45  
   46  export interface ActivityValues {
   47    action: string | null;
   48    holding: boolean | null;
   49    detail: string;
   50  }
   51  
   52  export interface ObjectTarget {
   53    id: string;
   54    label: string;
   55    source: string;
   56    confidence: number | null;
   57    pose: Pose | null;
   58    bbox: BoundingBox | null;
   59    timestamp: number | null;
   60  }
   61  
   62  export type ManipulationSection<V> = Omit<SensorGroup<V>, "key"> & { key: string; side: Side | null };
   63  
   64  export interface ManipulationAction {
   65    id: string;
   66    label: string;
   67    kind: ActionKind;
   68    effector: Effector;
   69    side: Side | null;
   70    group: string;
   71    description: string;
   72    availability: CapabilityState;
   73    availability_detail: string;
   74    /** Modes it may be requested in now; empty = shown, not requestable. */
   75    modes: MotionMode[];
   76    mode_detail: string | null;
   77    param: string | null;
   78    requirement: string | null;
   79    hazard: string | null;
   80    protected: boolean;
   81    extensions: Record<string, unknown>;
   82  }
   83  
   84  export interface ManipulationCommand {
   85    supported: boolean;
   86    modes: MotionMode[];
   87    detail: string;
   88  }
   89  
   90  export interface PerceptionDependency {
   91    state: SensorState;
   92    available: boolean;
   93    source: string | null;
   94    reason: string;
   95  }
   96  
   97  export interface ManipulationIssue {
   98    code: string;
   99    severity: "info" | "warning" | "error";
  100    message: string;
  101  }
  102  
  103  export interface ManipulationSnapshot {
  104    robot_id: RobotId;
  105    server_time: number;
  106    capability: ManipulationCapability;
  107    supported: boolean;
  108    available: boolean;
  109    origin: "ROBOT" | "MOCK" | "NONE";
  110    reason: string;
  111    execution: MotionExecution | null;
  112    arms: ManipulationSection<ArmValues>[];
  113    arms_reason: string;
  114    hands: ManipulationSection<HandValues>[];
  115    hands_reason: string;
  116    activity: ManipulationSection<ActivityValues>;
  117    targets: ManipulationSection<{ targets: ObjectTarget[] }>;
  118    perception: PerceptionDependency;
  119    actions: ManipulationAction[];
  120    actions_reason: string;
  121    commands: ManipulationCommand;
  122    last_request: MotionRequestRecord | null;
  123    issues: ManipulationIssue[];
  124    extensions: Record<string, unknown>;
  125  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Robot-neutral manipulation (Stage 27): `GET /api/robots/{robot_id}/manipulation` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * and `POST .../manipulation/request` (explicit robot only). Mirror of | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * dashboard/backend/app/models/manipulation.py. The dashboard has no arm | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * controller, IK or grasp planner: it requests the robot's own high-level actions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import type { CapabilityState } from "./api"; | Statement / continuation | Contributes import type { CapabilityState } from "./api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { MotionExecution, MotionMode, MotionRequestRecord } from "./motions"; | Statement / continuation | Contributes import type { MotionExecution, MotionMode, MotionRequestRecord } from "./motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { Pose } from "./navigation"; | Statement / continuation | Contributes import type { Pose } from "./navigation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import type { BoundingBox } from "./perception"; | Statement / continuation | Contributes import type { BoundingBox } from "./perception"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import type { JointReading, SensorGroup, SensorState } from "./sensors"; | Statement / continuation | Contributes import type { JointReading, SensorGroup, SensorState } from "./sensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | export type ManipulationCapability = "available" \| "test_later" \| "integration_pending" \| "unavailable" \| "unsupported"; | Assignment / declaration | Sets or initializes state with export type ManipulationCapability = "available" \| "test_later" \| "integration_pending" \| "unavailable" \| "unsupported";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | export type Side = "left" \| "right" \| "single"; | Assignment / declaration | Sets or initializes state with export type Side = "left" \| "right" \| "single";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | export type Effector = "arm" \| "gripper" \| "dexterous_hand" \| "hand"; | Assignment / declaration | Sets or initializes state with export type Effector = "arm" \| "gripper" \| "dexterous_hand" \| "hand";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | export type ActionKind = | Statement / continuation | Contributes export type ActionKind = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | \| "open" | Statement / continuation | Contributes \| "open" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | \| "close" | Statement / continuation | Contributes \| "close" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | \| "grasp" | Statement / continuation | Contributes \| "grasp" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | \| "release" | Statement / continuation | Contributes \| "release" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | \| "reach_preset" | Statement / continuation | Contributes \| "reach_preset" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | \| "carry_posture" | Statement / continuation | Contributes \| "carry_posture" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | \| "arm_preset" | Statement / continuation | Contributes \| "arm_preset" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | \| "cartesian" | Statement / continuation | Contributes \| "cartesian" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | \| "custom" | Statement / continuation | Contributes \| "custom" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | \| "stop" | Statement / continuation | Contributes \| "stop" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | \| "other"; | Statement / continuation | Contributes \| "other"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | export interface ArmValues { | Statement / continuation | Contributes export interface ArmValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | side: Side \| null; | Statement / continuation | Contributes side: Side \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | /** Joints as the robot names them; any count. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | joints: JointReading[]; | Statement / continuation | Contributes joints: JointReading[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | end_effector: Pose \| null; | Statement / continuation | Contributes end_effector: Pose \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | export interface HandValues { | Statement / continuation | Contributes export interface HandValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | side: Side \| null; | Statement / continuation | Contributes side: Side \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | kind: Effector; | Statement / continuation | Contributes kind: Effector; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | /** 0 = open, 1 = closed. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | closure: number \| null; | Statement / continuation | Contributes closure: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | holding: boolean \| null; | Statement / continuation | Contributes holding: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | action: string \| null; | Statement / continuation | Contributes action: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | export interface ActivityValues { | Statement / continuation | Contributes export interface ActivityValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | action: string \| null; | Statement / continuation | Contributes action: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | holding: boolean \| null; | Statement / continuation | Contributes holding: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | export interface ObjectTarget { | Statement / continuation | Contributes export interface ObjectTarget { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | id: string; | Statement / continuation | Contributes id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | source: string; | Statement / continuation | Contributes source: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | confidence: number \| null; | Statement / continuation | Contributes confidence: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | pose: Pose \| null; | Statement / continuation | Contributes pose: Pose \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | bbox: BoundingBox \| null; | Statement / continuation | Contributes bbox: BoundingBox \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | timestamp: number \| null; | Statement / continuation | Contributes timestamp: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | export type ManipulationSection&lt;V&gt; = Omit&lt;SensorGroup&lt;V&gt;, "key"&gt; & { key: string; side: Side \| null }; | Assignment / declaration | Sets or initializes state with export type ManipulationSection&lt;V&gt; = Omit&lt;SensorGroup&lt;V&gt;, "key"&gt; & { key: string; side: Side \| null };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | export interface ManipulationAction { | Statement / continuation | Contributes export interface ManipulationAction { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | id: string; | Statement / continuation | Contributes id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | kind: ActionKind; | Statement / continuation | Contributes kind: ActionKind; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | effector: Effector; | Statement / continuation | Contributes effector: Effector; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | side: Side \| null; | Statement / continuation | Contributes side: Side \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | group: string; | Statement / continuation | Contributes group: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | description: string; | Statement / continuation | Contributes description: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | availability: CapabilityState; | Statement / continuation | Contributes availability: CapabilityState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | availability_detail: string; | Statement / continuation | Contributes availability_detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | /** Modes it may be requested in now; empty = shown, not requestable. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | modes: MotionMode[]; | Statement / continuation | Contributes modes: MotionMode[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | mode_detail: string \| null; | Statement / continuation | Contributes mode_detail: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | param: string \| null; | Statement / continuation | Contributes param: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | requirement: string \| null; | Statement / continuation | Contributes requirement: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | hazard: string \| null; | Statement / continuation | Contributes hazard: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | protected: boolean; | Statement / continuation | Contributes protected: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | export interface ManipulationCommand { | Statement / continuation | Contributes export interface ManipulationCommand { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | supported: boolean; | Statement / continuation | Contributes supported: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | modes: MotionMode[]; | Statement / continuation | Contributes modes: MotionMode[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | export interface PerceptionDependency { | Statement / continuation | Contributes export interface PerceptionDependency { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | state: SensorState; | Statement / continuation | Contributes state: SensorState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | source: string \| null; | Statement / continuation | Contributes source: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | reason: string; | Statement / continuation | Contributes reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | export interface ManipulationIssue { | Statement / continuation | Contributes export interface ManipulationIssue { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | code: string; | Statement / continuation | Contributes code: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | severity: "info" \| "warning" \| "error"; | Statement / continuation | Contributes severity: "info" \| "warning" \| "error"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | export interface ManipulationSnapshot { | Statement / continuation | Contributes export interface ManipulationSnapshot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | capability: ManipulationCapability; | Statement / continuation | Contributes capability: ManipulationCapability; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | supported: boolean; | Statement / continuation | Contributes supported: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | origin: "ROBOT" \| "MOCK" \| "NONE"; | Statement / continuation | Contributes origin: "ROBOT" \| "MOCK" \| "NONE"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | reason: string; | Statement / continuation | Contributes reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | execution: MotionExecution \| null; | Statement / continuation | Contributes execution: MotionExecution \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | arms: ManipulationSection&lt;ArmValues&gt;[]; | Statement / continuation | Contributes arms: ManipulationSection&lt;ArmValues&gt;[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | arms_reason: string; | Statement / continuation | Contributes arms_reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | hands: ManipulationSection&lt;HandValues&gt;[]; | Statement / continuation | Contributes hands: ManipulationSection&lt;HandValues&gt;[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | hands_reason: string; | Statement / continuation | Contributes hands_reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | activity: ManipulationSection&lt;ActivityValues&gt;; | Statement / continuation | Contributes activity: ManipulationSection&lt;ActivityValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | targets: ManipulationSection&lt;{ targets: ObjectTarget[] }&gt;; | Statement / continuation | Contributes targets: ManipulationSection&lt;{ targets: ObjectTarget[] }&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | perception: PerceptionDependency; | Statement / continuation | Contributes perception: PerceptionDependency; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | actions: ManipulationAction[]; | Statement / continuation | Contributes actions: ManipulationAction[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | actions_reason: string; | Statement / continuation | Contributes actions_reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | commands: ManipulationCommand; | Statement / continuation | Contributes commands: ManipulationCommand; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | last_request: MotionRequestRecord \| null; | Statement / continuation | Contributes last_request: MotionRequestRecord \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | issues: ManipulationIssue[]; | Statement / continuation | Contributes issues: ManipulationIssue[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-d3cee0e280bd18"></a>

#### 10.694 Booster_T2/dashboard/frontend/src/types/mapping.ts

- Package and format — · typescript · browser / Node.js build. 132 lines.
- Role mapping — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * RTAB-Map mapping run by the dashboard (backend app/models/mapping.py), Navigation page:
    3   *
    4   *   GET    /api/robots/{robot_id}/navigation/mapping                   status
    5   *   PUT    /api/robots/{robot_id}/navigation/mapping  {run, mode, map} start / stop (active robot only)
    6   *   GET    /api/robots/{robot_id}/navigation/mapping/grid?seq=N        occupancy grid cells (binary)
    7   *   PUT    /api/robots/{robot_id}/navigation/maps/{name}               save the stopped map
    8   *   DELETE /api/robots/{robot_id}/navigation/maps/{name}               delete a saved map
    9   *   GET    /api/robots/{robot_id}/navigation/maps/{name}/grid          a saved map's cells
   10   *
   11   * Grid cells: one byte each, row 0 at the grid origin (y up): 0 free, 100 occupied, 255 unknown.
   12   */
   13  import type { RobotId } from "./robots";
   14  
   15  export type MappingState = "UNAVAILABLE" | "IDLE" | "STARTING" | "MAPPING" | "STOPPING" | "ERROR";
   16  export type MappingInputState = "OK" | "WAITING" | "WARNING" | "MISSING";
   17  export type MappingInputKey = "color" | "depth" | "camera_info" | "imu" | "tf" | "clock";
   18  export type MappingMode = "new" | "continue";
   19  
   20  export interface MappingInput {
   21    key: MappingInputKey;
   22    label: string;
   23    state: MappingInputState;
   24    source: string | null;
   25    value: string | null;
   26    detail: string;
   27  }
   28  
   29  export interface GridInfo {
   30    seq: number;
   31    width: number;
   32    height: number;
   33    resolution_m: number;
   34    origin_x: number;
   35    origin_y: number;
   36    url: string;
   37    age_s: number | null;
   38    free_m2: number;
   39    occupied_m2: number;
   40  }
   41  
   42  export interface MapPose {
   43    frame: string;
   44    x: number;
   45    y: number;
   46    z: number | null;
   47    /** radians */
   48    yaw: number | null;
   49  }
   50  
   51  export interface OdometryStatus {
   52    tracking: "OK" | "LOST" | "WAITING";
   53    inliers: number | null;
   54    features: number | null;
   55    time_ms: number | null;
   56    rate_hz: number | null;
   57    lost_events: number;
   58  }
   59  
   60  export interface SlamStatus {
   61    nodes: number | null;
   62    working_memory: number | null;
   63    loop_closures: number;
   64    last_loop_id: number | null;
   65    time_ms: number | null;
   66    rate_hz: number | null;
   67    path_length_m: number | null;
   68  }
   69  
   70  /** From the robot's joints and IMU: trunk height above the floor, tilt and head angles (radians). */
   71  export interface BodyStatus {
   72    height_m: number | null;
   73    roll: number | null;
   74    pitch: number | null;
   75    head_yaw: number | null;
   76    head_pitch: number | null;
   77  }
   78  
   79  export interface DatabaseStatus {
   80    path: string;
   81    exists: boolean;
   82    size_mb: number | null;
   83    unsaved: boolean;
   84    loaded_from: string | null;
   85  }
   86  
   87  export interface SavedMap {
   88    name: string;
   89    created_ms: number;
   90    size_mb: number;
   91    width: number | null;
   92    height: number | null;
   93    resolution_m: number | null;
   94    nodes: number | null;
   95    grid_url: string | null;
   96  }
   97  
   98  export interface MappingStatus {
   99    robot_id: RobotId;
  100    server_time: number;
  101    available: boolean;
  102    active: boolean;
  103    state: MappingState;
  104    detail: string;
  105    mode: MappingMode | null;
  106    elapsed_s: number | null;
  107    pid: number | null;
  108    cpu_percent: number | null;
  109    inputs: MappingInput[];
  110    odometry: OdometryStatus | null;
  111    slam: SlamStatus | null;
  112    body: BodyStatus | null;
  113    pose: MapPose | null;
  114    path: [number, number][];
  115    grid: GridInfo | null;
  116    database: DatabaseStatus | null;
  117    maps: SavedMap[];
  118    log: string[];
  119    can_start: boolean;
  120    can_stop: boolean;
  121    can_save: boolean;
  122  }
  123  
  124  /** A grid as drawn: its cells and where they lie (metres). */
  125  export interface OccupancyGrid {
  126    width: number;
  127    height: number;
  128    resolution: number;
  129    originX: number;
  130    originY: number;
  131    cells: Uint8Array;
  132  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * RTAB-Map mapping run by the dashboard (backend app/models/mapping.py), Navigation page: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | *   GET    /api/robots/{robot_id}/navigation/mapping                   status | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | *   PUT    /api/robots/{robot_id}/navigation/mapping  {run, mode, map} start / stop (active robot only) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | *   GET    /api/robots/{robot_id}/navigation/mapping/grid?seq=N        occupancy grid cells (binary) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | *   PUT    /api/robots/{robot_id}/navigation/maps/{name}               save the stopped map | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | *   DELETE /api/robots/{robot_id}/navigation/maps/{name}               delete a saved map | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | *   GET    /api/robots/{robot_id}/navigation/maps/{name}/grid          a saved map's cells | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | * Grid cells: one byte each, row 0 at the grid origin (y up): 0 free, 100 occupied, 255 unknown. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | export type MappingState = "UNAVAILABLE" \| "IDLE" \| "STARTING" \| "MAPPING" \| "STOPPING" \| "ERROR"; | Assignment / declaration | Sets or initializes state with export type MappingState = "UNAVAILABLE" \| "IDLE" \| "STARTING" \| "MAPPING" \| "STOPPING" \| "ERROR";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | export type MappingInputState = "OK" \| "WAITING" \| "WARNING" \| "MISSING"; | Assignment / declaration | Sets or initializes state with export type MappingInputState = "OK" \| "WAITING" \| "WARNING" \| "MISSING";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | export type MappingInputKey = "color" \| "depth" \| "camera_info" \| "imu" \| "tf" \| "clock"; | Assignment / declaration | Sets or initializes state with export type MappingInputKey = "color" \| "depth" \| "camera_info" \| "imu" \| "tf" \| "clock";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | export type MappingMode = "new" \| "continue"; | Assignment / declaration | Sets or initializes state with export type MappingMode = "new" \| "continue";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | export interface MappingInput { | Statement / continuation | Contributes export interface MappingInput { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | key: MappingInputKey; | Statement / continuation | Contributes key: MappingInputKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | state: MappingInputState; | Statement / continuation | Contributes state: MappingInputState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | source: string \| null; | Statement / continuation | Contributes source: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | value: string \| null; | Statement / continuation | Contributes value: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | export interface GridInfo { | Statement / continuation | Contributes export interface GridInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | seq: number; | Statement / continuation | Contributes seq: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | width: number; | Statement / continuation | Contributes width: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | height: number; | Statement / continuation | Contributes height: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | resolution_m: number; | Statement / continuation | Contributes resolution_m: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | origin_x: number; | Statement / continuation | Contributes origin_x: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | origin_y: number; | Statement / continuation | Contributes origin_y: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | url: string; | Statement / continuation | Contributes url: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | age_s: number \| null; | Statement / continuation | Contributes age_s: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | free_m2: number; | Statement / continuation | Contributes free_m2: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | occupied_m2: number; | Statement / continuation | Contributes occupied_m2: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | export interface MapPose { | Statement / continuation | Contributes export interface MapPose { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | frame: string; | Statement / continuation | Contributes frame: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | x: number; | Statement / continuation | Contributes x: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | y: number; | Statement / continuation | Contributes y: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | z: number \| null; | Statement / continuation | Contributes z: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | /** radians */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | yaw: number \| null; | Statement / continuation | Contributes yaw: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | export interface OdometryStatus { | Statement / continuation | Contributes export interface OdometryStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | tracking: "OK" \| "LOST" \| "WAITING"; | Statement / continuation | Contributes tracking: "OK" \| "LOST" \| "WAITING"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | inliers: number \| null; | Statement / continuation | Contributes inliers: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | features: number \| null; | Statement / continuation | Contributes features: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | time_ms: number \| null; | Statement / continuation | Contributes time_ms: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | rate_hz: number \| null; | Statement / continuation | Contributes rate_hz: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | lost_events: number; | Statement / continuation | Contributes lost_events: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | export interface SlamStatus { | Statement / continuation | Contributes export interface SlamStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | nodes: number \| null; | Statement / continuation | Contributes nodes: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | working_memory: number \| null; | Statement / continuation | Contributes working_memory: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | loop_closures: number; | Statement / continuation | Contributes loop_closures: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | last_loop_id: number \| null; | Statement / continuation | Contributes last_loop_id: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | time_ms: number \| null; | Statement / continuation | Contributes time_ms: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | rate_hz: number \| null; | Statement / continuation | Contributes rate_hz: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | path_length_m: number \| null; | Statement / continuation | Contributes path_length_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | /** From the robot's joints and IMU: trunk height above the floor, tilt and head angles (radians). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | export interface BodyStatus { | Statement / continuation | Contributes export interface BodyStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | height_m: number \| null; | Statement / continuation | Contributes height_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | roll: number \| null; | Statement / continuation | Contributes roll: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | pitch: number \| null; | Statement / continuation | Contributes pitch: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | head_yaw: number \| null; | Statement / continuation | Contributes head_yaw: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | head_pitch: number \| null; | Statement / continuation | Contributes head_pitch: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | export interface DatabaseStatus { | Statement / continuation | Contributes export interface DatabaseStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | path: string; | Statement / continuation | Contributes path: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | exists: boolean; | Statement / continuation | Contributes exists: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | size_mb: number \| null; | Statement / continuation | Contributes size_mb: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | unsaved: boolean; | Statement / continuation | Contributes unsaved: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | loaded_from: string \| null; | Statement / continuation | Contributes loaded_from: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | export interface SavedMap { | Statement / continuation | Contributes export interface SavedMap { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | created_ms: number; | Statement / continuation | Contributes created_ms: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | size_mb: number; | Statement / continuation | Contributes size_mb: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | width: number \| null; | Statement / continuation | Contributes width: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | height: number \| null; | Statement / continuation | Contributes height: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | resolution_m: number \| null; | Statement / continuation | Contributes resolution_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | nodes: number \| null; | Statement / continuation | Contributes nodes: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | grid_url: string \| null; | Statement / continuation | Contributes grid_url: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | export interface MappingStatus { | Statement / continuation | Contributes export interface MappingStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | active: boolean; | Statement / continuation | Contributes active: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | state: MappingState; | Statement / continuation | Contributes state: MappingState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | mode: MappingMode \| null; | Statement / continuation | Contributes mode: MappingMode \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | elapsed_s: number \| null; | Statement / continuation | Contributes elapsed_s: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | pid: number \| null; | Statement / continuation | Contributes pid: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | cpu_percent: number \| null; | Statement / continuation | Contributes cpu_percent: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | inputs: MappingInput[]; | Statement / continuation | Contributes inputs: MappingInput[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | odometry: OdometryStatus \| null; | Statement / continuation | Contributes odometry: OdometryStatus \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | slam: SlamStatus \| null; | Statement / continuation | Contributes slam: SlamStatus \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | body: BodyStatus \| null; | Statement / continuation | Contributes body: BodyStatus \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | pose: MapPose \| null; | Statement / continuation | Contributes pose: MapPose \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | path: [number, number][]; | Statement / continuation | Contributes path: [number, number][]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | grid: GridInfo \| null; | Statement / continuation | Contributes grid: GridInfo \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | database: DatabaseStatus \| null; | Statement / continuation | Contributes database: DatabaseStatus \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | maps: SavedMap[]; | Statement / continuation | Contributes maps: SavedMap[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | log: string[]; | Statement / continuation | Contributes log: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | can_start: boolean; | Statement / continuation | Contributes can_start: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | can_stop: boolean; | Statement / continuation | Contributes can_stop: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | can_save: boolean; | Statement / continuation | Contributes can_save: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | /** A grid as drawn: its cells and where they lie (metres). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | export interface OccupancyGrid { | Statement / continuation | Contributes export interface OccupancyGrid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | width: number; | Statement / continuation | Contributes width: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | height: number; | Statement / continuation | Contributes height: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | resolution: number; | Statement / continuation | Contributes resolution: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | originX: number; | Statement / continuation | Contributes originX: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | originY: number; | Statement / continuation | Contributes originY: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | cells: Uint8Array; | Statement / continuation | Contributes cells: Uint8Array; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-9d6937be3c5d20"></a>

#### 10.695 Booster_T2/dashboard/frontend/src/types/motions.ts

- Package and format — · typescript · browser / Node.js build. 181 lines.
- Role motions — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /** Mirror of dashboard/backend/app/models/motions.py (robot-neutral since Stage 16). */
    2  import type { RobotId } from "./robots";
    3  import type { CapabilityState, DataSource } from "./api";
    4  import type { CommandOutcome } from "./common";
    5  
    6  /**
    7   * Category key from the robot's own catalog. The Booster T2 keys are listed
    8   * for its pose thumbnails; another robot may report others.
    9   */
   10  export type MotionCategoryKey =
   11    | "posture"
   12    | "builtin"
   13    | "head"
   14    | "arms"
   15    | "gripper"
   16    | "dexterous_hand"
   17    | "trajectory"
   18    | (string & {});
   19  
   20  export interface MotionAction {
   21    id: string;
   22    label: string;
   23    category: MotionCategoryKey;
   24    group: string;
   25    description: string;
   26    availability: CapabilityState;
   27    availability_detail: string;
   28    requirement?: string | null;
   29    hazard?: string | null;
   30    /** Request parameter the action needs ("closure"), null when none. */
   31    param?: string | null;
   32    /** Modes this action may be requested in now (Stage 18); "physical" never while it is disabled. */
   33    modes?: MotionMode[];
   34    /** Why a mode is not offered (protected, not approved, ...), null = no restriction. */
   35    mode_detail?: string | null;
   36    /** Robot-specific facts (e.g. Booster: t2_support, sdk_call, section); optional, display only. */
   37    extensions?: Record<string, unknown>;
   38  }
   39  
   40  export interface MotionCategory {
   41    key: MotionCategoryKey;
   42    label: string;
   43    total: number;
   44    available: number;
   45  }
   46  
   47  /** What a robot's motion path can do, as separate facts. */
   48  export interface MotionExecution {
   49    /** Requests can be validated (dry run): nothing is sent to the robot. */
   50    dry_run: boolean;
   51    /** A software path hands actions to the robot's own action authority. */
   52    software_execution: boolean;
   53    /** That authority runs actions in simulation (mode "simulate"): nothing reaches the robot. */
   54    simulation?: boolean;
   55    /** A hardware adapter to the robot's own command service is installed. */
   56    real_adapter?: boolean;
   57    /** Physical execution is enabled by policy. */
   58    physical_execution: boolean;
   59    /** An active action can be cancelled through that authority. */
   60    cancel: boolean;
   61    detail: string;
   62  }
   63  
   64  export interface MotionCatalog {
   65    /** Robot the catalog belongs to. */
   66    robot_id: RobotId;
   67    categories: MotionCategory[];
   68    actions: MotionAction[];
   69    execution: MotionExecution;
   70  }
   71  
   72  /** dry_run: validate only; simulate: run in simulation, nothing reaches the robot; physical: refused while disabled. */
   73  export type MotionMode = "dry_run" | "simulate" | "physical";
   74  /** Lifecycle of one request, as the robot path reports it (Stage 18). */
   75  export type MotionState =
   76    | "VALIDATED"
   77    | "REJECTED"
   78    | "ACCEPTED"
   79    | "RUNNING"
   80    | "COMPLETED"
   81    | "ACKNOWLEDGED"
   82    | "FAILED"
   83    | "TIMED_OUT"
   84    | "UNCONFIRMED";
   85  
   86  /** Non-terminal states: the request is still in progress. */
   87  export const ACTIVE_STATES: readonly MotionState[] = ["ACCEPTED", "RUNNING"];
   88  
   89  export interface MotionEvent {
   90    state: MotionState;
   91    /** Unix epoch milliseconds. */
   92    at: number;
   93    reason: string;
   94  }
   95  
   96  export interface MotionCheck {
   97    name: string;
   98    /** true pass, false fail, null information only. */
   99    ok: boolean | null;
  100    detail: string;
  101    blocking: boolean;
  102  }
  103  
  104  /** One motion request (`command` "motion_request"); `accepted` = validation passed. */
  105  export interface MotionRequestRecord extends CommandOutcome {
  106    seq: number;
  107    /** Unix epoch milliseconds. */
  108    requested_at: number;
  109    /** When the robot's action authority took the request; null if it never did. */
  110    started_at?: number | null;
  111    updated_at?: number | null;
  112    /** When the request reached a terminal state; null while it has not. */
  113    finished_at: number | null;
  114    action_id: string;
  115    label: string;
  116    category: MotionCategoryKey;
  117    mode: MotionMode;
  118    state: MotionState;
  119    checks: MotionCheck[];
  120    source: DataSource;
  121    closure?: number | null;
  122    /** "validation" (dry run or refused by validation), "simulation" or "hardware". */
  123    backend?: string;
  124    /** Whether the request reached physical hardware (never while physical execution is disabled). */
  125    physical?: boolean;
  126    events?: MotionEvent[];
  127  }
  128  
  129  /** What the robot itself reports doing (read-only telemetry, not a dashboard request). */
  130  export interface ReportedActions {
  131    actions: string[];
  132    received: boolean;
  133    stale: boolean;
  134    detail: string;
  135  }
  136  
  137  /** One condition the robot's action authority requires before it executes (e.g. an armed session). */
  138  export interface MotionPrerequisite {
  139    name: string;
  140    /** true met, false not met, null information only. */
  141    ok: boolean | null;
  142    detail: string;
  143  }
  144  
  145  /** One prerequisite of physical execution (Stage 22): met, not met, or unknown (null). */
  146  export interface PhysicalPrerequisite {
  147    key: string;
  148    name: string;
  149    ok: boolean | null;
  150    detail: string;
  151  }
  152  
  153  /** The physical execution policy for one robot now (Stage 22); read-only, never toggled from the UI. */
  154  export interface PhysicalExecutionStatus {
  155    robot_id: RobotId;
  156    software_execution_ready: boolean;
  157    physical_backend_configured: boolean;
  158    /** "NOT_ACCEPTED" until a hardware-acceptance stage. */
  159    hardware_acceptance: string;
  160    physical_policy_enabled: boolean;
  161    physical_execution_allowed: boolean;
  162    prerequisites: PhysicalPrerequisite[];
  163    /** Unmet prerequisite keys, in policy order. */
  164    reasons: string[];
  165    detail: string;
  166  }
  167  
  168  /** GET /api/robots/{robot_id}/motions/status. */
  169  export interface MotionStatus {
  170    robot_id: RobotId;
  171    server_time: number;
  172    execution: MotionExecution;
  173    /** The latest dashboard request not yet terminal; null = no active motion. */
  174    active: MotionRequestRecord | null;
  175    last: MotionRequestRecord | null;
  176    robot_reported: ReportedActions | null;
  177    /** What the robot's action authority requires before it executes; empty when it reports none. */
  178    prerequisites?: MotionPrerequisite[];
  179    /** The physical execution policy (Stage 22). */
  180    physical?: PhysicalExecutionStatus | null;
  181  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** Mirror of dashboard/backend/app/models/motions.py (robot-neutral since Stage 16). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import type { CapabilityState, DataSource } from "./api"; | Statement / continuation | Contributes import type { CapabilityState, DataSource } from "./api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import type { CommandOutcome } from "./common"; | Statement / continuation | Contributes import type { CommandOutcome } from "./common"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * Category key from the robot's own catalog. The Booster T2 keys are listed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * for its pose thumbnails; another robot may report others. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | export type MotionCategoryKey = | Statement / continuation | Contributes export type MotionCategoryKey = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | \| "posture" | Statement / continuation | Contributes \| "posture" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | \| "builtin" | Statement / continuation | Contributes \| "builtin" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | \| "head" | Statement / continuation | Contributes \| "head" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | \| "arms" | Statement / continuation | Contributes \| "arms" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | \| "gripper" | Statement / continuation | Contributes \| "gripper" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | \| "dexterous_hand" | Statement / continuation | Contributes \| "dexterous_hand" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | \| "trajectory" | Statement / continuation | Contributes \| "trajectory" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | \| (string & {}); | Statement / continuation | Contributes \| (string & {}); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | export interface MotionAction { | Statement / continuation | Contributes export interface MotionAction { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | id: string; | Statement / continuation | Contributes id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | category: MotionCategoryKey; | Statement / continuation | Contributes category: MotionCategoryKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | group: string; | Statement / continuation | Contributes group: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | description: string; | Statement / continuation | Contributes description: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | availability: CapabilityState; | Statement / continuation | Contributes availability: CapabilityState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | availability_detail: string; | Statement / continuation | Contributes availability_detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | requirement?: string \| null; | Statement / continuation | Contributes requirement?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | hazard?: string \| null; | Statement / continuation | Contributes hazard?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | /** Request parameter the action needs ("closure"), null when none. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | param?: string \| null; | Statement / continuation | Contributes param?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | /** Modes this action may be requested in now (Stage 18); "physical" never while it is disabled. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | modes?: MotionMode[]; | Statement / continuation | Contributes modes?: MotionMode[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | /** Why a mode is not offered (protected, not approved, ...), null = no restriction. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | mode_detail?: string \| null; | Statement / continuation | Contributes mode_detail?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | /** Robot-specific facts (e.g. Booster: t2_support, sdk_call, section); optional, display only. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | extensions?: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions?: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | export interface MotionCategory { | Statement / continuation | Contributes export interface MotionCategory { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | key: MotionCategoryKey; | Statement / continuation | Contributes key: MotionCategoryKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | total: number; | Statement / continuation | Contributes total: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | available: number; | Statement / continuation | Contributes available: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | /** What a robot's motion path can do, as separate facts. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | export interface MotionExecution { | Statement / continuation | Contributes export interface MotionExecution { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | /** Requests can be validated (dry run): nothing is sent to the robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | dry_run: boolean; | Statement / continuation | Contributes dry_run: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | /** A software path hands actions to the robot's own action authority. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | software_execution: boolean; | Statement / continuation | Contributes software_execution: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | /** That authority runs actions in simulation (mode "simulate"): nothing reaches the robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | simulation?: boolean; | Statement / continuation | Contributes simulation?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | /** A hardware adapter to the robot's own command service is installed. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | real_adapter?: boolean; | Statement / continuation | Contributes real_adapter?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | /** Physical execution is enabled by policy. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | physical_execution: boolean; | Statement / continuation | Contributes physical_execution: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | /** An active action can be cancelled through that authority. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | cancel: boolean; | Statement / continuation | Contributes cancel: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | export interface MotionCatalog { | Statement / continuation | Contributes export interface MotionCatalog { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | /** Robot the catalog belongs to. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | categories: MotionCategory[]; | Statement / continuation | Contributes categories: MotionCategory[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | actions: MotionAction[]; | Statement / continuation | Contributes actions: MotionAction[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | execution: MotionExecution; | Statement / continuation | Contributes execution: MotionExecution; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | /** dry_run: validate only; simulate: run in simulation, nothing reaches the robot; physical: refused while disabled. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | export type MotionMode = "dry_run" \| "simulate" \| "physical"; | Assignment / declaration | Sets or initializes state with export type MotionMode = "dry_run" \| "simulate" \| "physical";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | /** Lifecycle of one request, as the robot path reports it (Stage 18). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | export type MotionState = | Statement / continuation | Contributes export type MotionState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | \| "VALIDATED" | Statement / continuation | Contributes \| "VALIDATED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | \| "REJECTED" | Statement / continuation | Contributes \| "REJECTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | \| "ACCEPTED" | Statement / continuation | Contributes \| "ACCEPTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | \| "RUNNING" | Statement / continuation | Contributes \| "RUNNING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | \| "COMPLETED" | Statement / continuation | Contributes \| "COMPLETED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | \| "ACKNOWLEDGED" | Statement / continuation | Contributes \| "ACKNOWLEDGED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | \| "FAILED" | Statement / continuation | Contributes \| "FAILED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | \| "TIMED_OUT" | Statement / continuation | Contributes \| "TIMED_OUT" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | \| "UNCONFIRMED"; | Statement / continuation | Contributes \| "UNCONFIRMED"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | /** Non-terminal states: the request is still in progress. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | export const ACTIVE_STATES: readonly MotionState[] = ["ACCEPTED", "RUNNING"]; | Assignment / declaration | Sets or initializes state with export const ACTIVE_STATES: readonly MotionState[] = ["ACCEPTED", "RUNNING"];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | export interface MotionEvent { | Statement / continuation | Contributes export interface MotionEvent { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | state: MotionState; | Statement / continuation | Contributes state: MotionState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | /** Unix epoch milliseconds. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | at: number; | Statement / continuation | Contributes at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | reason: string; | Statement / continuation | Contributes reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | export interface MotionCheck { | Statement / continuation | Contributes export interface MotionCheck { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | /** true pass, false fail, null information only. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | ok: boolean \| null; | Statement / continuation | Contributes ok: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | blocking: boolean; | Statement / continuation | Contributes blocking: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | /** One motion request (`command` "motion_request"); `accepted` = validation passed. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | export interface MotionRequestRecord extends CommandOutcome { | Statement / continuation | Contributes export interface MotionRequestRecord extends CommandOutcome { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | seq: number; | Statement / continuation | Contributes seq: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | /** Unix epoch milliseconds. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | requested_at: number; | Statement / continuation | Contributes requested_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | /** When the robot's action authority took the request; null if it never did. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | started_at?: number \| null; | Statement / continuation | Contributes started_at?: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | updated_at?: number \| null; | Statement / continuation | Contributes updated_at?: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | /** When the request reached a terminal state; null while it has not. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | finished_at: number \| null; | Statement / continuation | Contributes finished_at: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | action_id: string; | Statement / continuation | Contributes action_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | category: MotionCategoryKey; | Statement / continuation | Contributes category: MotionCategoryKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | mode: MotionMode; | Statement / continuation | Contributes mode: MotionMode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | state: MotionState; | Statement / continuation | Contributes state: MotionState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | checks: MotionCheck[]; | Statement / continuation | Contributes checks: MotionCheck[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | source: DataSource; | Statement / continuation | Contributes source: DataSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | closure?: number \| null; | Statement / continuation | Contributes closure?: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | /** "validation" (dry run or refused by validation), "simulation" or "hardware". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | backend?: string; | Statement / continuation | Contributes backend?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | /** Whether the request reached physical hardware (never while physical execution is disabled). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | physical?: boolean; | Statement / continuation | Contributes physical?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | events?: MotionEvent[]; | Statement / continuation | Contributes events?: MotionEvent[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | /** What the robot itself reports doing (read-only telemetry, not a dashboard request). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | export interface ReportedActions { | Statement / continuation | Contributes export interface ReportedActions { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | actions: string[]; | Statement / continuation | Contributes actions: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | received: boolean; | Statement / continuation | Contributes received: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | stale: boolean; | Statement / continuation | Contributes stale: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | /** One condition the robot's action authority requires before it executes (e.g. an armed session). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | export interface MotionPrerequisite { | Statement / continuation | Contributes export interface MotionPrerequisite { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | /** true met, false not met, null information only. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | ok: boolean \| null; | Statement / continuation | Contributes ok: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | /** One prerequisite of physical execution (Stage 22): met, not met, or unknown (null). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 | export interface PhysicalPrerequisite { | Statement / continuation | Contributes export interface PhysicalPrerequisite { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | ok: boolean \| null; | Statement / continuation | Contributes ok: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | /** The physical execution policy for one robot now (Stage 22); read-only, never toggled from the UI. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | export interface PhysicalExecutionStatus { | Statement / continuation | Contributes export interface PhysicalExecutionStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | software_execution_ready: boolean; | Statement / continuation | Contributes software_execution_ready: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | physical_backend_configured: boolean; | Statement / continuation | Contributes physical_backend_configured: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | /** "NOT_ACCEPTED" until a hardware-acceptance stage. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | hardware_acceptance: string; | Statement / continuation | Contributes hardware_acceptance: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | physical_policy_enabled: boolean; | Statement / continuation | Contributes physical_policy_enabled: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | physical_execution_allowed: boolean; | Statement / continuation | Contributes physical_execution_allowed: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | prerequisites: PhysicalPrerequisite[]; | Statement / continuation | Contributes prerequisites: PhysicalPrerequisite[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | /** Unmet prerequisite keys, in policy order. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | reasons: string[]; | Statement / continuation | Contributes reasons: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | /** GET /api/robots/{robot_id}/motions/status. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 169 | export interface MotionStatus { | Statement / continuation | Contributes export interface MotionStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | execution: MotionExecution; | Statement / continuation | Contributes execution: MotionExecution; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | /** The latest dashboard request not yet terminal; null = no active motion. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | active: MotionRequestRecord \| null; | Statement / continuation | Contributes active: MotionRequestRecord \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | last: MotionRequestRecord \| null; | Statement / continuation | Contributes last: MotionRequestRecord \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | robot_reported: ReportedActions \| null; | Statement / continuation | Contributes robot_reported: ReportedActions \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | /** What the robot's action authority requires before it executes; empty when it reports none. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | prerequisites?: MotionPrerequisite[]; | Statement / continuation | Contributes prerequisites?: MotionPrerequisite[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | /** The physical execution policy (Stage 22). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | physical?: PhysicalExecutionStatus \| null; | Statement / continuation | Contributes physical?: PhysicalExecutionStatus \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0128105281f1fc"></a>

#### 10.696 Booster_T2/dashboard/frontend/src/types/navigation.ts

- Package and format — · typescript · browser / Node.js build. 84 lines.
- Role navigation — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Robot-neutral navigation (Stage 26): `GET /api/robots/{robot_id}/navigation`,
    3   * `POST .../navigation/goal` and `.../navigation/cancel` (explicit robot only).
    4   * Mirror of dashboard/backend/app/models/navigation.py. The dashboard plans,
    5   * localizes and drives nothing; the robot's own navigation does.
    6   */
    7  import type { MotionMode } from "./motions";
    8  import type { CapabilitySupport, RobotId } from "./robots";
    9  import type { SensorGroup, SensorOrigin, SensorSource } from "./sensors";
   10  
   11  export type NavigationKey = "map" | "localization" | "pose" | "path";
   12  
   13  /** A planar pose in a named frame (no ROS names required). */
   14  export interface Pose {
   15    frame: string;
   16    x: number;
   17    y: number;
   18    z?: number | null;
   19    /** Radians. */
   20    yaw?: number | null;
   21  }
   22  
   23  export interface MapInfo {
   24    frame: string;
   25    width_m: number | null;
   26    height_m: number | null;
   27    resolution_m: number | null;
   28  }
   29  
   30  export interface LocalizationInfo {
   31    frame: string;
   32    quality: string | null;
   33  }
   34  
   35  export interface PathInfo {
   36    frame: string;
   37    waypoints: number;
   38    length_m: number | null;
   39  }
   40  
   41  export type NavigationSection<V> = Omit<SensorGroup<V>, "key" | "devices"> & { key: NavigationKey; devices: string[] };
   42  
   43  export type NavigationState = "UNSUPPORTED" | "UNAVAILABLE" | "IDLE" | "ACTIVE" | "SUCCEEDED" | "CANCELED" | "FAILED" | "UNKNOWN";
   44  export type NavigationGoalState = "VALIDATED" | "ACCEPTED" | "ACTIVE" | "SUCCEEDED" | "CANCELED" | "FAILED" | "REJECTED";
   45  
   46  export interface NavigationGoalRecord {
   47    /** Robot whose navigation handled the goal; a goal is never moved to another robot. */
   48    robot_id: RobotId;
   49    goal_id: string;
   50    request_id: string | null;
   51    mode: MotionMode;
   52    pose: Pose;
   53    state: NavigationGoalState;
   54    requested_at: number;
   55    updated_at: number;
   56    detail: string;
   57    backend: string;
   58  }
   59  
   60  export interface NavigationCommand {
   61    supported: boolean;
   62    modes: MotionMode[];
   63    detail: string;
   64  }
   65  
   66  export interface NavigationSnapshot {
   67    robot_id: RobotId;
   68    server_time: number;
   69    capability: CapabilitySupport;
   70    supported: boolean;
   71    available: boolean;
   72    state: NavigationState;
   73    origin: SensorOrigin;
   74    reason: string;
   75    map: NavigationSection<MapInfo>;
   76    localization: NavigationSection<LocalizationInfo>;
   77    pose: NavigationSection<Pose>;
   78    path: NavigationSection<PathInfo>;
   79    goal: NavigationGoalRecord | null;
   80    /** Navigation stop = `cancel` of the robot's navigation; never the teleop STOP. */
   81    commands: { goal: NavigationCommand; cancel: NavigationCommand };
   82    sources: SensorSource[];
   83    extensions: Record<string, unknown>;
   84  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Robot-neutral navigation (Stage 26): `GET /api/robots/{robot_id}/navigation`, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * `POST .../navigation/goal` and `.../navigation/cancel` (explicit robot only). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * Mirror of dashboard/backend/app/models/navigation.py. The dashboard plans, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * localizes and drives nothing; the robot's own navigation does. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import type { MotionMode } from "./motions"; | Statement / continuation | Contributes import type { MotionMode } from "./motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { CapabilitySupport, RobotId } from "./robots"; | Statement / continuation | Contributes import type { CapabilitySupport, RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { SensorGroup, SensorOrigin, SensorSource } from "./sensors"; | Statement / continuation | Contributes import type { SensorGroup, SensorOrigin, SensorSource } from "./sensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | export type NavigationKey = "map" \| "localization" \| "pose" \| "path"; | Assignment / declaration | Sets or initializes state with export type NavigationKey = "map" \| "localization" \| "pose" \| "path";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | /** A planar pose in a named frame (no ROS names required). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | export interface Pose { | Statement / continuation | Contributes export interface Pose { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | frame: string; | Statement / continuation | Contributes frame: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | x: number; | Statement / continuation | Contributes x: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | y: number; | Statement / continuation | Contributes y: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | z?: number \| null; | Statement / continuation | Contributes z?: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | /** Radians. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | yaw?: number \| null; | Statement / continuation | Contributes yaw?: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | export interface MapInfo { | Statement / continuation | Contributes export interface MapInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | frame: string; | Statement / continuation | Contributes frame: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | width_m: number \| null; | Statement / continuation | Contributes width_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | height_m: number \| null; | Statement / continuation | Contributes height_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | resolution_m: number \| null; | Statement / continuation | Contributes resolution_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | export interface LocalizationInfo { | Statement / continuation | Contributes export interface LocalizationInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | frame: string; | Statement / continuation | Contributes frame: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | quality: string \| null; | Statement / continuation | Contributes quality: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | export interface PathInfo { | Statement / continuation | Contributes export interface PathInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | frame: string; | Statement / continuation | Contributes frame: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | waypoints: number; | Statement / continuation | Contributes waypoints: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | length_m: number \| null; | Statement / continuation | Contributes length_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | export type NavigationSection&lt;V&gt; = Omit&lt;SensorGroup&lt;V&gt;, "key" \| "devices"&gt; & { key: NavigationKey; devices: string[] }; | Assignment / declaration | Sets or initializes state with export type NavigationSection&lt;V&gt; = Omit&lt;SensorGroup&lt;V&gt;, "key" \| "devices"&gt; & { key: NavigationKey; devices: string[] };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | export type NavigationState = "UNSUPPORTED" \| "UNAVAILABLE" \| "IDLE" \| "ACTIVE" \| "SUCCEEDED" \| "CANCELED" \| "FAILED" \| "UNKNOWN"; | Assignment / declaration | Sets or initializes state with export type NavigationState = "UNSUPPORTED" \| "UNAVAILABLE" \| "IDLE" \| "ACTIVE" \| "SUCCEEDED" \| "CANCELED" \| "FAILED" \| "UNKNOWN";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | export type NavigationGoalState = "VALIDATED" \| "ACCEPTED" \| "ACTIVE" \| "SUCCEEDED" \| "CANCELED" \| "FAILED" \| "REJECTED"; | Assignment / declaration | Sets or initializes state with export type NavigationGoalState = "VALIDATED" \| "ACCEPTED" \| "ACTIVE" \| "SUCCEEDED" \| "CANCELED" \| "FAILED" \| "REJECTED";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | export interface NavigationGoalRecord { | Statement / continuation | Contributes export interface NavigationGoalRecord { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | /** Robot whose navigation handled the goal; a goal is never moved to another robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | goal_id: string; | Statement / continuation | Contributes goal_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | request_id: string \| null; | Statement / continuation | Contributes request_id: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | mode: MotionMode; | Statement / continuation | Contributes mode: MotionMode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | pose: Pose; | Statement / continuation | Contributes pose: Pose; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | state: NavigationGoalState; | Statement / continuation | Contributes state: NavigationGoalState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | requested_at: number; | Statement / continuation | Contributes requested_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | updated_at: number; | Statement / continuation | Contributes updated_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | backend: string; | Statement / continuation | Contributes backend: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | export interface NavigationCommand { | Statement / continuation | Contributes export interface NavigationCommand { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | supported: boolean; | Statement / continuation | Contributes supported: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | modes: MotionMode[]; | Statement / continuation | Contributes modes: MotionMode[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | export interface NavigationSnapshot { | Statement / continuation | Contributes export interface NavigationSnapshot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | capability: CapabilitySupport; | Statement / continuation | Contributes capability: CapabilitySupport; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | supported: boolean; | Statement / continuation | Contributes supported: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | state: NavigationState; | Statement / continuation | Contributes state: NavigationState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | origin: SensorOrigin; | Statement / continuation | Contributes origin: SensorOrigin; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | reason: string; | Statement / continuation | Contributes reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | map: NavigationSection&lt;MapInfo&gt;; | Statement / continuation | Contributes map: NavigationSection&lt;MapInfo&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | localization: NavigationSection&lt;LocalizationInfo&gt;; | Statement / continuation | Contributes localization: NavigationSection&lt;LocalizationInfo&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | pose: NavigationSection&lt;Pose&gt;; | Statement / continuation | Contributes pose: NavigationSection&lt;Pose&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | path: NavigationSection&lt;PathInfo&gt;; | Statement / continuation | Contributes path: NavigationSection&lt;PathInfo&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | goal: NavigationGoalRecord \| null; | Statement / continuation | Contributes goal: NavigationGoalRecord \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | /** Navigation stop = `cancel` of the robot's navigation; never the teleop STOP. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | commands: { goal: NavigationCommand; cancel: NavigationCommand }; | Statement / continuation | Contributes commands: { goal: NavigationCommand; cancel: NavigationCommand }; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | sources: SensorSource[]; | Statement / continuation | Contributes sources: SensorSource[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-5137b29b7f2dbe"></a>

#### 10.697 Booster_T2/dashboard/frontend/src/types/perception.ts

- Package and format — · typescript · browser / Node.js build. 93 lines.
- Role perception — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Robot-neutral perception snapshot (Stage 25): `GET /api/robots/{robot_id}/perception`.
    3   * Mirror of dashboard/backend/app/models/perception.py. The dashboard runs no
    4   * perception: it shows what a robot's own perception system publishes, and no
    5   * image bytes reach it (image transport is Stage 40).
    6   */
    7  import type { CapabilitySupport, RobotId } from "./robots";
    8  import type { SensorGroup, SensorOrigin, SensorSource } from "./sensors";
    9  
   10  export type PerceptionKey = "camera" | "depth" | "detections" | "segmentation" | "point_cloud" | "tracked_objects";
   11  
   12  export const PERCEPTION_KEYS: readonly PerceptionKey[] = ["camera", "depth", "detections", "segmentation", "point_cloud", "tracked_objects"];
   13  
   14  export interface BoundingBox {
   15    x: number;
   16    y: number;
   17    width: number;
   18    height: number;
   19    unit: "px" | "normalized";
   20  }
   21  
   22  export interface Detection {
   23    label: string;
   24    confidence: number | null;
   25    bbox: BoundingBox | null;
   26    track_id: string | null;
   27    timestamp: number | null;
   28    source_camera: string | null;
   29    /** Detector-specific detail; never required. */
   30    extensions: Record<string, unknown>;
   31  }
   32  
   33  export interface CameraFrame {
   34    camera: string;
   35    sequence: number | null;
   36    width: number | null;
   37    height: number | null;
   38    encoding: string | null;
   39    image_available: boolean;
   40  }
   41  
   42  export interface DepthInfo {
   43    camera: string | null;
   44    width: number | null;
   45    height: number | null;
   46    min_range_m: number | null;
   47    max_range_m: number | null;
   48  }
   49  
   50  export interface DetectionValues {
   51    detections: Detection[];
   52    frame_sequence: number | null;
   53  }
   54  
   55  export interface SegmentationInfo {
   56    classes: string[];
   57    width: number | null;
   58    height: number | null;
   59  }
   60  
   61  export interface PointCloudInfo {
   62    points: number | null;
   63    frame: string | null;
   64  }
   65  
   66  export interface TrackedObject {
   67    track_id: string;
   68    label: string;
   69    confidence: number | null;
   70    last_seen: number | null;
   71  }
   72  
   73  export interface TrackedValues {
   74    objects: TrackedObject[];
   75  }
   76  
   77  export type PerceptionSection<V> = Omit<SensorGroup<V>, "key"> & { key: PerceptionKey };
   78  
   79  export interface PerceptionSnapshot {
   80    robot_id: RobotId;
   81    server_time: number;
   82    capability: CapabilitySupport;
   83    origin: SensorOrigin;
   84    detail: string;
   85    camera: PerceptionSection<CameraFrame>;
   86    depth: PerceptionSection<DepthInfo>;
   87    detections: PerceptionSection<DetectionValues>;
   88    segmentation: PerceptionSection<SegmentationInfo>;
   89    point_cloud: PerceptionSection<PointCloudInfo>;
   90    tracked_objects: PerceptionSection<TrackedValues>;
   91    sources: SensorSource[];
   92    extensions: Record<string, unknown>;
   93  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Robot-neutral perception snapshot (Stage 25): `GET /api/robots/{robot_id}/perception`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Mirror of dashboard/backend/app/models/perception.py. The dashboard runs no | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * perception: it shows what a robot's own perception system publishes, and no | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * image bytes reach it (image transport is Stage 40). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import type { CapabilitySupport, RobotId } from "./robots"; | Statement / continuation | Contributes import type { CapabilitySupport, RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { SensorGroup, SensorOrigin, SensorSource } from "./sensors"; | Statement / continuation | Contributes import type { SensorGroup, SensorOrigin, SensorSource } from "./sensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | export type PerceptionKey = "camera" \| "depth" \| "detections" \| "segmentation" \| "point_cloud" \| "tracked_objects"; | Assignment / declaration | Sets or initializes state with export type PerceptionKey = "camera" \| "depth" \| "detections" \| "segmentation" \| "point_cloud" \| "tracked_objects";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | export const PERCEPTION_KEYS: readonly PerceptionKey[] = ["camera", "depth", "detections", "segmentation", "point_cloud", "tracked_objects"]; | Assignment / declaration | Sets or initializes state with export const PERCEPTION_KEYS: readonly PerceptionKey[] = ["camera", "depth", "detections", "segmentation", "point_cloud", "tracked_objects"];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | export interface BoundingBox { | Statement / continuation | Contributes export interface BoundingBox { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | x: number; | Statement / continuation | Contributes x: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | y: number; | Statement / continuation | Contributes y: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | width: number; | Statement / continuation | Contributes width: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | height: number; | Statement / continuation | Contributes height: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | unit: "px" \| "normalized"; | Statement / continuation | Contributes unit: "px" \| "normalized"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | export interface Detection { | Statement / continuation | Contributes export interface Detection { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | confidence: number \| null; | Statement / continuation | Contributes confidence: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | bbox: BoundingBox \| null; | Statement / continuation | Contributes bbox: BoundingBox \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | track_id: string \| null; | Statement / continuation | Contributes track_id: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | timestamp: number \| null; | Statement / continuation | Contributes timestamp: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | source_camera: string \| null; | Statement / continuation | Contributes source_camera: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | /** Detector-specific detail; never required. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | export interface CameraFrame { | Statement / continuation | Contributes export interface CameraFrame { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | camera: string; | Statement / continuation | Contributes camera: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | sequence: number \| null; | Statement / continuation | Contributes sequence: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | width: number \| null; | Statement / continuation | Contributes width: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | height: number \| null; | Statement / continuation | Contributes height: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | encoding: string \| null; | Statement / continuation | Contributes encoding: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | image_available: boolean; | Statement / continuation | Contributes image_available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | export interface DepthInfo { | Statement / continuation | Contributes export interface DepthInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | camera: string \| null; | Statement / continuation | Contributes camera: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | width: number \| null; | Statement / continuation | Contributes width: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | height: number \| null; | Statement / continuation | Contributes height: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | min_range_m: number \| null; | Statement / continuation | Contributes min_range_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | max_range_m: number \| null; | Statement / continuation | Contributes max_range_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | export interface DetectionValues { | Statement / continuation | Contributes export interface DetectionValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | detections: Detection[]; | Statement / continuation | Contributes detections: Detection[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | frame_sequence: number \| null; | Statement / continuation | Contributes frame_sequence: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | export interface SegmentationInfo { | Statement / continuation | Contributes export interface SegmentationInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | classes: string[]; | Statement / continuation | Contributes classes: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | width: number \| null; | Statement / continuation | Contributes width: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | height: number \| null; | Statement / continuation | Contributes height: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | export interface PointCloudInfo { | Statement / continuation | Contributes export interface PointCloudInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | points: number \| null; | Statement / continuation | Contributes points: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | frame: string \| null; | Statement / continuation | Contributes frame: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | export interface TrackedObject { | Statement / continuation | Contributes export interface TrackedObject { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | track_id: string; | Statement / continuation | Contributes track_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | confidence: number \| null; | Statement / continuation | Contributes confidence: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | last_seen: number \| null; | Statement / continuation | Contributes last_seen: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | export interface TrackedValues { | Statement / continuation | Contributes export interface TrackedValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | objects: TrackedObject[]; | Statement / continuation | Contributes objects: TrackedObject[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | export type PerceptionSection&lt;V&gt; = Omit&lt;SensorGroup&lt;V&gt;, "key"&gt; & { key: PerceptionKey }; | Assignment / declaration | Sets or initializes state with export type PerceptionSection&lt;V&gt; = Omit&lt;SensorGroup&lt;V&gt;, "key"&gt; & { key: PerceptionKey };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | export interface PerceptionSnapshot { | Statement / continuation | Contributes export interface PerceptionSnapshot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | capability: CapabilitySupport; | Statement / continuation | Contributes capability: CapabilitySupport; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | origin: SensorOrigin; | Statement / continuation | Contributes origin: SensorOrigin; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | camera: PerceptionSection&lt;CameraFrame&gt;; | Statement / continuation | Contributes camera: PerceptionSection&lt;CameraFrame&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | depth: PerceptionSection&lt;DepthInfo&gt;; | Statement / continuation | Contributes depth: PerceptionSection&lt;DepthInfo&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | detections: PerceptionSection&lt;DetectionValues&gt;; | Statement / continuation | Contributes detections: PerceptionSection&lt;DetectionValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | segmentation: PerceptionSection&lt;SegmentationInfo&gt;; | Statement / continuation | Contributes segmentation: PerceptionSection&lt;SegmentationInfo&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | point_cloud: PerceptionSection&lt;PointCloudInfo&gt;; | Statement / continuation | Contributes point_cloud: PerceptionSection&lt;PointCloudInfo&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | tracked_objects: PerceptionSection&lt;TrackedValues&gt;; | Statement / continuation | Contributes tracked_objects: PerceptionSection&lt;TrackedValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | sources: SensorSource[]; | Statement / continuation | Contributes sources: SensorSource[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3bcf35d28e5ffc"></a>

#### 10.698 Booster_T2/dashboard/frontend/src/types/perceptionRuntime.ts

- Package and format — · typescript · browser / Node.js build. 139 lines.
- Role perceptionRuntime — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * The dashboard's own perception functions (backend app/models/perception_runtime.py):
    3   * `GET / PUT /api/robots/{robot_id}/perception/runtime`. Only the functions
    4   * switched on run; with none on, the backend runs no perception worker.
    5   */
    6  import type { RobotId } from "./robots";
    7  
    8  export type PerceptionFunctionKey = "detections" | "faces" | "poses" | "obstacles";
    9  export const PERCEPTION_FUNCTIONS: readonly PerceptionFunctionKey[] = ["detections", "faces", "poses", "obstacles"];
   10  
   11  export type FunctionState = "OFF" | "STARTING" | "WAITING" | "RUNNING" | "ERROR";
   12  
   13  export interface PerceptionFunctionStatus {
   14    key: PerceptionFunctionKey;
   15    label: string;
   16    enabled: boolean;
   17    state: FunctionState;
   18    detail: string;
   19    model: string | null;
   20    last_ms: number | null;
   21    avg_ms: number | null;
   22  }
   23  
   24  /** Pixels of the processed frame. */
   25  export interface Box {
   26    x: number;
   27    y: number;
   28    width: number;
   29    height: number;
   30  }
   31  
   32  export interface DetectedObject {
   33    label: string;
   34    confidence: number;
   35    box: Box;
   36  }
   37  
   38  export interface RecognizedFace {
   39    /** null = no known face matched ("Unknown"). */
   40    name: string | null;
   41    similarity: number | null;
   42    confidence: number;
   43    box: Box;
   44    /** data: URL of a small crop, made by the backend. */
   45    thumbnail: string | null;
   46  }
   47  
   48  export interface Keypoint {
   49    x: number;
   50    y: number;
   51    confidence: number;
   52  }
   53  
   54  export interface TrackedPose {
   55    track_id: number;
   56    confidence: number;
   57    box: Box;
   58    /** COCO-17 order. */
   59    keypoints: Keypoint[];
   60  }
   61  
   62  export type ObstacleZone = "warning" | "caution" | "safe";
   63  
   64  export interface Obstacle {
   65    id: number;
   66    type: string;
   67    distance_m: number;
   68    zone: ObstacleZone;
   69    box: Box;
   70  }
   71  
   72  export interface ObstacleSummary {
   73    obstacles: Obstacle[];
   74    warning: number;
   75    caution: number;
   76    safe: number;
   77    closest_m: number | null;
   78  }
   79  
   80  export interface StreamUse {
   81    key: string;
   82    label: string;
   83    topic: string;
   84    kind: string;
   85  }
   86  
   87  export interface ProcessedFrame {
   88    stream: string;
   89    width: number;
   90    height: number;
   91    url: string;
   92  }
   93  
   94  export interface PerceptionResults {
   95    seq: number;
   96    processed_at: number;
   97    color: ProcessedFrame | null;
   98    depth: ProcessedFrame | null;
   99    /** null = that function did not run on this frame. */
  100    detections: DetectedObject[] | null;
  101    faces: RecognizedFace[] | null;
  102    poses: TrackedPose[] | null;
  103    obstacles: ObstacleSummary | null;
  104    timings_ms: Record<string, number>;
  105    total_ms: number;
  106  }
  107  
  108  export interface WorkerStatus {
  109    running: boolean;
  110    pid: number | null;
  111    /** Share of one CPU core (100 = one full core). */
  112    cpu_percent: number | null;
  113    rss_mb: number | null;
  114    threads: number;
  115    detail: string;
  116  }
  117  
  118  export interface DepthZones {
  119    warning_m: number;
  120    caution_m: number;
  121    min_m: number;
  122    max_m: number;
  123  }
  124  
  125  export interface PerceptionRuntimeStatus {
  126    robot_id: RobotId;
  127    server_time: number;
  128    active: boolean;
  129    detail: string;
  130    functions: PerceptionFunctionStatus[];
  131    worker: WorkerStatus;
  132    color_source: StreamUse | null;
  133    depth_source: StreamUse | null;
  134    results: PerceptionResults | null;
  135    fps: number | null;
  136    faces_dir: string;
  137    gallery_people: number | null;
  138    zones: DepthZones;
  139  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * The dashboard's own perception functions (backend app/models/perception_runtime.py): | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * `GET / PUT /api/robots/{robot_id}/perception/runtime`. Only the functions | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * switched on run; with none on, the backend runs no perception worker. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export type PerceptionFunctionKey = "detections" \| "faces" \| "poses" \| "obstacles"; | Assignment / declaration | Sets or initializes state with export type PerceptionFunctionKey = "detections" \| "faces" \| "poses" \| "obstacles";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 | export const PERCEPTION_FUNCTIONS: readonly PerceptionFunctionKey[] = ["detections", "faces", "poses", "obstacles"]; | Assignment / declaration | Sets or initializes state with export const PERCEPTION_FUNCTIONS: readonly PerceptionFunctionKey[] = ["detections", "faces", "poses", "obstacles"];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | export type FunctionState = "OFF" \| "STARTING" \| "WAITING" \| "RUNNING" \| "ERROR"; | Assignment / declaration | Sets or initializes state with export type FunctionState = "OFF" \| "STARTING" \| "WAITING" \| "RUNNING" \| "ERROR";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | export interface PerceptionFunctionStatus { | Statement / continuation | Contributes export interface PerceptionFunctionStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | key: PerceptionFunctionKey; | Statement / continuation | Contributes key: PerceptionFunctionKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | enabled: boolean; | Statement / continuation | Contributes enabled: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | state: FunctionState; | Statement / continuation | Contributes state: FunctionState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | model: string \| null; | Statement / continuation | Contributes model: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | last_ms: number \| null; | Statement / continuation | Contributes last_ms: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | avg_ms: number \| null; | Statement / continuation | Contributes avg_ms: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | /** Pixels of the processed frame. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | export interface Box { | Statement / continuation | Contributes export interface Box { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | x: number; | Statement / continuation | Contributes x: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | y: number; | Statement / continuation | Contributes y: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | width: number; | Statement / continuation | Contributes width: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | height: number; | Statement / continuation | Contributes height: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | export interface DetectedObject { | Statement / continuation | Contributes export interface DetectedObject { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | confidence: number; | Statement / continuation | Contributes confidence: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | box: Box; | Statement / continuation | Contributes box: Box; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | export interface RecognizedFace { | Statement / continuation | Contributes export interface RecognizedFace { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | /** null = no known face matched ("Unknown"). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | name: string \| null; | Statement / continuation | Contributes name: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | similarity: number \| null; | Statement / continuation | Contributes similarity: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | confidence: number; | Statement / continuation | Contributes confidence: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | box: Box; | Statement / continuation | Contributes box: Box; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | /** data: URL of a small crop, made by the backend. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | thumbnail: string \| null; | Statement / continuation | Contributes thumbnail: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | export interface Keypoint { | Statement / continuation | Contributes export interface Keypoint { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | x: number; | Statement / continuation | Contributes x: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | y: number; | Statement / continuation | Contributes y: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | confidence: number; | Statement / continuation | Contributes confidence: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | export interface TrackedPose { | Statement / continuation | Contributes export interface TrackedPose { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | track_id: number; | Statement / continuation | Contributes track_id: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | confidence: number; | Statement / continuation | Contributes confidence: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | box: Box; | Statement / continuation | Contributes box: Box; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | /** COCO-17 order. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | keypoints: Keypoint[]; | Statement / continuation | Contributes keypoints: Keypoint[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | export type ObstacleZone = "warning" \| "caution" \| "safe"; | Assignment / declaration | Sets or initializes state with export type ObstacleZone = "warning" \| "caution" \| "safe";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | export interface Obstacle { | Statement / continuation | Contributes export interface Obstacle { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | id: number; | Statement / continuation | Contributes id: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | type: string; | Statement / continuation | Contributes type: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | distance_m: number; | Statement / continuation | Contributes distance_m: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | zone: ObstacleZone; | Statement / continuation | Contributes zone: ObstacleZone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | box: Box; | Statement / continuation | Contributes box: Box; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | export interface ObstacleSummary { | Statement / continuation | Contributes export interface ObstacleSummary { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | obstacles: Obstacle[]; | Statement / continuation | Contributes obstacles: Obstacle[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | warning: number; | Statement / continuation | Contributes warning: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | caution: number; | Statement / continuation | Contributes caution: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | safe: number; | Statement / continuation | Contributes safe: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | closest_m: number \| null; | Statement / continuation | Contributes closest_m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | export interface StreamUse { | Statement / continuation | Contributes export interface StreamUse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | topic: string; | Statement / continuation | Contributes topic: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | kind: string; | Statement / continuation | Contributes kind: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | export interface ProcessedFrame { | Statement / continuation | Contributes export interface ProcessedFrame { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | stream: string; | Statement / continuation | Contributes stream: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | width: number; | Statement / continuation | Contributes width: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | height: number; | Statement / continuation | Contributes height: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | url: string; | Statement / continuation | Contributes url: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | export interface PerceptionResults { | Statement / continuation | Contributes export interface PerceptionResults { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | seq: number; | Statement / continuation | Contributes seq: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | processed_at: number; | Statement / continuation | Contributes processed_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | color: ProcessedFrame \| null; | Statement / continuation | Contributes color: ProcessedFrame \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | depth: ProcessedFrame \| null; | Statement / continuation | Contributes depth: ProcessedFrame \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | /** null = that function did not run on this frame. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | detections: DetectedObject[] \| null; | Statement / continuation | Contributes detections: DetectedObject[] \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | faces: RecognizedFace[] \| null; | Statement / continuation | Contributes faces: RecognizedFace[] \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | poses: TrackedPose[] \| null; | Statement / continuation | Contributes poses: TrackedPose[] \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | obstacles: ObstacleSummary \| null; | Statement / continuation | Contributes obstacles: ObstacleSummary \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | timings_ms: Record&lt;string, number&gt;; | Statement / continuation | Contributes timings_ms: Record&lt;string, number&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | total_ms: number; | Statement / continuation | Contributes total_ms: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | export interface WorkerStatus { | Statement / continuation | Contributes export interface WorkerStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | running: boolean; | Statement / continuation | Contributes running: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | pid: number \| null; | Statement / continuation | Contributes pid: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | /** Share of one CPU core (100 = one full core). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 | cpu_percent: number \| null; | Statement / continuation | Contributes cpu_percent: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | rss_mb: number \| null; | Statement / continuation | Contributes rss_mb: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | threads: number; | Statement / continuation | Contributes threads: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | export interface DepthZones { | Statement / continuation | Contributes export interface DepthZones { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | warning_m: number; | Statement / continuation | Contributes warning_m: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | caution_m: number; | Statement / continuation | Contributes caution_m: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | min_m: number; | Statement / continuation | Contributes min_m: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | max_m: number; | Statement / continuation | Contributes max_m: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | export interface PerceptionRuntimeStatus { | Statement / continuation | Contributes export interface PerceptionRuntimeStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | active: boolean; | Statement / continuation | Contributes active: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | functions: PerceptionFunctionStatus[]; | Statement / continuation | Contributes functions: PerceptionFunctionStatus[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | worker: WorkerStatus; | Statement / continuation | Contributes worker: WorkerStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | color_source: StreamUse \| null; | Statement / continuation | Contributes color_source: StreamUse \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | depth_source: StreamUse \| null; | Statement / continuation | Contributes depth_source: StreamUse \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | results: PerceptionResults \| null; | Statement / continuation | Contributes results: PerceptionResults \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | fps: number \| null; | Statement / continuation | Contributes fps: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | faces_dir: string; | Statement / continuation | Contributes faces_dir: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | gallery_people: number \| null; | Statement / continuation | Contributes gallery_people: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | zones: DepthZones; | Statement / continuation | Contributes zones: DepthZones; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a2710db3dbd661"></a>

#### 10.699 Booster_T2/dashboard/frontend/src/types/replay.ts

- Package and format — · typescript · browser / Node.js build. 83 lines.
- Role replay — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Recorded-session replay (Stage 29). Mirror of dashboard/backend/app/models/replay.py.
    3   * Every replay value carries `source: "REPLAY"` and the robot that recorded it.
    4   * Absolute `timestamp_ns` values exceed exact JavaScript numbers: the UI uses `offset_ns`.
    5   */
    6  import type { RobotId } from "./robots";
    7  
    8  export type ReplaySource = "REPLAY";
    9  export type StreamKind = "telemetry" | "command_event" | "log" | "unknown";
   10  export type SessionStatus = "valid" | "invalid" | "empty" | "unsupported_schema";
   11  
   12  export interface ReplayIssue {
   13    severity: "info" | "warning" | "error";
   14    code: string;
   15    message: string;
   16    line: number | null;
   17  }
   18  
   19  export interface StreamInfo {
   20    name: string;
   21    kind: StreamKind;
   22    frames: number;
   23  }
   24  
   25  export interface ReplaySessionInfo {
   26    session_id: string;
   27    robot_id: RobotId | null;
   28    robot_display_name: string | null;
   29    robot_model: string | null;
   30    schema_version: number;
   31    source_type: "booster_section30" | "dashboard";
   32    source: ReplaySource;
   33    file_name: string;
   34    status: SessionStatus;
   35    started_at_ns: number | null;
   36    ended_at_ns: number | null;
   37    duration_ns: number | null;
   38    frame_count: number;
   39    available_streams: StreamInfo[];
   40    created_at: number | null;
   41    notes: string | null;
   42    issues: ReplayIssue[];
   43  }
   44  
   45  export interface ReplaySessionList {
   46    source: ReplaySource;
   47    sessions: ReplaySessionInfo[];
   48    roots: string[];
   49    issues: ReplayIssue[];
   50  }
   51  
   52  export interface ReplayFrame {
   53    sequence: number;
   54    timestamp_ns: number;
   55    offset_ns: number;
   56    robot_id: RobotId;
   57    stream: string;
   58    kind: StreamKind;
   59    /** Recorded data, shown as text; never evaluated or dispatched. */
   60    payload: Record<string, unknown>;
   61    source: ReplaySource;
   62  }
   63  
   64  export interface ReplayState {
   65    session_id: string;
   66    robot_id: RobotId;
   67    source: ReplaySource;
   68    at_ns: number;
   69    offset_ns: number;
   70    started_at_ns: number;
   71    ended_at_ns: number;
   72    duration_ns: number;
   73    frame_index: number | null;
   74    frames_seen: number;
   75    streams: ReplayFrame[];
   76    events: ReplayFrame[];
   77  }
   78  
   79  export interface ReplayImportResult {
   80    source: ReplaySource;
   81    session: ReplaySessionInfo;
   82    stored_as: string;
   83  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Recorded-session replay (Stage 29). Mirror of dashboard/backend/app/models/replay.py. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Every replay value carries `source: "REPLAY"` and the robot that recorded it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * Absolute `timestamp_ns` values exceed exact JavaScript numbers: the UI uses `offset_ns`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export type ReplaySource = "REPLAY"; | Assignment / declaration | Sets or initializes state with export type ReplaySource = "REPLAY";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 | export type StreamKind = "telemetry" \| "command_event" \| "log" \| "unknown"; | Assignment / declaration | Sets or initializes state with export type StreamKind = "telemetry" \| "command_event" \| "log" \| "unknown";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | export type SessionStatus = "valid" \| "invalid" \| "empty" \| "unsupported_schema"; | Assignment / declaration | Sets or initializes state with export type SessionStatus = "valid" \| "invalid" \| "empty" \| "unsupported_schema";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | export interface ReplayIssue { | Statement / continuation | Contributes export interface ReplayIssue { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | severity: "info" \| "warning" \| "error"; | Statement / continuation | Contributes severity: "info" \| "warning" \| "error"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | code: string; | Statement / continuation | Contributes code: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | line: number \| null; | Statement / continuation | Contributes line: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | export interface StreamInfo { | Statement / continuation | Contributes export interface StreamInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | kind: StreamKind; | Statement / continuation | Contributes kind: StreamKind; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | frames: number; | Statement / continuation | Contributes frames: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | export interface ReplaySessionInfo { | Statement / continuation | Contributes export interface ReplaySessionInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | session_id: string; | Statement / continuation | Contributes session_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | robot_id: RobotId \| null; | Statement / continuation | Contributes robot_id: RobotId \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | robot_display_name: string \| null; | Statement / continuation | Contributes robot_display_name: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | robot_model: string \| null; | Statement / continuation | Contributes robot_model: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | schema_version: number; | Statement / continuation | Contributes schema_version: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | source_type: "booster_section30" \| "dashboard"; | Statement / continuation | Contributes source_type: "booster_section30" \| "dashboard"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | source: ReplaySource; | Statement / continuation | Contributes source: ReplaySource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | file_name: string; | Statement / continuation | Contributes file_name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | status: SessionStatus; | Statement / continuation | Contributes status: SessionStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | started_at_ns: number \| null; | Statement / continuation | Contributes started_at_ns: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ended_at_ns: number \| null; | Statement / continuation | Contributes ended_at_ns: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | duration_ns: number \| null; | Statement / continuation | Contributes duration_ns: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | frame_count: number; | Statement / continuation | Contributes frame_count: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | available_streams: StreamInfo[]; | Statement / continuation | Contributes available_streams: StreamInfo[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | created_at: number \| null; | Statement / continuation | Contributes created_at: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | notes: string \| null; | Statement / continuation | Contributes notes: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | issues: ReplayIssue[]; | Statement / continuation | Contributes issues: ReplayIssue[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | export interface ReplaySessionList { | Statement / continuation | Contributes export interface ReplaySessionList { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | source: ReplaySource; | Statement / continuation | Contributes source: ReplaySource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | sessions: ReplaySessionInfo[]; | Statement / continuation | Contributes sessions: ReplaySessionInfo[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | roots: string[]; | Statement / continuation | Contributes roots: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | issues: ReplayIssue[]; | Statement / continuation | Contributes issues: ReplayIssue[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | export interface ReplayFrame { | Statement / continuation | Contributes export interface ReplayFrame { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | sequence: number; | Statement / continuation | Contributes sequence: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | timestamp_ns: number; | Statement / continuation | Contributes timestamp_ns: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | offset_ns: number; | Statement / continuation | Contributes offset_ns: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | stream: string; | Statement / continuation | Contributes stream: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | kind: StreamKind; | Statement / continuation | Contributes kind: StreamKind; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | /** Recorded data, shown as text; never evaluated or dispatched. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | payload: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes payload: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | source: ReplaySource; | Statement / continuation | Contributes source: ReplaySource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | export interface ReplayState { | Statement / continuation | Contributes export interface ReplayState { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | session_id: string; | Statement / continuation | Contributes session_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | source: ReplaySource; | Statement / continuation | Contributes source: ReplaySource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | at_ns: number; | Statement / continuation | Contributes at_ns: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | offset_ns: number; | Statement / continuation | Contributes offset_ns: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | started_at_ns: number; | Statement / continuation | Contributes started_at_ns: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | ended_at_ns: number; | Statement / continuation | Contributes ended_at_ns: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | duration_ns: number; | Statement / continuation | Contributes duration_ns: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | frame_index: number \| null; | Statement / continuation | Contributes frame_index: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | frames_seen: number; | Statement / continuation | Contributes frames_seen: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | streams: ReplayFrame[]; | Statement / continuation | Contributes streams: ReplayFrame[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | events: ReplayFrame[]; | Statement / continuation | Contributes events: ReplayFrame[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | export interface ReplayImportResult { | Statement / continuation | Contributes export interface ReplayImportResult { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | source: ReplaySource; | Statement / continuation | Contributes source: ReplaySource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | session: ReplaySessionInfo; | Statement / continuation | Contributes session: ReplaySessionInfo; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | stored_as: string; | Statement / continuation | Contributes stored_as: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-5aab6cc693ffa3"></a>

#### 10.700 Booster_T2/dashboard/frontend/src/types/robots.ts

- Package and format — · typescript · browser / Node.js build. 93 lines.
- Role robots — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  import type { CapabilityStatus, DataSource } from "./api";
    2  import type { ErrorCode, ExecutionMode } from "./common";
    3  
    4  export type RobotId =
    5    | "booster_t2"
    6    | "unitree_r1";
    7  
    8  export type RobotIntegrationState =
    9    | "active"
   10    | "available"
   11    | "integration_pending"
   12    | "unavailable";
   13  
   14  export interface RobotCapabilitySummary {
   15    telemetry: boolean;
   16    teleop: boolean;
   17    motions: boolean;
   18    sensors: boolean;
   19    perception: boolean;
   20    navigation: boolean;
   21    manipulation: boolean;
   22    audio: boolean;
   23    ai: boolean;
   24  }
   25  
   26  export interface RobotDescriptor {
   27    id: RobotId;
   28    name: string;
   29    manufacturer: string;
   30    model: string;
   31    workspace: string;
   32    adapter: string;
   33    integration_state: RobotIntegrationState;
   34    /** Whether the backend registry accepts this robot as active (computed there). */
   35    selectable: boolean;
   36    capabilities: RobotCapabilitySummary;
   37  }
   38  
   39  export interface ActiveRobotResponse {
   40    robot: RobotDescriptor;
   41  }
   42  
   43  /* ---- canonical robot-scoped routes /api/robots/{robot_id}/... (Stage 06) ---- */
   44  
   45  export type CapabilityKey = keyof RobotCapabilitySummary;
   46  
   47  export type CapabilitySupport = "supported" | "unsupported" | "integration_pending" | "test_later";
   48  
   49  export interface RobotPathStatus {
   50    key: CapabilityKey;
   51    available: boolean;
   52    detail: string;
   53    /** Error a request on this path would get; null when available. */
   54    error_code: ErrorCode | null;
   55  }
   56  
   57  /** Lightweight runtime summary from the robot's adapter (Stage 07); never creates a runtime. */
   58  export interface RobotRuntimeStatus {
   59    /** A runtime or data source for this robot exists in the backend process. */
   60    loaded: boolean;
   61    /** The adapter's dashboard paths are bound to it. */
   62    attached: boolean;
   63    /** Whether any path of this robot can command physical motion (false until Stage 43). */
   64    physical_commands_enabled: boolean;
   65    detail: string;
   66  }
   67  
   68  /** GET /api/robots/{robot_id}/status (metadata only). */
   69  export interface RobotStatusResponse {
   70    robot_id: RobotId;
   71    /** Unix epoch milliseconds. */
   72    server_time: number;
   73    name: string;
   74    integration_state: RobotIntegrationState;
   75    selectable: boolean;
   76    /** Whether the operator selected this robot (selection only, not command authority). */
   77    selected: boolean;
   78    source: DataSource | null;
   79    execution_mode: ExecutionMode | null;
   80    paths: RobotPathStatus[];
   81    runtime: RobotRuntimeStatus;
   82  }
   83  
   84  /** GET /api/robots/{robot_id}/capabilities. */
   85  export interface RobotCapabilitiesResponse {
   86    robot_id: RobotId;
   87    /** Unix epoch milliseconds. */
   88    server_time: number;
   89    integration_state: RobotIntegrationState;
   90    capabilities: { key: CapabilityKey; support: CapabilitySupport }[];
   91    /** Runtime capability states from this robot's data source; null without one. */
   92    runtime: CapabilityStatus[] | null;
   93  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { CapabilityStatus, DataSource } from "./api"; | Statement / continuation | Contributes import type { CapabilityStatus, DataSource } from "./api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import type { ErrorCode, ExecutionMode } from "./common"; | Statement / continuation | Contributes import type { ErrorCode, ExecutionMode } from "./common"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | export type RobotId = | Statement / continuation | Contributes export type RobotId = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | \| "booster_t2" | Statement / continuation | Contributes \| "booster_t2" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | \| "unitree_r1"; | Statement / continuation | Contributes \| "unitree_r1"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export type RobotIntegrationState = | Statement / continuation | Contributes export type RobotIntegrationState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | \| "active" | Statement / continuation | Contributes \| "active" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | \| "available" | Statement / continuation | Contributes \| "available" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | \| "integration_pending" | Statement / continuation | Contributes \| "integration_pending" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | \| "unavailable"; | Statement / continuation | Contributes \| "unavailable"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | export interface RobotCapabilitySummary { | Statement / continuation | Contributes export interface RobotCapabilitySummary { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | telemetry: boolean; | Statement / continuation | Contributes telemetry: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | teleop: boolean; | Statement / continuation | Contributes teleop: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | motions: boolean; | Statement / continuation | Contributes motions: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | sensors: boolean; | Statement / continuation | Contributes sensors: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | perception: boolean; | Statement / continuation | Contributes perception: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | navigation: boolean; | Statement / continuation | Contributes navigation: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | manipulation: boolean; | Statement / continuation | Contributes manipulation: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | audio: boolean; | Statement / continuation | Contributes audio: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | ai: boolean; | Statement / continuation | Contributes ai: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | export interface RobotDescriptor { | Statement / continuation | Contributes export interface RobotDescriptor { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | id: RobotId; | Statement / continuation | Contributes id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | manufacturer: string; | Statement / continuation | Contributes manufacturer: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | model: string; | Statement / continuation | Contributes model: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | workspace: string; | Statement / continuation | Contributes workspace: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | adapter: string; | Statement / continuation | Contributes adapter: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | integration_state: RobotIntegrationState; | Statement / continuation | Contributes integration_state: RobotIntegrationState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | /** Whether the backend registry accepts this robot as active (computed there). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | selectable: boolean; | Statement / continuation | Contributes selectable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | capabilities: RobotCapabilitySummary; | Statement / continuation | Contributes capabilities: RobotCapabilitySummary; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | export interface ActiveRobotResponse { | Statement / continuation | Contributes export interface ActiveRobotResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | robot: RobotDescriptor; | Statement / continuation | Contributes robot: RobotDescriptor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | /* ---- canonical robot-scoped routes /api/robots/{robot_id}/... (Stage 06) ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | export type CapabilityKey = keyof RobotCapabilitySummary; | Assignment / declaration | Sets or initializes state with export type CapabilityKey = keyof RobotCapabilitySummary;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | export type CapabilitySupport = "supported" \| "unsupported" \| "integration_pending" \| "test_later"; | Assignment / declaration | Sets or initializes state with export type CapabilitySupport = "supported" \| "unsupported" \| "integration_pending" \| "test_later";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | export interface RobotPathStatus { | Statement / continuation | Contributes export interface RobotPathStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | key: CapabilityKey; | Statement / continuation | Contributes key: CapabilityKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | /** Error a request on this path would get; null when available. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | error_code: ErrorCode \| null; | Statement / continuation | Contributes error_code: ErrorCode \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | /** Lightweight runtime summary from the robot's adapter (Stage 07); never creates a runtime. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | export interface RobotRuntimeStatus { | Statement / continuation | Contributes export interface RobotRuntimeStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | /** A runtime or data source for this robot exists in the backend process. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | loaded: boolean; | Statement / continuation | Contributes loaded: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | /** The adapter's dashboard paths are bound to it. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | attached: boolean; | Statement / continuation | Contributes attached: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | /** Whether any path of this robot can command physical motion (false until Stage 43). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | physical_commands_enabled: boolean; | Statement / continuation | Contributes physical_commands_enabled: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | /** GET /api/robots/{robot_id}/status (metadata only). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | export interface RobotStatusResponse { | Statement / continuation | Contributes export interface RobotStatusResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | /** Unix epoch milliseconds. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | integration_state: RobotIntegrationState; | Statement / continuation | Contributes integration_state: RobotIntegrationState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | selectable: boolean; | Statement / continuation | Contributes selectable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | /** Whether the operator selected this robot (selection only, not command authority). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | selected: boolean; | Statement / continuation | Contributes selected: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | source: DataSource \| null; | Statement / continuation | Contributes source: DataSource \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | execution_mode: ExecutionMode \| null; | Statement / continuation | Contributes execution_mode: ExecutionMode \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | paths: RobotPathStatus[]; | Statement / continuation | Contributes paths: RobotPathStatus[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | runtime: RobotRuntimeStatus; | Statement / continuation | Contributes runtime: RobotRuntimeStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | /** GET /api/robots/{robot_id}/capabilities. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | export interface RobotCapabilitiesResponse { | Statement / continuation | Contributes export interface RobotCapabilitiesResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | /** Unix epoch milliseconds. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | integration_state: RobotIntegrationState; | Statement / continuation | Contributes integration_state: RobotIntegrationState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | capabilities: { key: CapabilityKey; support: CapabilitySupport }[]; | Statement / continuation | Contributes capabilities: { key: CapabilityKey; support: CapabilitySupport }[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | /** Runtime capability states from this robot's data source; null without one. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | runtime: CapabilityStatus[] \| null; | Statement / continuation | Contributes runtime: CapabilityStatus[] \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a3ec92b21e96e1"></a>

#### 10.701 Booster_T2/dashboard/frontend/src/types/safety.ts

- Package and format — · typescript · browser / Node.js build. 74 lines.
- Role safety — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Robot-neutral safety status (Stage 24): `GET /api/robots/{robot_id}/safety`.
    3   * Mirror of dashboard/backend/app/models/safety.py. Observation and policy
    4   * presentation only: there is deliberately no combined "safe" value.
    5   */
    6  import type { Freshness, Severity } from "./api";
    7  import type { RobotId } from "./robots";
    8  
    9  /** Where a fact comes from. */
   10  export type FactSource = "POLICY" | "RUNTIME" | "ROBOT" | "UNAVAILABLE";
   11  
   12  /** What a fact says. UNKNOWN is never read as safe, ready or met. */
   13  export type FactStatus = "ALLOWED" | "DENIED" | "MET" | "NOT_MET" | "OK" | "WARNING" | "FAULT" | "INFO" | "UNKNOWN";
   14  
   15  export interface SafetyFact {
   16    key: string;
   17    label: string;
   18    source: FactSource;
   19    status: FactStatus;
   20    /** null when unknown. */
   21    value: string | null;
   22    detail: string;
   23    freshness: Freshness | null;
   24    /** Reported by a simulation (mock feed), not a robot. */
   25    simulated: boolean;
   26  }
   27  
   28  export interface HazardousAction {
   29    action_id: string;
   30    label: string;
   31    hazard: string | null;
   32    /** Dry run only until operator protection exists; never enabled from the dashboard. */
   33    protected: boolean;
   34    modes: string[];
   35    detail: string;
   36  }
   37  
   38  export interface SafetyIssue {
   39    severity: Severity;
   40    code: string;
   41    message: string;
   42    subsystem: string;
   43    source: FactSource;
   44  }
   45  
   46  export interface SafetySummary {
   47    movement_commands: FactStatus;
   48    stop_command: FactStatus;
   49    physical_execution: FactStatus;
   50    hardware_acceptance: string;
   51    unknown_facts: number;
   52    warnings: number;
   53    faults: number;
   54    statement: string;
   55  }
   56  
   57  export interface SafetySnapshot {
   58    robot_id: RobotId;
   59    server_time: number;
   60    name: string;
   61    observation_only: true;
   62    summary: SafetySummary;
   63    command_permissions: SafetyFact[];
   64    stop: SafetyFact;
   65    connection: SafetyFact[];
   66    physical_execution: SafetyFact;
   67    physical_prerequisites: SafetyFact[];
   68    hardware_acceptance: SafetyFact;
   69    robot_prerequisites: SafetyFact[];
   70    robot_reported: SafetyFact[];
   71    hazardous_actions: HazardousAction[];
   72    hazardous_actions_detail: string;
   73    issues: SafetyIssue[];
   74  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Robot-neutral safety status (Stage 24): `GET /api/robots/{robot_id}/safety`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Mirror of dashboard/backend/app/models/safety.py. Observation and policy | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * presentation only: there is deliberately no combined "safe" value. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import type { Freshness, Severity } from "./api"; | Statement / continuation | Contributes import type { Freshness, Severity } from "./api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | /** Where a fact comes from. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | export type FactSource = "POLICY" \| "RUNTIME" \| "ROBOT" \| "UNAVAILABLE"; | Assignment / declaration | Sets or initializes state with export type FactSource = "POLICY" \| "RUNTIME" \| "ROBOT" \| "UNAVAILABLE";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** What a fact says. UNKNOWN is never read as safe, ready or met. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | export type FactStatus = "ALLOWED" \| "DENIED" \| "MET" \| "NOT_MET" \| "OK" \| "WARNING" \| "FAULT" \| "INFO" \| "UNKNOWN"; | Assignment / declaration | Sets or initializes state with export type FactStatus = "ALLOWED" \| "DENIED" \| "MET" \| "NOT_MET" \| "OK" \| "WARNING" \| "FAULT" \| "INFO" \| "UNKNOWN";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | export interface SafetyFact { | Statement / continuation | Contributes export interface SafetyFact { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | source: FactSource; | Statement / continuation | Contributes source: FactSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | status: FactStatus; | Statement / continuation | Contributes status: FactStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | /** null when unknown. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | value: string \| null; | Statement / continuation | Contributes value: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | freshness: Freshness \| null; | Statement / continuation | Contributes freshness: Freshness \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | /** Reported by a simulation (mock feed), not a robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | simulated: boolean; | Statement / continuation | Contributes simulated: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | export interface HazardousAction { | Statement / continuation | Contributes export interface HazardousAction { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | action_id: string; | Statement / continuation | Contributes action_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | hazard: string \| null; | Statement / continuation | Contributes hazard: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | /** Dry run only until operator protection exists; never enabled from the dashboard. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | protected: boolean; | Statement / continuation | Contributes protected: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | modes: string[]; | Statement / continuation | Contributes modes: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | export interface SafetyIssue { | Statement / continuation | Contributes export interface SafetyIssue { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | severity: Severity; | Statement / continuation | Contributes severity: Severity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | code: string; | Statement / continuation | Contributes code: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | subsystem: string; | Statement / continuation | Contributes subsystem: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | source: FactSource; | Statement / continuation | Contributes source: FactSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | export interface SafetySummary { | Statement / continuation | Contributes export interface SafetySummary { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | movement_commands: FactStatus; | Statement / continuation | Contributes movement_commands: FactStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | stop_command: FactStatus; | Statement / continuation | Contributes stop_command: FactStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | physical_execution: FactStatus; | Statement / continuation | Contributes physical_execution: FactStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | hardware_acceptance: string; | Statement / continuation | Contributes hardware_acceptance: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | unknown_facts: number; | Statement / continuation | Contributes unknown_facts: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | warnings: number; | Statement / continuation | Contributes warnings: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | faults: number; | Statement / continuation | Contributes faults: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | statement: string; | Statement / continuation | Contributes statement: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | export interface SafetySnapshot { | Statement / continuation | Contributes export interface SafetySnapshot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | observation_only: true; | Statement / continuation | Contributes observation_only: true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | summary: SafetySummary; | Statement / continuation | Contributes summary: SafetySummary; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | command_permissions: SafetyFact[]; | Statement / continuation | Contributes command_permissions: SafetyFact[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | stop: SafetyFact; | Statement / continuation | Contributes stop: SafetyFact; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | connection: SafetyFact[]; | Statement / continuation | Contributes connection: SafetyFact[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | physical_execution: SafetyFact; | Statement / continuation | Contributes physical_execution: SafetyFact; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | physical_prerequisites: SafetyFact[]; | Statement / continuation | Contributes physical_prerequisites: SafetyFact[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | hardware_acceptance: SafetyFact; | Statement / continuation | Contributes hardware_acceptance: SafetyFact; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | robot_prerequisites: SafetyFact[]; | Statement / continuation | Contributes robot_prerequisites: SafetyFact[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | robot_reported: SafetyFact[]; | Statement / continuation | Contributes robot_reported: SafetyFact[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | hazardous_actions: HazardousAction[]; | Statement / continuation | Contributes hazardous_actions: HazardousAction[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | hazardous_actions_detail: string; | Statement / continuation | Contributes hazardous_actions_detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | issues: SafetyIssue[]; | Statement / continuation | Contributes issues: SafetyIssue[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1dc35c8a69cbe5"></a>

#### 10.702 Booster_T2/dashboard/frontend/src/types/sensors.ts

- Package and format — · typescript · browser / Node.js build. 227 lines.
- Role sensors — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Robot-neutral sensor snapshot (Stage 23): `GET /api/robots/{robot_id}/sensors`.
    3   * Mirror of dashboard/backend/app/models/sensors.py.
    4   *
    5   * Every group is always present and says what it is (state, supported,
    6   * available, reason). Values exist only for LIVE / STALE groups; a missing
    7   * quantity is null, never zero. Nothing here is specific to one robot:
    8   * robot detail lives in `extensions`.
    9   */
   10  import type { Freshness } from "./api";
   11  import type { CapabilitySupport, RobotId } from "./robots";
   12  
   13  export type SensorState =
   14    | "LIVE"
   15    | "STALE"
   16    | "NO_DATA"
   17    | "ERROR"
   18    | "UNAVAILABLE"
   19    | "NOT_REPORTED"
   20    | "INTEGRATION_PENDING"
   21    | "UNSUPPORTED";
   22  
   23  /** DASHBOARD: measured on the computer the dashboard runs on (not the robot). */
   24  export type SensorOrigin = "ROBOT" | "MOCK" | "DASHBOARD" | "NONE";
   25  
   26  export type SensorGroupKey =
   27    | "joints"
   28    | "imu"
   29    | "battery"
   30    | "temperatures"
   31    | "compute"
   32    | "network"
   33    | "odometry"
   34    | "contact"
   35    | "cameras"
   36    | "depth"
   37    | "lidar"
   38    | "audio";
   39  
   40  export const SENSOR_GROUP_KEYS: readonly SensorGroupKey[] = [
   41    "joints",
   42    "imu",
   43    "battery",
   44    "temperatures",
   45    "compute",
   46    "network",
   47    "odometry",
   48    "contact",
   49    "cameras",
   50    "depth",
   51    "lidar",
   52    "audio",
   53  ];
   54  
   55  export interface SensorSource {
   56    key: string;
   57    name: string;
   58    state: SensorState;
   59    rate_hz: number | null;
   60    freshness: Freshness | null;
   61    error: string | null;
   62  }
   63  
   64  export interface Vector3 {
   65    x: number | null;
   66    y: number | null;
   67    z: number | null;
   68    unit: string;
   69  }
   70  
   71  export interface Orientation {
   72    roll: number | null;
   73    pitch: number | null;
   74    yaw: number | null;
   75    unit: "rad";
   76  }
   77  
   78  export interface Quaternion {
   79    w: number | null;
   80    x: number | null;
   81    y: number | null;
   82    z: number | null;
   83  }
   84  
   85  export interface JointReading {
   86    name: string;
   87    index: number | null;
   88    /** Body part from the robot's own layout; null when unknown. */
   89    group: string | null;
   90    /** False: the robot's layout names the joint, but no data was reported for it. */
   91    reported: boolean;
   92    position: number | null;
   93    velocity: number | null;
   94    effort: number | null;
   95    temperature_c: number | null;
   96    extensions: Record<string, unknown>;
   97  }
   98  
   99  export interface JointValues {
  100    joints: JointReading[];
  101    layout: string | null;
  102    expected_count: number | null;
  103    units: Record<string, string>;
  104  }
  105  
  106  export interface ImuValues {
  107    orientation: Orientation | null;
  108    quaternion: Quaternion | null;
  109    angular_velocity: Vector3 | null;
  110    linear_acceleration: Vector3 | null;
  111    frame: string | null;
  112  }
  113  
  114  export interface BatteryValues {
  115    percent: number | null;
  116    voltage_v: number | null;
  117    current_a: number | null;
  118    temperature_c: number | null;
  119    charging: boolean | null;
  120  }
  121  
  122  export interface TemperatureReading {
  123    name: string;
  124    celsius: number;
  125    kind: string;
  126    group: string | null;
  127  }
  128  
  129  export interface TemperatureValues {
  130    readings: TemperatureReading[];
  131    max_c: number | null;
  132    mean_c: number | null;
  133    hottest: string | null;
  134  }
  135  
  136  export interface ComputeValues {
  137    /** Whose load: the robot's computer, or (origin DASHBOARD) the dashboard computer's host name. */
  138    host: string | null;
  139    cpu_percent: number | null;
  140    cpu_cores: number | null;
  141    load_1m: number | null;
  142    memory_percent: number | null;
  143    memory_used_gb: number | null;
  144    memory_total_gb: number | null;
  145    cpu_temperature_c: number | null;
  146    gpu_name: string | null;
  147    gpu_percent: number | null;
  148    gpu_memory_percent: number | null;
  149    gpu_temperature_c: number | null;
  150    /** The dashboard's perception worker, share of one core (100 = one core); null when it is not running. */
  151    perception_cpu_percent: number | null;
  152  }
  153  
  154  export interface NetworkValues {
  155    transport: string;
  156    link: string;
  157    detail: string;
  158  }
  159  
  160  export interface OdometryValues {
  161    x: number | null;
  162    y: number | null;
  163    yaw: number | null;
  164    frame: string | null;
  165    units: Record<string, string>;
  166  }
  167  
  168  export interface ContactValues {
  169    contacts: Record<string, boolean | null>;
  170  }
  171  
  172  export interface DeviceValues {
  173    devices: Record<string, unknown>[];
  174  }
  175  
  176  export interface SensorGroup<V = unknown> {
  177    key: SensorGroupKey;
  178    label: string;
  179    supported: boolean;
  180    available: boolean;
  181    state: SensorState;
  182    freshness: Freshness | null;
  183    /** Wall-clock epoch ms of the newest data; null = unknown. */
  184    timestamp: number | null;
  185    source: string | null;
  186    origin: SensorOrigin;
  187    reason: string;
  188    devices: string[];
  189    extensions: Record<string, unknown>;
  190    values: V | null;
  191  }
  192  
  193  export interface RobotSensor {
  194    key: string;
  195    label: string;
  196    state: SensorState;
  197    value: string | null;
  198    detail: string;
  199    freshness: Freshness | null;
  200    source: string | null;
  201    origin: SensorOrigin;
  202  }
  203  
  204  export interface SensorSnapshot {
  205    /** Robot whose sensors these are (source identity, never the active selection). */
  206    robot_id: RobotId;
  207    server_time: number;
  208    capability: CapabilitySupport;
  209    origin: SensorOrigin;
  210    detail: string;
  211    joints: SensorGroup<JointValues>;
  212    imu: SensorGroup<ImuValues>;
  213    battery: SensorGroup<BatteryValues>;
  214    temperatures: SensorGroup<TemperatureValues>;
  215    compute: SensorGroup<ComputeValues>;
  216    network: SensorGroup<NetworkValues>;
  217    odometry: SensorGroup<OdometryValues>;
  218    contact: SensorGroup<ContactValues>;
  219    cameras: SensorGroup<DeviceValues>;
  220    depth: SensorGroup<DeviceValues>;
  221    lidar: SensorGroup<DeviceValues>;
  222    audio: SensorGroup<DeviceValues>;
  223    robot_specific: RobotSensor[];
  224    sources: SensorSource[];
  225    /** Robot-specific detail keyed by robot id; never required by the page. */
  226    extensions: Record<string, unknown>;
  227  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Robot-neutral sensor snapshot (Stage 23): `GET /api/robots/{robot_id}/sensors`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Mirror of dashboard/backend/app/models/sensors.py. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | * Every group is always present and says what it is (state, supported, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * available, reason). Values exist only for LIVE / STALE groups; a missing | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * quantity is null, never zero. Nothing here is specific to one robot: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * robot detail lives in `extensions`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | import type { Freshness } from "./api"; | Statement / continuation | Contributes import type { Freshness } from "./api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import type { CapabilitySupport, RobotId } from "./robots"; | Statement / continuation | Contributes import type { CapabilitySupport, RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | export type SensorState = | Statement / continuation | Contributes export type SensorState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | \| "LIVE" | Statement / continuation | Contributes \| "LIVE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | \| "STALE" | Statement / continuation | Contributes \| "STALE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | \| "NO_DATA" | Statement / continuation | Contributes \| "NO_DATA" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | \| "ERROR" | Statement / continuation | Contributes \| "ERROR" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | \| "UNAVAILABLE" | Statement / continuation | Contributes \| "UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | \| "NOT_REPORTED" | Statement / continuation | Contributes \| "NOT_REPORTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | \| "INTEGRATION_PENDING" | Statement / continuation | Contributes \| "INTEGRATION_PENDING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | \| "UNSUPPORTED"; | Statement / continuation | Contributes \| "UNSUPPORTED"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | /** DASHBOARD: measured on the computer the dashboard runs on (not the robot). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | export type SensorOrigin = "ROBOT" \| "MOCK" \| "DASHBOARD" \| "NONE"; | Assignment / declaration | Sets or initializes state with export type SensorOrigin = "ROBOT" \| "MOCK" \| "DASHBOARD" \| "NONE";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | export type SensorGroupKey = | Statement / continuation | Contributes export type SensorGroupKey = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | \| "joints" | Statement / continuation | Contributes \| "joints" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | \| "imu" | Statement / continuation | Contributes \| "imu" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | \| "battery" | Statement / continuation | Contributes \| "battery" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | \| "temperatures" | Statement / continuation | Contributes \| "temperatures" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | \| "compute" | Statement / continuation | Contributes \| "compute" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | \| "network" | Statement / continuation | Contributes \| "network" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | \| "odometry" | Statement / continuation | Contributes \| "odometry" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | \| "contact" | Statement / continuation | Contributes \| "contact" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | \| "cameras" | Statement / continuation | Contributes \| "cameras" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | \| "depth" | Statement / continuation | Contributes \| "depth" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | \| "lidar" | Statement / continuation | Contributes \| "lidar" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | \| "audio"; | Statement / continuation | Contributes \| "audio"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | export const SENSOR_GROUP_KEYS: readonly SensorGroupKey[] = [ | Assignment / declaration | Sets or initializes state with export const SENSOR_GROUP_KEYS: readonly SensorGroupKey[] = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | "joints", | Statement / continuation | Contributes "joints", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "imu", | Statement / continuation | Contributes "imu", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "battery", | Statement / continuation | Contributes "battery", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "temperatures", | Statement / continuation | Contributes "temperatures", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "compute", | Statement / continuation | Contributes "compute", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "network", | Statement / continuation | Contributes "network", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "odometry", | Statement / continuation | Contributes "odometry", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "contact", | Statement / continuation | Contributes "contact", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | "cameras", | Statement / continuation | Contributes "cameras", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | "depth", | Statement / continuation | Contributes "depth", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "lidar", | Statement / continuation | Contributes "lidar", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "audio", | Statement / continuation | Contributes "audio", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | export interface SensorSource { | Statement / continuation | Contributes export interface SensorSource { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | state: SensorState; | Statement / continuation | Contributes state: SensorState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | rate_hz: number \| null; | Statement / continuation | Contributes rate_hz: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | freshness: Freshness \| null; | Statement / continuation | Contributes freshness: Freshness \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | error: string \| null; | Statement / continuation | Contributes error: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | export interface Vector3 { | Statement / continuation | Contributes export interface Vector3 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | x: number \| null; | Statement / continuation | Contributes x: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | y: number \| null; | Statement / continuation | Contributes y: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | z: number \| null; | Statement / continuation | Contributes z: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | unit: string; | Statement / continuation | Contributes unit: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | export interface Orientation { | Statement / continuation | Contributes export interface Orientation { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | roll: number \| null; | Statement / continuation | Contributes roll: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | pitch: number \| null; | Statement / continuation | Contributes pitch: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | yaw: number \| null; | Statement / continuation | Contributes yaw: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | unit: "rad"; | Statement / continuation | Contributes unit: "rad"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | export interface Quaternion { | Statement / continuation | Contributes export interface Quaternion { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | w: number \| null; | Statement / continuation | Contributes w: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | x: number \| null; | Statement / continuation | Contributes x: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | y: number \| null; | Statement / continuation | Contributes y: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | z: number \| null; | Statement / continuation | Contributes z: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | export interface JointReading { | Statement / continuation | Contributes export interface JointReading { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | index: number \| null; | Statement / continuation | Contributes index: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | /** Body part from the robot's own layout; null when unknown. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | group: string \| null; | Statement / continuation | Contributes group: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | /** False: the robot's layout names the joint, but no data was reported for it. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | reported: boolean; | Statement / continuation | Contributes reported: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | position: number \| null; | Statement / continuation | Contributes position: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | velocity: number \| null; | Statement / continuation | Contributes velocity: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | effort: number \| null; | Statement / continuation | Contributes effort: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | temperature_c: number \| null; | Statement / continuation | Contributes temperature_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | export interface JointValues { | Statement / continuation | Contributes export interface JointValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | joints: JointReading[]; | Statement / continuation | Contributes joints: JointReading[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | layout: string \| null; | Statement / continuation | Contributes layout: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | expected_count: number \| null; | Statement / continuation | Contributes expected_count: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | units: Record&lt;string, string&gt;; | Statement / continuation | Contributes units: Record&lt;string, string&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | export interface ImuValues { | Statement / continuation | Contributes export interface ImuValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | orientation: Orientation \| null; | Statement / continuation | Contributes orientation: Orientation \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | quaternion: Quaternion \| null; | Statement / continuation | Contributes quaternion: Quaternion \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | angular_velocity: Vector3 \| null; | Statement / continuation | Contributes angular_velocity: Vector3 \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | linear_acceleration: Vector3 \| null; | Statement / continuation | Contributes linear_acceleration: Vector3 \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | frame: string \| null; | Statement / continuation | Contributes frame: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | export interface BatteryValues { | Statement / continuation | Contributes export interface BatteryValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | percent: number \| null; | Statement / continuation | Contributes percent: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | voltage_v: number \| null; | Statement / continuation | Contributes voltage_v: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | current_a: number \| null; | Statement / continuation | Contributes current_a: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | temperature_c: number \| null; | Statement / continuation | Contributes temperature_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | charging: boolean \| null; | Statement / continuation | Contributes charging: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | export interface TemperatureReading { | Statement / continuation | Contributes export interface TemperatureReading { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | celsius: number; | Statement / continuation | Contributes celsius: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | kind: string; | Statement / continuation | Contributes kind: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | group: string \| null; | Statement / continuation | Contributes group: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | export interface TemperatureValues { | Statement / continuation | Contributes export interface TemperatureValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | readings: TemperatureReading[]; | Statement / continuation | Contributes readings: TemperatureReading[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | max_c: number \| null; | Statement / continuation | Contributes max_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | mean_c: number \| null; | Statement / continuation | Contributes mean_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | hottest: string \| null; | Statement / continuation | Contributes hottest: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | export interface ComputeValues { | Statement / continuation | Contributes export interface ComputeValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | /** Whose load: the robot's computer, or (origin DASHBOARD) the dashboard computer's host name. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | host: string \| null; | Statement / continuation | Contributes host: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | cpu_percent: number \| null; | Statement / continuation | Contributes cpu_percent: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | cpu_cores: number \| null; | Statement / continuation | Contributes cpu_cores: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | load_1m: number \| null; | Statement / continuation | Contributes load_1m: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | memory_percent: number \| null; | Statement / continuation | Contributes memory_percent: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | memory_used_gb: number \| null; | Statement / continuation | Contributes memory_used_gb: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | memory_total_gb: number \| null; | Statement / continuation | Contributes memory_total_gb: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | cpu_temperature_c: number \| null; | Statement / continuation | Contributes cpu_temperature_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | gpu_name: string \| null; | Statement / continuation | Contributes gpu_name: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | gpu_percent: number \| null; | Statement / continuation | Contributes gpu_percent: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | gpu_memory_percent: number \| null; | Statement / continuation | Contributes gpu_memory_percent: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | gpu_temperature_c: number \| null; | Statement / continuation | Contributes gpu_temperature_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | /** The dashboard's perception worker, share of one core (100 = one core); null when it is not running. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | perception_cpu_percent: number \| null; | Statement / continuation | Contributes perception_cpu_percent: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | export interface NetworkValues { | Statement / continuation | Contributes export interface NetworkValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | transport: string; | Statement / continuation | Contributes transport: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | link: string; | Statement / continuation | Contributes link: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | export interface OdometryValues { | Statement / continuation | Contributes export interface OdometryValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | x: number \| null; | Statement / continuation | Contributes x: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | y: number \| null; | Statement / continuation | Contributes y: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | yaw: number \| null; | Statement / continuation | Contributes yaw: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | frame: string \| null; | Statement / continuation | Contributes frame: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | units: Record&lt;string, string&gt;; | Statement / continuation | Contributes units: Record&lt;string, string&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | export interface ContactValues { | Statement / continuation | Contributes export interface ContactValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | contacts: Record&lt;string, boolean \| null&gt;; | Statement / continuation | Contributes contacts: Record&lt;string, boolean \| null&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | export interface DeviceValues { | Statement / continuation | Contributes export interface DeviceValues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | devices: Record&lt;string, unknown&gt;[]; | Statement / continuation | Contributes devices: Record&lt;string, unknown&gt;[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | export interface SensorGroup&lt;V = unknown&gt; { | Assignment / declaration | Sets or initializes state with export interface SensorGroup&lt;V = unknown&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 177 | key: SensorGroupKey; | Statement / continuation | Contributes key: SensorGroupKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | supported: boolean; | Statement / continuation | Contributes supported: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | state: SensorState; | Statement / continuation | Contributes state: SensorState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | freshness: Freshness \| null; | Statement / continuation | Contributes freshness: Freshness \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | /** Wall-clock epoch ms of the newest data; null = unknown. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | timestamp: number \| null; | Statement / continuation | Contributes timestamp: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | source: string \| null; | Statement / continuation | Contributes source: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | origin: SensorOrigin; | Statement / continuation | Contributes origin: SensorOrigin; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | reason: string; | Statement / continuation | Contributes reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | devices: string[]; | Statement / continuation | Contributes devices: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | values: V \| null; | Statement / continuation | Contributes values: V \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | export interface RobotSensor { | Statement / continuation | Contributes export interface RobotSensor { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | state: SensorState; | Statement / continuation | Contributes state: SensorState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | value: string \| null; | Statement / continuation | Contributes value: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | freshness: Freshness \| null; | Statement / continuation | Contributes freshness: Freshness \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | source: string \| null; | Statement / continuation | Contributes source: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | origin: SensorOrigin; | Statement / continuation | Contributes origin: SensorOrigin; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | export interface SensorSnapshot { | Statement / continuation | Contributes export interface SensorSnapshot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | /** Robot whose sensors these are (source identity, never the active selection). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 206 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | capability: CapabilitySupport; | Statement / continuation | Contributes capability: CapabilitySupport; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | origin: SensorOrigin; | Statement / continuation | Contributes origin: SensorOrigin; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | joints: SensorGroup&lt;JointValues&gt;; | Statement / continuation | Contributes joints: SensorGroup&lt;JointValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | imu: SensorGroup&lt;ImuValues&gt;; | Statement / continuation | Contributes imu: SensorGroup&lt;ImuValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | battery: SensorGroup&lt;BatteryValues&gt;; | Statement / continuation | Contributes battery: SensorGroup&lt;BatteryValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | temperatures: SensorGroup&lt;TemperatureValues&gt;; | Statement / continuation | Contributes temperatures: SensorGroup&lt;TemperatureValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | compute: SensorGroup&lt;ComputeValues&gt;; | Statement / continuation | Contributes compute: SensorGroup&lt;ComputeValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | network: SensorGroup&lt;NetworkValues&gt;; | Statement / continuation | Contributes network: SensorGroup&lt;NetworkValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | odometry: SensorGroup&lt;OdometryValues&gt;; | Statement / continuation | Contributes odometry: SensorGroup&lt;OdometryValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | contact: SensorGroup&lt;ContactValues&gt;; | Statement / continuation | Contributes contact: SensorGroup&lt;ContactValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | cameras: SensorGroup&lt;DeviceValues&gt;; | Statement / continuation | Contributes cameras: SensorGroup&lt;DeviceValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | depth: SensorGroup&lt;DeviceValues&gt;; | Statement / continuation | Contributes depth: SensorGroup&lt;DeviceValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | lidar: SensorGroup&lt;DeviceValues&gt;; | Statement / continuation | Contributes lidar: SensorGroup&lt;DeviceValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | audio: SensorGroup&lt;DeviceValues&gt;; | Statement / continuation | Contributes audio: SensorGroup&lt;DeviceValues&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | robot_specific: RobotSensor[]; | Statement / continuation | Contributes robot_specific: RobotSensor[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | sources: SensorSource[]; | Statement / continuation | Contributes sources: SensorSource[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | /** Robot-specific detail keyed by robot id; never required by the page. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 226 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f9e13df749a991"></a>

#### 10.703 Booster_T2/dashboard/frontend/src/types/uiStates.ts

- Package and format — · typescript · browser / Node.js build. 34 lines.
- Role uiStates — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * UI state vocabularies locked in Stage 01 (docs/stage01_dashboard_architecture.md).
    3   * Colours come from toneFor() in utils/status.ts and the --state-* tokens.
    4   */
    5  
    6  /** Connection state of a link or a robot (Stage 01 section 11). */
    7  export type ConnectionState =
    8    | "OFFLINE"
    9    | "CONNECTING"
   10    | "CONNECTED"
   11    | "RECONNECTING"
   12    | "DEGRADED"
   13    | "STALE"
   14    | "ERROR";
   15  
   16  /** What a capability-dependent panel shows (Stage 01 section 9). */
   17  export type CapabilityUiState =
   18    | "AVAILABLE"
   19    | "DRY_RUN"
   20    | "UNAVAILABLE"
   21    | "OFFLINE"
   22    | "UNSUPPORTED"
   23    | "INTEGRATION_PENDING"
   24    | "TEST_LATER";
   25  
   26  export const CAPABILITY_UI_STATES: Record<CapabilityUiState, { label: string; description: string }> = {
   27    AVAILABLE: { label: "Available", description: "Supported and usable now" },
   28    DRY_RUN: { label: "Dry run", description: "Supported; requests are validated only, nothing is sent to the robot" },
   29    UNAVAILABLE: { label: "Unavailable", description: "Supported, but not usable now (stale, not configured)" },
   30    OFFLINE: { label: "Offline", description: "Robot or link is down" },
   31    UNSUPPORTED: { label: "Unsupported", description: "This robot does not have this function" },
   32    INTEGRATION_PENDING: { label: "Integration pending", description: "The robot has it; the dashboard does not integrate it yet" },
   33    TEST_LATER: { label: "Test later", description: "Implemented, not yet tested on hardware" },
   34  };
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * UI state vocabularies locked in Stage 01 (docs/stage01_dashboard_architecture.md). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Colours come from toneFor() in utils/status.ts and the --state-* tokens. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | /** Connection state of a link or a robot (Stage 01 section 11). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | export type ConnectionState = | Statement / continuation | Contributes export type ConnectionState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | \| "OFFLINE" | Statement / continuation | Contributes \| "OFFLINE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | \| "CONNECTING" | Statement / continuation | Contributes \| "CONNECTING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | \| "CONNECTED" | Statement / continuation | Contributes \| "CONNECTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | \| "RECONNECTING" | Statement / continuation | Contributes \| "RECONNECTING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | \| "DEGRADED" | Statement / continuation | Contributes \| "DEGRADED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | \| "STALE" | Statement / continuation | Contributes \| "STALE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | \| "ERROR"; | Statement / continuation | Contributes \| "ERROR"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | /** What a capability-dependent panel shows (Stage 01 section 9). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | export type CapabilityUiState = | Statement / continuation | Contributes export type CapabilityUiState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | \| "AVAILABLE" | Statement / continuation | Contributes \| "AVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | \| "DRY_RUN" | Statement / continuation | Contributes \| "DRY_RUN" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | \| "UNAVAILABLE" | Statement / continuation | Contributes \| "UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | \| "OFFLINE" | Statement / continuation | Contributes \| "OFFLINE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | \| "UNSUPPORTED" | Statement / continuation | Contributes \| "UNSUPPORTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | \| "INTEGRATION_PENDING" | Statement / continuation | Contributes \| "INTEGRATION_PENDING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | \| "TEST_LATER"; | Statement / continuation | Contributes \| "TEST_LATER"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | export const CAPABILITY_UI_STATES: Record&lt;CapabilityUiState, { label: string; description: string }&gt; = { | Assignment / declaration | Sets or initializes state with export const CAPABILITY_UI_STATES: Record&lt;CapabilityUiState, { label: string; description: string }&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | AVAILABLE: { label: "Available", description: "Supported and usable now" }, | Statement / continuation | Contributes AVAILABLE: { label: "Available", description: "Supported and usable now" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | DRY_RUN: { label: "Dry run", description: "Supported; requests are validated only, nothing is sent to the robot" }, | Statement / continuation | Contributes DRY_RUN: { label: "Dry run", description: "Supported; requests are validated only, nothing is sent to the robot" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | UNAVAILABLE: { label: "Unavailable", description: "Supported, but not usable now (stale, not configured)" }, | Call, signature or argument list | Uses now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | now |
| 30 | OFFLINE: { label: "Offline", description: "Robot or link is down" }, | Statement / continuation | Contributes OFFLINE: { label: "Offline", description: "Robot or link is down" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | UNSUPPORTED: { label: "Unsupported", description: "This robot does not have this function" }, | Statement / continuation | Contributes UNSUPPORTED: { label: "Unsupported", description: "This robot does not have this function" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | INTEGRATION_PENDING: { label: "Integration pending", description: "The robot has it; the dashboard does not integrate it yet" }, | Statement / continuation | Contributes INTEGRATION_PENDING: { label: "Integration pending", description: "The robot has it; the dashboard does not integrate it yet" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | TEST_LATER: { label: "Test later", description: "Implemented, not yet tested on hardware" }, | Statement / continuation | Contributes TEST_LATER: { label: "Test later", description: "Implemented, not yet tested on hardware" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1fc4fa0b9c63e0"></a>

#### 10.704 Booster_T2/dashboard/frontend/src/utils/backoff.ts

- Package and format — · typescript · browser / Node.js build. 10 lines.
- Role backoff — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /** Exponential reconnect delay with jitter: 1 s, 2 s, 4 s ... capped at 15 s. */
    2  export const BACKOFF_BASE_MS = 1000;
    3  export const BACKOFF_MAX_MS = 15000;
    4  
    5  export function backoffDelay(attempt: number, random: () => number = Math.random): number {
    6    const exp = Math.min(BACKOFF_MAX_MS, BACKOFF_BASE_MS * 2 ** Math.max(0, attempt - 1));
    7    // +/-20% jitter so several open tabs do not reconnect in lockstep.
    8    const jitter = 0.8 + 0.4 * random();
    9    return Math.round(Math.min(BACKOFF_MAX_MS, exp * jitter));
   10  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** Exponential reconnect delay with jitter: 1 s, 2 s, 4 s ... capped at 15 s. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | export const BACKOFF_BASE_MS = 1000; | Assignment / declaration | Sets or initializes state with export const BACKOFF_BASE_MS = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 3 | export const BACKOFF_MAX_MS = 15000; | Assignment / declaration | Sets or initializes state with export const BACKOFF_MAX_MS = 15000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | export function backoffDelay(attempt: number, random: () =&gt; number = Math.random): number { | Type, namespace or function declaration | Introduces export function backoffDelay(attempt: number, random: () =&gt; number = Math.random): number {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 | const exp = Math.min(BACKOFF_MAX_MS, BACKOFF_BASE_MS * 2 ** Math.max(0, attempt - 1)); | Assignment / declaration | Sets or initializes state with const exp = Math.min(BACKOFF_MAX_MS, BACKOFF_BASE_MS * 2 ** Math.max(0, attempt - 1));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 7 | // +/-20% jitter so several open tabs do not reconnect in lockstep. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | const jitter = 0.8 + 0.4 * random(); | Assignment / declaration | Sets or initializes state with const jitter = 0.8 + 0.4 * random();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 | return Math.round(Math.min(BACKOFF_MAX_MS, exp * jitter)); | Control transfer | Executes return Math.round(Math.min(BACKOFF_MAX_MS, exp * jitter)); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-52c2294b01a39f"></a>

#### 10.705 Booster_T2/dashboard/frontend/src/utils/cameraGroups.test.ts

- Package and format — · typescript · browser / Node.js build. 24 lines.
- Role cameraGroups.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  import { describe, expect, it } from "vitest";
    2  import type { CameraStream } from "@/types/cameras";
    3  import { cameraGroups } from "./cameraGroups";
    4  
    5  const s = (camera: string, position: string, kind: string): CameraStream => ({
    6    key: `${camera}_${kind}`, label: `${camera} (${kind})`, kind, topic: `/camera/${camera}/${kind}`, camera,
    7    camera_label: `${camera} camera`, position, state: "LIVE", detail: "", fps: 30, age_ms: 0, width: 640, height: 480,
    8    encoding: null, media: "COMPRESSED", frame_url: "", stream_url: null,
    9  });
   10  
   11  describe("cameraGroups", () => {
   12    it("puts head before waist before others, colour before depth", () => {
   13      const groups = cameraGroups([s("front", "other", "color"), s("waist", "waist", "depth"), s("head", "head", "depth"), s("waist", "waist", "color"), s("head", "head", "color")]);
   14      expect(groups.map((g) => g.map((x) => x.key))).toEqual([
   15        ["head_color", "head_depth"],
   16        ["waist_color", "waist_depth"],
   17        ["front_color"],
   18      ]);
   19    });
   20  
   21    it("is empty without streams", () => {
   22      expect(cameraGroups([])).toEqual([]);
   23    });
   24  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import type { CameraStream } from "@/types/cameras"; | Statement / continuation | Contributes import type { CameraStream } from "@/types/cameras"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { cameraGroups } from "./cameraGroups"; | Statement / continuation | Contributes import { cameraGroups } from "./cameraGroups"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const s = (camera: string, position: string, kind: string): CameraStream =&gt; ({ | Assignment / declaration | Sets or initializes state with const s = (camera: string, position: string, kind: string): CameraStream =&gt; ({. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 6 | key: `${camera}_${kind}`, label: `${camera} (${kind})`, kind, topic: `/camera/${camera}/${kind}`, camera, | Statement / continuation | Contributes key: `${camera}_${kind}`, label: `${camera} (${kind})`, kind, topic: `/camera/${camera}/${kind}`, camera, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | camera_label: `${camera} camera`, position, state: "LIVE", detail: "", fps: 30, age_ms: 0, width: 640, height: 480, | Statement / continuation | Contributes camera_label: `${camera} camera`, position, state: "LIVE", detail: "", fps: 30, age_ms: 0, width: 640, height: 480, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | encoding: null, media: "COMPRESSED", frame_url: "", stream_url: null, | Statement / continuation | Contributes encoding: null, media: "COMPRESSED", frame_url: "", stream_url: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | describe("cameraGroups", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 12 | it("puts head before waist before others, colour before depth", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 13 | const groups = cameraGroups([s("front", "other", "color"), s("waist", "waist", "depth"), s("head", "head", "depth"), s("waist", "waist", "color"), s("head", "head", "color")]); | Assignment / declaration | Sets or initializes state with const groups = cameraGroups([s("front", "other", "color"), s("waist", "waist", "depth"), s("head", "head", "depth"), s("waist", "waist", "color"…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | expect(groups.map((g) =&gt; g.map((x) =&gt; x.key))).toEqual([ | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 15 | ["head_color", "head_depth"], | Statement / continuation | Contributes ["head_color", "head_depth"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ["waist_color", "waist_depth"], | Statement / continuation | Contributes ["waist_color", "waist_depth"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ["front_color"], | Statement / continuation | Contributes ["front_color"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ]); | Statement / continuation | Contributes ]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | it("is empty without streams", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 22 | expect(cameraGroups([])).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 23 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f0c953c7a7def5"></a>

#### 10.706 Booster_T2/dashboard/frontend/src/utils/cameraGroups.ts

- Package and format — · typescript · browser / Node.js build. 19 lines.
- Role cameraGroups — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  import type { CameraStream } from "@/types/cameras";
    2  
    3  const POSITION_ORDER: Record<string, number> = { head: 0, waist: 1 };
    4  
    5  /**
    6   * The robot's streams grouped into cameras for the Teleop slots: head first,
    7   * then waist, then any other camera; colour before depth within a camera.
    8   */
    9  export function cameraGroups(streams: CameraStream[]): CameraStream[][] {
   10    const byCamera = new Map<string, CameraStream[]>();
   11    for (const s of streams) {
   12      const id = s.camera || s.key;
   13      byCamera.set(id, [...(byCamera.get(id) ?? []), s]);
   14    }
   15    const rank = (group: CameraStream[]) => POSITION_ORDER[group[0]!.position] ?? 2;
   16    return [...byCamera.values()]
   17      .map((group) => [...group].sort((a, b) => Number(a.kind !== "color") - Number(b.kind !== "color")))
   18      .sort((a, b) => rank(a) - rank(b));
   19  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { CameraStream } from "@/types/cameras"; | Statement / continuation | Contributes import type { CameraStream } from "@/types/cameras"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | const POSITION_ORDER: Record&lt;string, number&gt; = { head: 0, waist: 1 }; | Assignment / declaration | Sets or initializes state with const POSITION_ORDER: Record&lt;string, number&gt; = { head: 0, waist: 1 };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * The robot's streams grouped into cameras for the Teleop slots: head first, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * then waist, then any other camera; colour before depth within a camera. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | export function cameraGroups(streams: CameraStream[]): CameraStream[][] { | Type, namespace or function declaration | Introduces export function cameraGroups(streams: CameraStream[]): CameraStream[][] {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | const byCamera = new Map&lt;string, CameraStream[]&gt;(); | Assignment / declaration | Sets or initializes state with const byCamera = new Map&lt;string, CameraStream[]&gt;();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | for (const s of streams) { | Branch, loop or handler | Controls the following block with for (const s of streams) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | const id = s.camera \|\| s.key; | Assignment / declaration | Sets or initializes state with const id = s.camera \|\| s.key;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | byCamera.set(id, [...(byCamera.get(id) ?? []), s]); | Call, signature or argument list | Uses byCamera.set in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | byCamera.set |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | const rank = (group: CameraStream[]) =&gt; POSITION_ORDER[group[0]!.position] ?? 2; | Assignment / declaration | Sets or initializes state with const rank = (group: CameraStream[]) =&gt; POSITION_ORDER[group[0]!.position] ?? 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | return [...byCamera.values()] | Control transfer | Executes return [...byCamera.values()] to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 | .map((group) =&gt; [...group].sort((a, b) =&gt; Number(a.kind !== "color") - Number(b.kind !== "color"))) | Call, signature or argument list | Uses .map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .map |
| 18 | .sort((a, b) =&gt; rank(a) - rank(b)); | Call, signature or argument list | Uses .sort in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .sort |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6f55d5651ed39d"></a>

#### 10.707 Booster_T2/dashboard/frontend/src/utils/capabilityAvailability.ts

- Package and format — · typescript · browser / Node.js build. 138 lines.
- Role capabilityAvailability — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Availability of one command capability (teleop, motions) for display.
    3   * Pure mapping of the active robot's Stage 10/11 health: the capability's
    4   * support and path come from `health.capabilities`, whether commands are
    5   * accepted now from `runtime.commands_enabled` (the backend's guard). Stage 13
    6   * introduced it for Teleop; Stage 15 shares it with Motions.
    7   */
    8  import type { ExecutionMode } from "@/types/common";
    9  import { commandPermission, type CommandKind, type RobotHealthSnapshot } from "@/types/health";
   10  import type { CapabilityKey } from "@/types/robots";
   11  import type { Tone } from "./status";
   12  
   13  export type AvailabilityState =
   14    | "AVAILABLE"
   15    | "COMMANDS_DISABLED"
   16    | "RUNTIME_UNAVAILABLE"
   17    | "OFFLINE"
   18    | "CONNECTING"
   19    | "RECONNECTING"
   20    | "DEGRADED"
   21    | "STALE"
   22    | "ERROR"
   23    | "UNSUPPORTED"
   24    | "INTEGRATION_PENDING"
   25    | "TEST_LATER"
   26    | "UNKNOWN";
   27  
   28  export interface CapabilityAvailability {
   29    state: AvailabilityState;
   30    label: string;
   31    tone: Tone;
   32    /** One line for the operator: why, or what works. */
   33    reason: string;
   34    /** The active robot has a dashboard path for this capability. */
   35    hasPath: boolean;
   36    /** The backend accepts this capability's commands now. */
   37    canCommand: boolean;
   38  }
   39  
   40  /** How a capability is worded. */
   41  export interface CapabilityWording {
   42    key: CapabilityKey;
   43    /** The backend command kind this page sends (Stage 21): teleop "movement", motions "software". */
   44    kind: CommandKind;
   45    /** "teleop", "motions": in "does not support …", "… integration is pending". */
   46    name: string;
   47    /** "teleop requests", "motion requests". */
   48    requests: string;
   49    /** What an accepted command does in this execution mode. */
   50    accepted: (mode: ExecutionMode | null) => string;
   51  }
   52  
   53  const LOOK: Record<AvailabilityState, { label: string; tone: Tone }> = {
   54    AVAILABLE: { label: "Available", tone: "ok" },
   55    COMMANDS_DISABLED: { label: "Commands disabled", tone: "warn" },
   56    RUNTIME_UNAVAILABLE: { label: "Runtime unavailable", tone: "neutral" },
   57    OFFLINE: { label: "Offline", tone: "neutral" },
   58    CONNECTING: { label: "Connecting", tone: "info" },
   59    RECONNECTING: { label: "Reconnecting", tone: "warn" },
   60    DEGRADED: { label: "Degraded", tone: "warn" },
   61    STALE: { label: "Stale", tone: "stale" },
   62    ERROR: { label: "Error", tone: "error" },
   63    UNSUPPORTED: { label: "Unsupported", tone: "neutral" },
   64    INTEGRATION_PENDING: { label: "Integration pending", tone: "pending" },
   65    TEST_LATER: { label: "Test later", tone: "info" },
   66    UNKNOWN: { label: "Unknown", tone: "neutral" },
   67  };
   68  
   69  function make(state: AvailabilityState, reason: string, hasPath: boolean, canCommand: boolean): CapabilityAvailability {
   70    return { state, ...LOOK[state], reason, hasPath, canCommand };
   71  }
   72  
   73  /**
   74   * Order: no health, capability support (unsupported / integration pending /
   75   * test later: no path), path missing, stale status, runtime not running,
   76   * connection not CONNECTED, commands refused, available.
   77   */
   78  export function capabilityAvailability(
   79    health: RobotHealthSnapshot | null,
   80    stale: string | null,
   81    wording: CapabilityWording,
   82  ): CapabilityAvailability {
   83    if (!health) return make("UNKNOWN", stale ?? "Waiting for the robot status", false, false);
   84    const cap = health.capabilities.find((c) => c.key === wording.key);
   85    const name = health.name;
   86    if (!cap || cap.support === "unsupported") return make("UNSUPPORTED", `${name} does not support ${wording.name}`, false, false);
   87    if (cap.support === "integration_pending") {
   88      return make("INTEGRATION_PENDING", `${name}: ${wording.name} integration is pending. The dashboard has no command path for this robot yet.`, false, false);
   89    }
   90    // Implemented, not hardware-tested: usable in software when its path exists (Stage 19); the TEST LATER badge says so.
   91    if (cap.support === "test_later" && cap.available !== true) {
   92      return make("TEST_LATER", `${name}: ${wording.name} is implemented but not hardware-tested`, false, false);
   93    }
   94  
   95    const r = health.runtime;
   96    const running = r.runtime_state === "RUNNING";
   97    if (cap.available !== true) return make(running ? "COMMANDS_DISABLED" : "RUNTIME_UNAVAILABLE", cap.detail, false, false);
   98    if (stale) return make("UNKNOWN", `${stale}: commands are not sent until the status is current`, true, false);
   99    // The backend decides (Stage 21 command policy); nothing here re-derives permission from the link.
  100    const permission = commandPermission(r, wording.kind);
  101    if (permission.allowed) {
  102      const link = running && r.connection_state === "CONNECTED" ? "" : ` (robot ${running ? r.connection_state.toLowerCase() : `runtime ${r.runtime_state.toLowerCase()}`}${wording.kind === "software" ? ": software only" : "; local command path ready"})`;
  103      return make("AVAILABLE", `${name} accepts ${wording.requests}; ${wording.accepted(r.execution_mode)}${link}`, true, true);
  104    }
  105    const why = permission.message ?? "commands are not accepted now";
  106    if (!running) return make("RUNTIME_UNAVAILABLE", why, true, false);
  107    if (r.connection_state !== "CONNECTED") return make(r.connection_state, `${health.detail}; ${why}`, true, false);
  108    return make("COMMANDS_DISABLED", why, true, false);
  109  }
  110  
  111  export interface ExecutionBadge {
  112    key: string;
  113    label: string;
  114    tone: Tone;
  115    title: string;
  116  }
  117  
  118  /** MOCK / DRY RUN / TEST LATER / PHYSICAL DISABLED, from the backend's execution facts. */
  119  export function executionBadges(health: RobotHealthSnapshot | null, key: CapabilityKey = "teleop"): ExecutionBadge[] {
  120    if (!health) return [];
  121    const r = health.runtime;
  122    const badges: ExecutionBadge[] = [];
  123    if (r.execution_mode === "MOCK") {
  124      badges.push({ key: "mock", label: "MOCK", tone: "mock", title: "The backend serves the mock robot feed; no robot moves" });
  125    } else if (r.execution_mode === "DRY_RUN") {
  126      badges.push({ key: "dry", label: "DRY RUN", tone: "dryrun", title: "Requests are validated only; nothing executes physically" });
  127    }
  128    if (r.execution_mode === "PHYSICAL") {
  129      badges.push({ key: "physical", label: "SDK EXECUTION", tone: "warn", title: "Motion requests use the configured SDK hardware path; the robot reports acknowledgement or failure" });
  130    }
  131    if (health.capabilities.find((c) => c.key === key)?.support === "test_later") {
  132      badges.push({ key: "later", label: "TEST LATER", tone: "info", title: "Implemented, not hardware-tested" });
  133    }
  134    if (!r.physical_commands_enabled) {
  135      badges.push({ key: "physical-disabled", label: "PHYSICAL DISABLED", tone: "neutral", title: "Physical execution is disabled for this robot" });
  136    }
  137    return badges;
  138  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Availability of one command capability (teleop, motions) for display. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Pure mapping of the active robot's Stage 10/11 health: the capability's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * support and path come from `health.capabilities`, whether commands are | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * accepted now from `runtime.commands_enabled` (the backend's guard). Stage 13 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * introduced it for Teleop; Stage 15 shares it with Motions. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | import type { ExecutionMode } from "@/types/common"; | Statement / continuation | Contributes import type { ExecutionMode } from "@/types/common"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { commandPermission, type CommandKind, type RobotHealthSnapshot } from "@/types/health"; | Statement / continuation | Contributes import { commandPermission, type CommandKind, type RobotHealthSnapshot } from "@/types/health"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import type { CapabilityKey } from "@/types/robots"; | Statement / continuation | Contributes import type { CapabilityKey } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import type { Tone } from "./status"; | Statement / continuation | Contributes import type { Tone } from "./status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | export type AvailabilityState = | Statement / continuation | Contributes export type AvailabilityState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | \| "AVAILABLE" | Statement / continuation | Contributes \| "AVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | \| "COMMANDS_DISABLED" | Statement / continuation | Contributes \| "COMMANDS_DISABLED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | \| "RUNTIME_UNAVAILABLE" | Statement / continuation | Contributes \| "RUNTIME_UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | \| "OFFLINE" | Statement / continuation | Contributes \| "OFFLINE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | \| "CONNECTING" | Statement / continuation | Contributes \| "CONNECTING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | \| "RECONNECTING" | Statement / continuation | Contributes \| "RECONNECTING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | \| "DEGRADED" | Statement / continuation | Contributes \| "DEGRADED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | \| "STALE" | Statement / continuation | Contributes \| "STALE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | \| "ERROR" | Statement / continuation | Contributes \| "ERROR" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | \| "UNSUPPORTED" | Statement / continuation | Contributes \| "UNSUPPORTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | \| "INTEGRATION_PENDING" | Statement / continuation | Contributes \| "INTEGRATION_PENDING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | \| "TEST_LATER" | Statement / continuation | Contributes \| "TEST_LATER" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | \| "UNKNOWN"; | Statement / continuation | Contributes \| "UNKNOWN"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | export interface CapabilityAvailability { | Statement / continuation | Contributes export interface CapabilityAvailability { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | state: AvailabilityState; | Statement / continuation | Contributes state: AvailabilityState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | tone: Tone; | Statement / continuation | Contributes tone: Tone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | /** One line for the operator: why, or what works. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | reason: string; | Statement / continuation | Contributes reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | /** The active robot has a dashboard path for this capability. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | hasPath: boolean; | Statement / continuation | Contributes hasPath: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | /** The backend accepts this capability's commands now. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | canCommand: boolean; | Statement / continuation | Contributes canCommand: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | /** How a capability is worded. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | export interface CapabilityWording { | Statement / continuation | Contributes export interface CapabilityWording { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | key: CapabilityKey; | Statement / continuation | Contributes key: CapabilityKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | /** The backend command kind this page sends (Stage 21): teleop "movement", motions "software". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | kind: CommandKind; | Statement / continuation | Contributes kind: CommandKind; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | /** "teleop", "motions": in "does not support …", "… integration is pending". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | /** "teleop requests", "motion requests". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | requests: string; | Statement / continuation | Contributes requests: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | /** What an accepted command does in this execution mode. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | accepted: (mode: ExecutionMode \| null) =&gt; string; | Call, signature or argument list | Uses accepted: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | accepted: |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | const LOOK: Record&lt;AvailabilityState, { label: string; tone: Tone }&gt; = { | Assignment / declaration | Sets or initializes state with const LOOK: Record&lt;AvailabilityState, { label: string; tone: Tone }&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | AVAILABLE: { label: "Available", tone: "ok" }, | Statement / continuation | Contributes AVAILABLE: { label: "Available", tone: "ok" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | COMMANDS_DISABLED: { label: "Commands disabled", tone: "warn" }, | Statement / continuation | Contributes COMMANDS_DISABLED: { label: "Commands disabled", tone: "warn" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | RUNTIME_UNAVAILABLE: { label: "Runtime unavailable", tone: "neutral" }, | Statement / continuation | Contributes RUNTIME_UNAVAILABLE: { label: "Runtime unavailable", tone: "neutral" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | OFFLINE: { label: "Offline", tone: "neutral" }, | Statement / continuation | Contributes OFFLINE: { label: "Offline", tone: "neutral" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | CONNECTING: { label: "Connecting", tone: "info" }, | Statement / continuation | Contributes CONNECTING: { label: "Connecting", tone: "info" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | RECONNECTING: { label: "Reconnecting", tone: "warn" }, | Statement / continuation | Contributes RECONNECTING: { label: "Reconnecting", tone: "warn" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | DEGRADED: { label: "Degraded", tone: "warn" }, | Statement / continuation | Contributes DEGRADED: { label: "Degraded", tone: "warn" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | STALE: { label: "Stale", tone: "stale" }, | Statement / continuation | Contributes STALE: { label: "Stale", tone: "stale" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ERROR: { label: "Error", tone: "error" }, | Statement / continuation | Contributes ERROR: { label: "Error", tone: "error" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | UNSUPPORTED: { label: "Unsupported", tone: "neutral" }, | Statement / continuation | Contributes UNSUPPORTED: { label: "Unsupported", tone: "neutral" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | INTEGRATION_PENDING: { label: "Integration pending", tone: "pending" }, | Statement / continuation | Contributes INTEGRATION_PENDING: { label: "Integration pending", tone: "pending" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | TEST_LATER: { label: "Test later", tone: "info" }, | Statement / continuation | Contributes TEST_LATER: { label: "Test later", tone: "info" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | UNKNOWN: { label: "Unknown", tone: "neutral" }, | Statement / continuation | Contributes UNKNOWN: { label: "Unknown", tone: "neutral" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | function make(state: AvailabilityState, reason: string, hasPath: boolean, canCommand: boolean): CapabilityAvailability { | Call, signature or argument list | Uses make in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | make |
| 70 | return { state, ...LOOK[state], reason, hasPath, canCommand }; | Control transfer | Executes return { state, ...LOOK[state], reason, hasPath, canCommand }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | * Order: no health, capability support (unsupported / integration pending / | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | * test later: no path), path missing, stale status, runtime not running, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | * connection not CONNECTED, commands refused, available. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | export function capabilityAvailability( | Type, namespace or function declaration | Introduces export function capabilityAvailability(. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 79 | health: RobotHealthSnapshot \| null, | Statement / continuation | Contributes health: RobotHealthSnapshot \| null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | stale: string \| null, | Statement / continuation | Contributes stale: string \| null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | wording: CapabilityWording, | Statement / continuation | Contributes wording: CapabilityWording, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | ): CapabilityAvailability { | Statement / continuation | Contributes ): CapabilityAvailability { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | if (!health) return make("UNKNOWN", stale ?? "Waiting for the robot status", false, false); | Branch, loop or handler | Controls the following block with if (!health) return make("UNKNOWN", stale ?? "Waiting for the robot status", false, false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 84 | const cap = health.capabilities.find((c) =&gt; c.key === wording.key); | Assignment / declaration | Sets or initializes state with const cap = health.capabilities.find((c) =&gt; c.key === wording.key);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | const name = health.name; | Assignment / declaration | Sets or initializes state with const name = health.name;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | if (!cap \|\| cap.support === "unsupported") return make("UNSUPPORTED", `${name} does not support ${wording.name}`, false, false); | Branch, loop or handler | Controls the following block with if (!cap \|\| cap.support === "unsupported") return make("UNSUPPORTED", `${name} does not support ${wording.name}`, false, false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 87 | if (cap.support === "integration_pending") { | Branch, loop or handler | Controls the following block with if (cap.support === "integration_pending") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 88 | return make("INTEGRATION_PENDING", `${name}: ${wording.name} integration is pending. The dashboard has no command path for this robot yet.`, false, false); | Control transfer | Executes return make("INTEGRATION_PENDING", `${name}: ${wording.name} integration is pending. The dashboard has no command path for this robot yet.`, fal… to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | // Implemented, not hardware-tested: usable in software when its path exists (Stage 19); the TEST LATER badge says so. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | if (cap.support === "test_later" && cap.available !== true) { | Branch, loop or handler | Controls the following block with if (cap.support === "test_later" && cap.available !== true) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 92 | return make("TEST_LATER", `${name}: ${wording.name} is implemented but not hardware-tested`, false, false); | Control transfer | Executes return make("TEST_LATER", `${name}: ${wording.name} is implemented but not hardware-tested`, false, false); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | const r = health.runtime; | Assignment / declaration | Sets or initializes state with const r = health.runtime;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | const running = r.runtime_state === "RUNNING"; | Assignment / declaration | Sets or initializes state with const running = r.runtime_state === "RUNNING";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | if (cap.available !== true) return make(running ? "COMMANDS_DISABLED" : "RUNTIME_UNAVAILABLE", cap.detail, false, false); | Branch, loop or handler | Controls the following block with if (cap.available !== true) return make(running ? "COMMANDS_DISABLED" : "RUNTIME_UNAVAILABLE", cap.detail, false, false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 98 | if (stale) return make("UNKNOWN", `${stale}: commands are not sent until the status is current`, true, false); | Branch, loop or handler | Controls the following block with if (stale) return make("UNKNOWN", `${stale}: commands are not sent until the status is current`, true, false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | // The backend decides (Stage 21 command policy); nothing here re-derives permission from the link. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | const permission = commandPermission(r, wording.kind); | Assignment / declaration | Sets or initializes state with const permission = commandPermission(r, wording.kind);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | if (permission.allowed) { | Branch, loop or handler | Controls the following block with if (permission.allowed) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 102 | const link = running && r.connection_state === "CONNECTED" ? "" : ` (robot ${running ? r.connection_state.toLowerCase() : `runtime ${r.runtime_state.toLowerCase()}`}${wording.kind === "software" ? ": software only" : "; local command path ready"})`; | Assignment / declaration | Sets or initializes state with const link = running && r.connection_state === "CONNECTED" ? "" : ` (robot ${running ? r.connection_state.toLowerCase() : `runtime ${r.runtime_s…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 103 | return make("AVAILABLE", `${name} accepts ${wording.requests}; ${wording.accepted(r.execution_mode)}${link}`, true, true); | Control transfer | Executes return make("AVAILABLE", `${name} accepts ${wording.requests}; ${wording.accepted(r.execution_mode)}${link}`, true, true); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | const why = permission.message ?? "commands are not accepted now"; | Assignment / declaration | Sets or initializes state with const why = permission.message ?? "commands are not accepted now";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | if (!running) return make("RUNTIME_UNAVAILABLE", why, true, false); | Branch, loop or handler | Controls the following block with if (!running) return make("RUNTIME_UNAVAILABLE", why, true, false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | if (r.connection_state !== "CONNECTED") return make(r.connection_state, `${health.detail}; ${why}`, true, false); | Branch, loop or handler | Controls the following block with if (r.connection_state !== "CONNECTED") return make(r.connection_state, `${health.detail}; ${why}`, true, false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 108 | return make("COMMANDS_DISABLED", why, true, false); | Control transfer | Executes return make("COMMANDS_DISABLED", why, true, false); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 109 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | export interface ExecutionBadge { | Statement / continuation | Contributes export interface ExecutionBadge { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | tone: Tone; | Statement / continuation | Contributes tone: Tone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | title: string; | Statement / continuation | Contributes title: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | /** MOCK / DRY RUN / TEST LATER / PHYSICAL DISABLED, from the backend's execution facts. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | export function executionBadges(health: RobotHealthSnapshot \| null, key: CapabilityKey = "teleop"): ExecutionBadge[] { | Type, namespace or function declaration | Introduces export function executionBadges(health: RobotHealthSnapshot \| null, key: CapabilityKey = "teleop"): ExecutionBadge[] {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 120 | if (!health) return []; | Branch, loop or handler | Controls the following block with if (!health) return [];. | Can change which calls and state updates execute. | Enclosing implementation |
| 121 | const r = health.runtime; | Assignment / declaration | Sets or initializes state with const r = health.runtime;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | const badges: ExecutionBadge[] = []; | Assignment / declaration | Sets or initializes state with const badges: ExecutionBadge[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | if (r.execution_mode === "MOCK") { | Branch, loop or handler | Controls the following block with if (r.execution_mode === "MOCK") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 124 | badges.push({ key: "mock", label: "MOCK", tone: "mock", title: "The backend serves the mock robot feed; no robot moves" }); | Call, signature or argument list | Uses badges.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | badges.push |
| 125 | } else if (r.execution_mode === "DRY_RUN") { | Call, signature or argument list | Uses if in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | if |
| 126 | badges.push({ key: "dry", label: "DRY RUN", tone: "dryrun", title: "Requests are validated only; nothing executes physically" }); | Call, signature or argument list | Uses badges.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | badges.push |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | if (r.execution_mode === "PHYSICAL") { | Branch, loop or handler | Controls the following block with if (r.execution_mode === "PHYSICAL") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 129 | badges.push({ key: "physical", label: "SDK EXECUTION", tone: "warn", title: "Motion requests use the configured SDK hardware path; the robot reports acknowledgement or failure" }); | Call, signature or argument list | Uses badges.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | badges.push |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | if (health.capabilities.find((c) =&gt; c.key === key)?.support === "test_later") { | Branch, loop or handler | Controls the following block with if (health.capabilities.find((c) =&gt; c.key === key)?.support === "test_later") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 132 | badges.push({ key: "later", label: "TEST LATER", tone: "info", title: "Implemented, not hardware-tested" }); | Call, signature or argument list | Uses badges.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | badges.push |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | if (!r.physical_commands_enabled) { | Branch, loop or handler | Controls the following block with if (!r.physical_commands_enabled) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 135 | badges.push({ key: "physical-disabled", label: "PHYSICAL DISABLED", tone: "neutral", title: "Physical execution is disabled for this robot" }); | Call, signature or argument list | Uses badges.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | badges.push |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | return badges; | Control transfer | Executes return badges; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 138 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-847ddc41c0bb58"></a>

#### 10.708 Booster_T2/dashboard/frontend/src/utils/format.test.ts

- Package and format — · typescript · browser / Node.js build. 38 lines.
- Role format.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  import { describe, expect, it } from "vitest";
    2  import { backoffDelay, BACKOFF_MAX_MS } from "./backoff";
    3  import { EMPTY, formatAge, formatDuration, formatNumber } from "./format";
    4  
    5  describe("formatNumber", () => {
    6    it("signs values and never prints -0", () => {
    7      expect(formatNumber(0.08)).toBe("+0.080");
    8      expect(formatNumber(-0.15)).toBe("-0.150");
    9      expect(formatNumber(-0.0001)).toBe("0.000");
   10    });
   11    it("renders missing or non-finite as empty", () => {
   12      expect(formatNumber(null)).toBe(EMPTY);
   13      expect(formatNumber(Number.NaN)).toBe(EMPTY);
   14    });
   15  });
   16  
   17  describe("formatAge / formatDuration", () => {
   18    it("formats", () => {
   19      expect(formatAge(120)).toBe("120 ms");
   20      expect(formatAge(3200)).toBe("3.2 s");
   21      expect(formatDuration(3725)).toBe("01:02:05");
   22      expect(formatDuration(null)).toBe(EMPTY);
   23    });
   24  });
   25  
   26  describe("backoffDelay", () => {
   27    it("grows exponentially and caps", () => {
   28      const mid = () => 0.5; // no jitter
   29      expect(backoffDelay(1, mid)).toBe(1000);
   30      expect(backoffDelay(2, mid)).toBe(2000);
   31      expect(backoffDelay(4, mid)).toBe(8000);
   32      expect(backoffDelay(10, mid)).toBe(BACKOFF_MAX_MS);
   33      expect(backoffDelay(10, () => 1)).toBeLessThanOrEqual(BACKOFF_MAX_MS);
   34    });
   35    it("never retries in a tight loop", () => {
   36      expect(backoffDelay(1, () => 0)).toBeGreaterThanOrEqual(800);
   37    });
   38  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { backoffDelay, BACKOFF_MAX_MS } from "./backoff"; | Statement / continuation | Contributes import { backoffDelay, BACKOFF_MAX_MS } from "./backoff"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { EMPTY, formatAge, formatDuration, formatNumber } from "./format"; | Statement / continuation | Contributes import { EMPTY, formatAge, formatDuration, formatNumber } from "./format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | describe("formatNumber", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 6 | it("signs values and never prints -0", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 7 | expect(formatNumber(0.08)).toBe("+0.080"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 8 | expect(formatNumber(-0.15)).toBe("-0.150"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 9 | expect(formatNumber(-0.0001)).toBe("0.000"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 10 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | it("renders missing or non-finite as empty", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 12 | expect(formatNumber(null)).toBe(EMPTY); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 13 | expect(formatNumber(Number.NaN)).toBe(EMPTY); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 14 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | describe("formatAge / formatDuration", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 18 | it("formats", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 19 | expect(formatAge(120)).toBe("120 ms"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 20 | expect(formatAge(3200)).toBe("3.2 s"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 21 | expect(formatDuration(3725)).toBe("01:02:05"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 22 | expect(formatDuration(null)).toBe(EMPTY); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 23 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | describe("backoffDelay", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 27 | it("grows exponentially and caps", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 28 | const mid = () =&gt; 0.5; // no jitter | Assignment / declaration | Sets or initializes state with const mid = () =&gt; 0.5; // no jitter. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | expect(backoffDelay(1, mid)).toBe(1000); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 30 | expect(backoffDelay(2, mid)).toBe(2000); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 31 | expect(backoffDelay(4, mid)).toBe(8000); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 32 | expect(backoffDelay(10, mid)).toBe(BACKOFF_MAX_MS); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 33 | expect(backoffDelay(10, () =&gt; 1)).toBeLessThanOrEqual(BACKOFF_MAX_MS); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 34 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | it("never retries in a tight loop", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 36 | expect(backoffDelay(1, () =&gt; 0)).toBeGreaterThanOrEqual(800); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 37 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-08f0467c7ea73b"></a>

#### 10.709 Booster_T2/dashboard/frontend/src/utils/format.ts

- Package and format — · typescript · browser / Node.js build. 58 lines.
- Role format — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  export const EMPTY = "—";
    2  
    3  export function formatNumber(value: number | null | undefined, digits = 3): string {
    4    if (value === null || value === undefined || !Number.isFinite(value)) return EMPTY;
    5    const fixed = value.toFixed(digits);
    6    // Avoid "-0.000".
    7    return /^-0\.?0*$/.test(fixed) ? fixed.slice(1) : value >= 0 ? `+${fixed}` : fixed;
    8  }
    9  
   10  /** Plain fixed-point number without a "+" sign; never shows "-0.00". */
   11  export function fixed(value: number | null | undefined, digits = 2): string {
   12    if (value === null || value === undefined || !Number.isFinite(value)) return EMPTY;
   13    const out = value.toFixed(digits);
   14    return /^-0\.?0*$/.test(out) ? out.slice(1) : out;
   15  }
   16  
   17  export function formatAge(ms: number | null | undefined): string {
   18    if (ms === null || ms === undefined || !Number.isFinite(ms)) return EMPTY;
   19    if (ms < 1000) return `${Math.round(ms)} ms`;
   20    if (ms < 60_000) return `${(ms / 1000).toFixed(1)} s`;
   21    if (ms < 3_600_000) return `${Math.floor(ms / 60_000)} m ${Math.floor((ms % 60_000) / 1000)} s`;
   22    return `${Math.floor(ms / 3_600_000)} h ${Math.floor((ms % 3_600_000) / 60_000)} m`;
   23  }
   24  
   25  export function formatDuration(seconds: number | null | undefined): string {
   26    if (seconds === null || seconds === undefined || !Number.isFinite(seconds)) return EMPTY;
   27    const s = Math.floor(seconds);
   28    const h = Math.floor(s / 3600);
   29    const m = Math.floor((s % 3600) / 60);
   30    const sec = s % 60;
   31    const pad = (n: number) => String(n).padStart(2, "0");
   32    return `${pad(h)}:${pad(m)}:${pad(sec)}`;
   33  }
   34  
   35  export function formatClock(date: Date): string {
   36    return date.toLocaleTimeString(undefined, { hour12: false });
   37  }
   38  
   39  export function formatTimestamp(epochMs: number | null | undefined): string {
   40    if (epochMs === null || epochMs === undefined) return EMPTY;
   41    const d = new Date(epochMs);
   42    const ms = String(d.getMilliseconds()).padStart(3, "0");
   43    return `${d.toLocaleTimeString(undefined, { hour12: false })}.${ms}`;
   44  }
   45  
   46  export function formatBool(
   47    value: boolean | null | undefined,
   48    yes = "YES",
   49    no = "NO",
   50  ): string {
   51    if (value === null || value === undefined) return EMPTY;
   52    return value ? yes : no;
   53  }
   54  
   55  export function formatDegrees(radians: number | null | undefined, digits = 1): string {
   56    if (radians === null || radians === undefined || !Number.isFinite(radians)) return EMPTY;
   57    return `${((radians * 180) / Math.PI).toFixed(digits)}°`;
   58  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | export const EMPTY = "—"; | Assignment / declaration | Sets or initializes state with export const EMPTY = "—";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | export function formatNumber(value: number \| null \| undefined, digits = 3): string { | Type, namespace or function declaration | Introduces export function formatNumber(value: number \| null \| undefined, digits = 3): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | if (value === null \|\| value === undefined \|\| !Number.isFinite(value)) return EMPTY; | Branch, loop or handler | Controls the following block with if (value === null \|\| value === undefined \|\| !Number.isFinite(value)) return EMPTY;. | Can change which calls and state updates execute. | Enclosing implementation |
| 5 | const fixed = value.toFixed(digits); | Assignment / declaration | Sets or initializes state with const fixed = value.toFixed(digits);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 6 | // Avoid "-0.000". | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | return /^-0\\.?0*$/.test(fixed) ? fixed.slice(1) : value &gt;= 0 ? `+${fixed}` : fixed; | Control transfer | Executes return /^-0\\.?0*$/.test(fixed) ? fixed.slice(1) : value &gt;= 0 ? `+${fixed}` : fixed; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 8 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | /** Plain fixed-point number without a "+" sign; never shows "-0.00". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | export function fixed(value: number \| null \| undefined, digits = 2): string { | Type, namespace or function declaration | Introduces export function fixed(value: number \| null \| undefined, digits = 2): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | if (value === null \|\| value === undefined \|\| !Number.isFinite(value)) return EMPTY; | Branch, loop or handler | Controls the following block with if (value === null \|\| value === undefined \|\| !Number.isFinite(value)) return EMPTY;. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | const out = value.toFixed(digits); | Assignment / declaration | Sets or initializes state with const out = value.toFixed(digits);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | return /^-0\\.?0*$/.test(out) ? out.slice(1) : out; | Control transfer | Executes return /^-0\\.?0*$/.test(out) ? out.slice(1) : out; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | export function formatAge(ms: number \| null \| undefined): string { | Type, namespace or function declaration | Introduces export function formatAge(ms: number \| null \| undefined): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 18 | if (ms === null \|\| ms === undefined \|\| !Number.isFinite(ms)) return EMPTY; | Branch, loop or handler | Controls the following block with if (ms === null \|\| ms === undefined \|\| !Number.isFinite(ms)) return EMPTY;. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | if (ms &lt; 1000) return `${Math.round(ms)} ms`; | Branch, loop or handler | Controls the following block with if (ms &lt; 1000) return `${Math.round(ms)} ms`;. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | if (ms &lt; 60_000) return `${(ms / 1000).toFixed(1)} s`; | Branch, loop or handler | Controls the following block with if (ms &lt; 60_000) return `${(ms / 1000).toFixed(1)} s`;. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | if (ms &lt; 3_600_000) return `${Math.floor(ms / 60_000)} m ${Math.floor((ms % 60_000) / 1000)} s`; | Branch, loop or handler | Controls the following block with if (ms &lt; 3_600_000) return `${Math.floor(ms / 60_000)} m ${Math.floor((ms % 60_000) / 1000)} s`;. | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | return `${Math.floor(ms / 3_600_000)} h ${Math.floor((ms % 3_600_000) / 60_000)} m`; | Control transfer | Executes return `${Math.floor(ms / 3_600_000)} h ${Math.floor((ms % 3_600_000) / 60_000)} m`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | export function formatDuration(seconds: number \| null \| undefined): string { | Type, namespace or function declaration | Introduces export function formatDuration(seconds: number \| null \| undefined): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 26 | if (seconds === null \|\| seconds === undefined \|\| !Number.isFinite(seconds)) return EMPTY; | Branch, loop or handler | Controls the following block with if (seconds === null \|\| seconds === undefined \|\| !Number.isFinite(seconds)) return EMPTY;. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | const s = Math.floor(seconds); | Assignment / declaration | Sets or initializes state with const s = Math.floor(seconds);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | const h = Math.floor(s / 3600); | Assignment / declaration | Sets or initializes state with const h = Math.floor(s / 3600);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | const m = Math.floor((s % 3600) / 60); | Assignment / declaration | Sets or initializes state with const m = Math.floor((s % 3600) / 60);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | const sec = s % 60; | Assignment / declaration | Sets or initializes state with const sec = s % 60;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | const pad = (n: number) =&gt; String(n).padStart(2, "0"); | Assignment / declaration | Sets or initializes state with const pad = (n: number) =&gt; String(n).padStart(2, "0");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | return `${pad(h)}:${pad(m)}:${pad(sec)}`; | Control transfer | Executes return `${pad(h)}:${pad(m)}:${pad(sec)}`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | export function formatClock(date: Date): string { | Type, namespace or function declaration | Introduces export function formatClock(date: Date): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 36 | return date.toLocaleTimeString(undefined, { hour12: false }); | Control transfer | Executes return date.toLocaleTimeString(undefined, { hour12: false }); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | export function formatTimestamp(epochMs: number \| null \| undefined): string { | Type, namespace or function declaration | Introduces export function formatTimestamp(epochMs: number \| null \| undefined): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 40 | if (epochMs === null \|\| epochMs === undefined) return EMPTY; | Branch, loop or handler | Controls the following block with if (epochMs === null \|\| epochMs === undefined) return EMPTY;. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | const d = new Date(epochMs); | Assignment / declaration | Sets or initializes state with const d = new Date(epochMs);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | const ms = String(d.getMilliseconds()).padStart(3, "0"); | Assignment / declaration | Sets or initializes state with const ms = String(d.getMilliseconds()).padStart(3, "0");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | return `${d.toLocaleTimeString(undefined, { hour12: false })}.${ms}`; | Control transfer | Executes return `${d.toLocaleTimeString(undefined, { hour12: false })}.${ms}`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | export function formatBool( | Type, namespace or function declaration | Introduces export function formatBool(. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 47 | value: boolean \| null \| undefined, | Statement / continuation | Contributes value: boolean \| null \| undefined, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | yes = "YES", | Assignment / declaration | Sets or initializes state with yes = "YES",. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | no = "NO", | Assignment / declaration | Sets or initializes state with no = "NO",. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | ): string { | Statement / continuation | Contributes ): string { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | if (value === null \|\| value === undefined) return EMPTY; | Branch, loop or handler | Controls the following block with if (value === null \|\| value === undefined) return EMPTY;. | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | return value ? yes : no; | Control transfer | Executes return value ? yes : no; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | export function formatDegrees(radians: number \| null \| undefined, digits = 1): string { | Type, namespace or function declaration | Introduces export function formatDegrees(radians: number \| null \| undefined, digits = 1): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 56 | if (radians === null \|\| radians === undefined \|\| !Number.isFinite(radians)) return EMPTY; | Branch, loop or handler | Controls the following block with if (radians === null \|\| radians === undefined \|\| !Number.isFinite(radians)) return EMPTY;. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | return `${((radians * 180) / Math.PI).toFixed(digits)}°`; | Control transfer | Executes return `${((radians * 180) / Math.PI).toFixed(digits)}°`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-13b4723a2ebc31"></a>

#### 10.710 Booster_T2/dashboard/frontend/src/utils/keyboardTeleop.test.ts

- Package and format — · typescript · browser / Node.js build. 226 lines.
- Role keyboardTeleop.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  import { describe, expect, it } from "vitest";
    2  import {
    3    buildPresets,
    4    commandTarget,
    5    computeCommand,
    6    effectsToSend,
    7    HANDLED_CODES,
    8    initialTeleopState,
    9    KEY_LEGEND,
   10    keyLabel,
   11    MOTION_KEY_CODES,
   12    MOTION_KEYS,
   13    PRESET_KEYS,
   14    sendBlockReason,
   15    teleopReducer,
   16    type KeyboardTeleopState,
   17    type TeleopEvent,
   18  } from "./keyboardTeleop";
   19  
   20  const LIMITS = { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 };
   21  const NORMAL = { vx: 0.80, vy: 0.30, vyaw: 0.50 };
   22  const down = (code: string, repeat = false): TeleopEvent => ({ type: "keydown", key: { code, repeat } });
   23  const up = (code: string): TeleopEvent => ({ type: "keyup", key: { code, repeat: false } });
   24  
   25  function run(events: TeleopEvent[], start: KeyboardTeleopState = initialTeleopState) {
   26    let state = start;
   27    const effects: string[] = [];
   28    for (const e of events) {
   29      const t = teleopReducer(state, e);
   30      state = t.state;
   31      effects.push(...t.effects);
   32    }
   33    return { state, effects };
   34  }
   35  
   36  describe("deadman (Z) is hold-to-enable", () => {
   37    it("holds on key-down and releases on key-up", () => {
   38      const held = run([down("KeyZ")]);
   39      expect(held.state.deadman).toBe(true);
   40      expect(held.effects).toEqual(["publishDeadman"]);
   41      const released = run([down("KeyZ"), up("KeyZ")]);
   42      expect(released.state.deadman).toBe(false);
   43      expect(released.effects).toEqual(["publishDeadman", "publishDeadman"]);
   44    });
   45  
   46    it("ignores auto-repeat", () => {
   47      expect(run([down("KeyZ"), down("KeyZ", true), down("KeyZ", true)]).effects).toHaveLength(1);
   48    });
   49  
   50    it("is released when the window loses focus", () => {
   51      const { state, effects } = run([down("KeyZ"), down("KeyW"), { type: "blur" }]);
   52      expect(state.deadman).toBe(false);
   53      expect(state.motion.forward).toBe(false);
   54      expect(state.focused).toBe(false);
   55      expect(effects).toEqual(["publishDeadman", "publishDeadman"]);
   56    });
   57  });
   58  
   59  describe("STOP (Space / Esc) latches", () => {
   60    it("clears motion, deadman and execute request", () => {
   61      const { state, effects } = run([down("KeyZ"), down("KeyX"), down("KeyW"), down("Space")]);
   62      expect(state).toMatchObject({ deadman: false, executeRequested: false, stopLatched: true });
   63      expect(state.motion.forward).toBe(false);
   64      expect(effects.at(-1)).toBe("stop");
   65      expect(run([down("Escape")]).effects).toEqual(["stop"]);
   66    });
   67  
   68    it("needs a fresh Z press to clear, not a held/auto-repeated Z", () => {
   69      const stopped = run([down("KeyZ"), down("Space"), down("KeyZ", true)]);
   70      expect(stopped.state.stopLatched).toBe(true);
   71      expect(stopped.state.deadman).toBe(false);
   72      const resumed = run([up("KeyZ"), down("KeyZ")], stopped.state);
   73      expect(resumed.state.stopLatched).toBe(false);
   74      expect(resumed.state.deadman).toBe(true);
   75    });
   76  });
   77  
   78  describe("other keys", () => {
   79    it("X toggles the execute request once per press", () => {
   80      const { state, effects } = run([down("KeyX"), down("KeyX", true)]);
   81      expect(state.executeRequested).toBe(true);
   82      expect(effects).toEqual(["publishExecute"]);
   83      expect(run([down("KeyX"), up("KeyX"), down("KeyX")]).state.executeRequested).toBe(false);
   84    });
   85  
   86    it("F1-F3 choose presets, F4 (custom) is not selectable yet, R resets to normal", () => {
   87      expect(run([down("F1")]).state.preset).toBe("slow");
   88      expect(run([down("F3")]).state.preset).toBe("fast");
   89      expect(run([down("F1"), down("F4")]).state.preset).toBe("slow");
   90      expect(run([down("F3"), down("KeyR")]).state.preset).toBe("normal");
   91    });
   92  
   93    it("H toggles help", () => {
   94      expect(run([down("KeyH")]).state.helpVisible).toBe(!initialTeleopState.helpVisible);
   95    });
   96  });
   97  
   98  describe("computeCommand", () => {
   99    const withKeys = (...codes: string[]) => run(codes.map((c) => down(c))).state;
  100  
  101    it("maps keys to axes with the preset magnitude", () => {
  102      expect(computeCommand(withKeys("KeyW"), NORMAL, LIMITS).command).toEqual({ vx: 0.80, vy: 0, vyaw: 0 });
  103      expect(computeCommand(withKeys("KeyD", "KeyE"), NORMAL, LIMITS).command).toEqual({ vx: 0, vy: -0.30, vyaw: -0.50 });
  104      expect(computeCommand(withKeys("KeyA", "KeyQ"), NORMAL, LIMITS).command).toEqual({ vx: 0, vy: 0.30, vyaw: 0.50 });
  105    });
  106  
  107    it("opposite keys cancel and idle is zero", () => {
  108      const r = computeCommand(withKeys("KeyW", "KeyS"), NORMAL, LIMITS);
  109      expect(r.command.vx).toBe(0);
  110      expect(computeCommand(initialTeleopState, NORMAL, LIMITS)).toMatchObject({ moving: false, command: { vx: 0, vy: 0, vyaw: 0 } });
  111    });
  112  
  113    it("applies fast/slow factors, slow wins, and clamps to limits", () => {
  114      const fastPreset = buildPresets(NORMAL)[2]!.velocity!;
  115      const fast = computeCommand(withKeys("ShiftLeft", "KeyW", "KeyQ"), fastPreset, LIMITS);
  116      expect(fast.command.vx).toBeCloseTo(2.00); // Fast 2.00 * Shift 2 = 4.00 -> clamped to 2.00
  117      expect(fast.command.vyaw).toBe(1.0); // Fast 1.00 * Shift 2 = 2.00 -> clamped to 1.00
  118      expect(fast.clamped).toBe(true);
  119      const both = computeCommand(withKeys("ShiftLeft", "KeyC", "KeyW"), NORMAL, LIMITS);
  120      expect(both.factor).toBe(0.5);
  121      expect(both.command.vx).toBeCloseTo(0.40);
  122    });
  123  
  124    it("never exceeds limits for any preset and modifier", () => {
  125      for (const p of buildPresets(NORMAL)) {
  126        if (!p.velocity) continue;
  127        for (const mod of ["ShiftLeft", "KeyC", "KeyF"]) {
  128          const r = computeCommand(withKeys(mod, "KeyW", "KeyA", "KeyQ"), p.velocity, LIMITS).command;
  129          expect(Math.abs(r.vx)).toBeLessThanOrEqual(LIMITS.vx_max);
  130          expect(Math.abs(r.vy)).toBeLessThanOrEqual(LIMITS.vy_max);
  131          expect(Math.abs(r.vyaw)).toBeLessThanOrEqual(LIMITS.vyaw_max);
  132        }
  133      }
  134    });
  135  });
  136  
  137  describe("sendBlockReason", () => {
  138    const ok = { socket: "CONNECTED", frozen: null, teleopState: "IDLE", stopLatched: false, focused: true };
  139    it("allows sending only when everything is live", () => {
  140      expect(sendBlockReason(ok)).toBeNull();
  141      expect(sendBlockReason({ ...ok, socket: "RECONNECTING" })).not.toBeNull();
  142      expect(sendBlockReason({ ...ok, frozen: "lost" })).not.toBeNull();
  143      expect(sendBlockReason({ ...ok, focused: false })).not.toBeNull();
  144      expect(sendBlockReason({ ...ok, stopLatched: true })).toContain("STOP");
  145      for (const s of ["UNAVAILABLE", "STALE", "ERROR"]) expect(sendBlockReason({ ...ok, teleopState: s })).not.toBeNull();
  146    });
  147  });
  148  
  149  describe("release", () => {
  150    it("drops deadman and keys but keeps focus", () => {
  151      const { state, effects } = run([down("KeyZ"), down("KeyW"), { type: "release" }]);
  152      expect(state).toMatchObject({ deadman: false, focused: true });
  153      expect(state.motion.forward).toBe(false);
  154      expect(effects).toEqual(["publishDeadman", "publishDeadman"]);
  155    });
  156  });
  157  
  158  describe("Stage 13 legend and UI gating", () => {
  159    it("the legend shows exactly the keys the reducer handles", () => {
  160      const legendKeys = new Set(KEY_LEGEND.flatMap((k) => (k.keys === "F1–F3" ? ["F1", "F2", "F3"] : [k.keys])));
  161      const shown = new Set([...Object.values(MOTION_KEY_CODES).map(keyLabel), ...legendKeys, "ShiftLeft", "ShiftRight", "F4"]);
  162      for (const code of HANDLED_CODES) {
  163        const label = code.startsWith("Shift") ? "Shift" : keyLabel(code);
  164        expect(shown.has(label) || shown.has(code), code).toBe(true);
  165      }
  166      expect(Object.keys(MOTION_KEYS).map(keyLabel).sort()).toEqual(["A", "D", "E", "Q", "S", "W"]);
  167      expect(PRESET_KEYS.F4).toBe("custom"); // F4 exists but is not configurable: not advertised
  168    });
  169  
  170    it("STOP is a motion stop in the legend, never an emergency stop", () => {
  171      const text = KEY_LEGEND.map((k) => `${k.action} ${k.note ?? ""}`).join(" ");
  172      expect(text).not.toMatch(/E-STOP|Emergency/i);
  173      expect(KEY_LEGEND.find((k) => k.keys === "Esc")?.action).toBe("STOP");
  174    });
  175  
  176    it("a disabled keyboard sends nothing, STOP included", () => {
  177      const { state } = run([down("KeyZ")]);
  178      expect(effectsToSend(["stop", "publishDeadman", "publishExecute"], state, { enabled: false, blocked: false })).toEqual([]);
  179    });
  180  
  181    it("while blocked, no enabling request goes out; STOP and a release do", () => {
  182      const pressed = run([down("KeyZ")]).state;
  183      expect(effectsToSend(["publishDeadman"], pressed, { enabled: true, blocked: true })).toEqual([]);
  184      expect(effectsToSend(["publishExecute"], pressed, { enabled: true, blocked: true })).toEqual([]);
  185      const released = run([down("KeyZ"), up("KeyZ")]).state;
  186      expect(effectsToSend(["publishDeadman"], released, { enabled: true, blocked: true })).toEqual(["publishDeadman"]);
  187      expect(effectsToSend(["stop"], pressed, { enabled: true, blocked: true })).toEqual(["stop"]);
  188      expect(effectsToSend(["publishDeadman", "publishExecute"], pressed, { enabled: true, blocked: false })).toEqual(["publishDeadman", "publishExecute"]);
  189    });
  190  
  191    it("the backend's command block stops sending after the link check", () => {
  192      const ok = { socket: "CONNECTED", frozen: null, teleopState: "IDLE", stopLatched: false, focused: true };
  193      expect(sendBlockReason({ ...ok, commandBlock: "only STOP is accepted" })).toBe("only STOP is accepted");
  194      expect(sendBlockReason({ ...ok, socket: "RECONNECTING", commandBlock: "x" })).toBe("Backend link not live");
  195      expect(sendBlockReason({ ...ok, commandBlock: null })).toBeNull();
  196    });
  197  });
  198  
  199  describe("Stage 14 robot switch", () => {
  200    it("retarget drops everything held for the previous robot and sends nothing", () => {
  201      const held = run([down("KeyZ"), down("KeyW"), down("KeyX"), down("ShiftLeft"), down("F3")]).state;
  202      expect(held.deadman && held.motion.forward && held.executeRequested && held.fast).toBe(true);
  203      const { state, effects } = teleopReducer({ ...held, helpVisible: false }, { type: "retarget" });
  204      expect(effects).toEqual([]);
  205      expect(state).toEqual({ ...initialTeleopState, helpVisible: false });
  206      // A STOP latch from the previous robot does not carry over either.
  207      expect(teleopReducer(run([down("Space")]).state, { type: "retarget" }).state.stopLatched).toBe(false);
  208    });
  209  
  210    it("commands go only to the robot the keyboard state was built for", () => {
  211      expect(commandTarget("booster_t2", "booster_t2", true)).toBe("booster_t2");
  212      // Selection moved on, state not yet re-owned: nothing to either robot.
  213      expect(commandTarget("booster_t2", "unitree_r1", true)).toBeNull();
  214      expect(commandTarget("unitree_r1", "booster_t2", true)).toBeNull();
  215      // No teleop path (Unitree today) or no active robot: nothing.
  216      expect(commandTarget("unitree_r1", "unitree_r1", false)).toBeNull();
  217      expect(commandTarget(null, null, true)).toBeNull();
  218    });
  219  
  220    it("keyboard behaviour is unchanged: same transitions and effects as Stage 13", () => {
  221      const { state, effects } = run([down("KeyZ"), down("KeyW"), up("KeyW"), down("Space"), down("KeyZ"), up("KeyZ")]);
  222      expect(effects).toEqual(["publishDeadman", "stop", "publishDeadman", "publishDeadman"]);
  223      expect(state.deadman).toBe(false);
  224      expect(state.stopLatched).toBe(false);
  225    });
  226  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { | Statement / continuation | Contributes import { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | buildPresets, | Statement / continuation | Contributes buildPresets, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | commandTarget, | Statement / continuation | Contributes commandTarget, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | computeCommand, | Statement / continuation | Contributes computeCommand, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | effectsToSend, | Statement / continuation | Contributes effectsToSend, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | HANDLED_CODES, | Statement / continuation | Contributes HANDLED_CODES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | initialTeleopState, | Statement / continuation | Contributes initialTeleopState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | KEY_LEGEND, | Statement / continuation | Contributes KEY_LEGEND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | keyLabel, | Statement / continuation | Contributes keyLabel, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | MOTION_KEY_CODES, | Statement / continuation | Contributes MOTION_KEY_CODES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | MOTION_KEYS, | Statement / continuation | Contributes MOTION_KEYS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | PRESET_KEYS, | Statement / continuation | Contributes PRESET_KEYS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | sendBlockReason, | Statement / continuation | Contributes sendBlockReason, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | teleopReducer, | Statement / continuation | Contributes teleopReducer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | type KeyboardTeleopState, | Type, namespace or function declaration | Introduces type KeyboardTeleopState,. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 | type TeleopEvent, | Type, namespace or function declaration | Introduces type TeleopEvent,. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 18 | } from "./keyboardTeleop"; | Statement / continuation | Contributes } from "./keyboardTeleop"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | const LIMITS = { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 }; | Assignment / declaration | Sets or initializes state with const LIMITS = { vx_max: 2.0, vy_max: 0.5, vyaw_max: 1.0 };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | const NORMAL = { vx: 0.80, vy: 0.30, vyaw: 0.50 }; | Assignment / declaration | Sets or initializes state with const NORMAL = { vx: 0.80, vy: 0.30, vyaw: 0.50 };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | const down = (code: string, repeat = false): TeleopEvent =&gt; ({ type: "keydown", key: { code, repeat } }); | Assignment / declaration | Sets or initializes state with const down = (code: string, repeat = false): TeleopEvent =&gt; ({ type: "keydown", key: { code, repeat } });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | const up = (code: string): TeleopEvent =&gt; ({ type: "keyup", key: { code, repeat: false } }); | Assignment / declaration | Sets or initializes state with const up = (code: string): TeleopEvent =&gt; ({ type: "keyup", key: { code, repeat: false } });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | function run(events: TeleopEvent[], start: KeyboardTeleopState = initialTeleopState) { | Assignment / declaration | Sets or initializes state with function run(events: TeleopEvent[], start: KeyboardTeleopState = initialTeleopState) {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | let state = start; | Assignment / declaration | Sets or initializes state with let state = start;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | const effects: string[] = []; | Assignment / declaration | Sets or initializes state with const effects: string[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | for (const e of events) { | Branch, loop or handler | Controls the following block with for (const e of events) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | const t = teleopReducer(state, e); | Assignment / declaration | Sets or initializes state with const t = teleopReducer(state, e);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | state = t.state; | Assignment / declaration | Sets or initializes state with state = t.state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | effects.push(...t.effects); | Call, signature or argument list | Uses effects.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | effects.push |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | return { state, effects }; | Control transfer | Executes return { state, effects }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | describe("deadman (Z) is hold-to-enable", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 37 | it("holds on key-down and releases on key-up", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 38 | const held = run([down("KeyZ")]); | Assignment / declaration | Sets or initializes state with const held = run([down("KeyZ")]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | expect(held.state.deadman).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 40 | expect(held.effects).toEqual(["publishDeadman"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 41 | const released = run([down("KeyZ"), up("KeyZ")]); | Assignment / declaration | Sets or initializes state with const released = run([down("KeyZ"), up("KeyZ")]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | expect(released.state.deadman).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 43 | expect(released.effects).toEqual(["publishDeadman", "publishDeadman"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 44 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | it("ignores auto-repeat", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 47 | expect(run([down("KeyZ"), down("KeyZ", true), down("KeyZ", true)]).effects).toHaveLength(1); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 48 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | it("is released when the window loses focus", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 51 | const { state, effects } = run([down("KeyZ"), down("KeyW"), { type: "blur" }]); | Assignment / declaration | Sets or initializes state with const { state, effects } = run([down("KeyZ"), down("KeyW"), { type: "blur" }]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | expect(state.deadman).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 53 | expect(state.motion.forward).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 54 | expect(state.focused).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 55 | expect(effects).toEqual(["publishDeadman", "publishDeadman"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 56 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | describe("STOP (Space / Esc) latches", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 60 | it("clears motion, deadman and execute request", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 61 | const { state, effects } = run([down("KeyZ"), down("KeyX"), down("KeyW"), down("Space")]); | Assignment / declaration | Sets or initializes state with const { state, effects } = run([down("KeyZ"), down("KeyX"), down("KeyW"), down("Space")]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | expect(state).toMatchObject({ deadman: false, executeRequested: false, stopLatched: true }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 63 | expect(state.motion.forward).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 64 | expect(effects.at(-1)).toBe("stop"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 65 | expect(run([down("Escape")]).effects).toEqual(["stop"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 66 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | it("needs a fresh Z press to clear, not a held/auto-repeated Z", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 69 | const stopped = run([down("KeyZ"), down("Space"), down("KeyZ", true)]); | Assignment / declaration | Sets or initializes state with const stopped = run([down("KeyZ"), down("Space"), down("KeyZ", true)]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | expect(stopped.state.stopLatched).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 71 | expect(stopped.state.deadman).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 72 | const resumed = run([up("KeyZ"), down("KeyZ")], stopped.state); | Assignment / declaration | Sets or initializes state with const resumed = run([up("KeyZ"), down("KeyZ")], stopped.state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | expect(resumed.state.stopLatched).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 74 | expect(resumed.state.deadman).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 75 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | describe("other keys", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 79 | it("X toggles the execute request once per press", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 80 | const { state, effects } = run([down("KeyX"), down("KeyX", true)]); | Assignment / declaration | Sets or initializes state with const { state, effects } = run([down("KeyX"), down("KeyX", true)]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | expect(state.executeRequested).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 82 | expect(effects).toEqual(["publishExecute"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 83 | expect(run([down("KeyX"), up("KeyX"), down("KeyX")]).state.executeRequested).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 84 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | it("F1-F3 choose presets, F4 (custom) is not selectable yet, R resets to normal", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 87 | expect(run([down("F1")]).state.preset).toBe("slow"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 88 | expect(run([down("F3")]).state.preset).toBe("fast"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 89 | expect(run([down("F1"), down("F4")]).state.preset).toBe("slow"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 90 | expect(run([down("F3"), down("KeyR")]).state.preset).toBe("normal"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 91 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | it("H toggles help", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 94 | expect(run([down("KeyH")]).state.helpVisible).toBe(!initialTeleopState.helpVisible); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 95 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | describe("computeCommand", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 99 | const withKeys = (...codes: string[]) =&gt; run(codes.map((c) =&gt; down(c))).state; | Assignment / declaration | Sets or initializes state with const withKeys = (...codes: string[]) =&gt; run(codes.map((c) =&gt; down(c))).state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | it("maps keys to axes with the preset magnitude", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 102 | expect(computeCommand(withKeys("KeyW"), NORMAL, LIMITS).command).toEqual({ vx: 0.80, vy: 0, vyaw: 0 }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 103 | expect(computeCommand(withKeys("KeyD", "KeyE"), NORMAL, LIMITS).command).toEqual({ vx: 0, vy: -0.30, vyaw: -0.50 }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 104 | expect(computeCommand(withKeys("KeyA", "KeyQ"), NORMAL, LIMITS).command).toEqual({ vx: 0, vy: 0.30, vyaw: 0.50 }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 105 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | it("opposite keys cancel and idle is zero", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 108 | const r = computeCommand(withKeys("KeyW", "KeyS"), NORMAL, LIMITS); | Assignment / declaration | Sets or initializes state with const r = computeCommand(withKeys("KeyW", "KeyS"), NORMAL, LIMITS);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | expect(r.command.vx).toBe(0); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 110 | expect(computeCommand(initialTeleopState, NORMAL, LIMITS)).toMatchObject({ moving: false, command: { vx: 0, vy: 0, vyaw: 0 } }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 111 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | it("applies fast/slow factors, slow wins, and clamps to limits", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 114 | const fastPreset = buildPresets(NORMAL)[2]!.velocity!; | Assignment / declaration | Sets or initializes state with const fastPreset = buildPresets(NORMAL)[2]!.velocity!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | const fast = computeCommand(withKeys("ShiftLeft", "KeyW", "KeyQ"), fastPreset, LIMITS); | Assignment / declaration | Sets or initializes state with const fast = computeCommand(withKeys("ShiftLeft", "KeyW", "KeyQ"), fastPreset, LIMITS);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 | expect(fast.command.vx).toBeCloseTo(2.00); // Fast 2.00 * Shift 2 = 4.00 -&gt; clamped to 2.00 | Assignment / declaration | Sets or initializes state with expect(fast.command.vx).toBeCloseTo(2.00); // Fast 2.00 * Shift 2 = 4.00 -&gt; clamped to 2.00. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 117 | expect(fast.command.vyaw).toBe(1.0); // Fast 1.00 * Shift 2 = 2.00 -&gt; clamped to 1.00 | Assignment / declaration | Sets or initializes state with expect(fast.command.vyaw).toBe(1.0); // Fast 1.00 * Shift 2 = 2.00 -&gt; clamped to 1.00. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 118 | expect(fast.clamped).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 119 | const both = computeCommand(withKeys("ShiftLeft", "KeyC", "KeyW"), NORMAL, LIMITS); | Assignment / declaration | Sets or initializes state with const both = computeCommand(withKeys("ShiftLeft", "KeyC", "KeyW"), NORMAL, LIMITS);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | expect(both.factor).toBe(0.5); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 121 | expect(both.command.vx).toBeCloseTo(0.40); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 122 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | it("never exceeds limits for any preset and modifier", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 125 | for (const p of buildPresets(NORMAL)) { | Branch, loop or handler | Controls the following block with for (const p of buildPresets(NORMAL)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 126 | if (!p.velocity) continue; | Branch, loop or handler | Controls the following block with if (!p.velocity) continue;. | Can change which calls and state updates execute. | Enclosing implementation |
| 127 | for (const mod of ["ShiftLeft", "KeyC", "KeyF"]) { | Branch, loop or handler | Controls the following block with for (const mod of ["ShiftLeft", "KeyC", "KeyF"]) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 128 | const r = computeCommand(withKeys(mod, "KeyW", "KeyA", "KeyQ"), p.velocity, LIMITS).command; | Assignment / declaration | Sets or initializes state with const r = computeCommand(withKeys(mod, "KeyW", "KeyA", "KeyQ"), p.velocity, LIMITS).command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 | expect(Math.abs(r.vx)).toBeLessThanOrEqual(LIMITS.vx_max); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 130 | expect(Math.abs(r.vy)).toBeLessThanOrEqual(LIMITS.vy_max); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 131 | expect(Math.abs(r.vyaw)).toBeLessThanOrEqual(LIMITS.vyaw_max); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | describe("sendBlockReason", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 138 | const ok = { socket: "CONNECTED", frozen: null, teleopState: "IDLE", stopLatched: false, focused: true }; | Assignment / declaration | Sets or initializes state with const ok = { socket: "CONNECTED", frozen: null, teleopState: "IDLE", stopLatched: false, focused: true };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 139 | it("allows sending only when everything is live", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 140 | expect(sendBlockReason(ok)).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 141 | expect(sendBlockReason({ ...ok, socket: "RECONNECTING" })).not.toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 142 | expect(sendBlockReason({ ...ok, frozen: "lost" })).not.toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 143 | expect(sendBlockReason({ ...ok, focused: false })).not.toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 144 | expect(sendBlockReason({ ...ok, stopLatched: true })).toContain("STOP"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 145 | for (const s of ["UNAVAILABLE", "STALE", "ERROR"]) expect(sendBlockReason({ ...ok, teleopState: s })).not.toBeNull(); | Branch, loop or handler | Controls the following block with for (const s of ["UNAVAILABLE", "STALE", "ERROR"]) expect(sendBlockReason({ ...ok, teleopState: s })).not.toBeNull();. | Can change which calls and state updates execute. | Enclosing implementation |
| 146 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | describe("release", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 150 | it("drops deadman and keys but keeps focus", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 151 | const { state, effects } = run([down("KeyZ"), down("KeyW"), { type: "release" }]); | Assignment / declaration | Sets or initializes state with const { state, effects } = run([down("KeyZ"), down("KeyW"), { type: "release" }]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 152 | expect(state).toMatchObject({ deadman: false, focused: true }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 153 | expect(state.motion.forward).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 154 | expect(effects).toEqual(["publishDeadman", "publishDeadman"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 155 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | describe("Stage 13 legend and UI gating", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 159 | it("the legend shows exactly the keys the reducer handles", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 160 | const legendKeys = new Set(KEY_LEGEND.flatMap((k) =&gt; (k.keys === "F1–F3" ? ["F1", "F2", "F3"] : [k.keys]))); | Assignment / declaration | Sets or initializes state with const legendKeys = new Set(KEY_LEGEND.flatMap((k) =&gt; (k.keys === "F1–F3" ? ["F1", "F2", "F3"] : [k.keys])));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 161 | const shown = new Set([...Object.values(MOTION_KEY_CODES).map(keyLabel), ...legendKeys, "ShiftLeft", "ShiftRight", "F4"]); | Assignment / declaration | Sets or initializes state with const shown = new Set([...Object.values(MOTION_KEY_CODES).map(keyLabel), ...legendKeys, "ShiftLeft", "ShiftRight", "F4"]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 162 | for (const code of HANDLED_CODES) { | Branch, loop or handler | Controls the following block with for (const code of HANDLED_CODES) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 163 | const label = code.startsWith("Shift") ? "Shift" : keyLabel(code); | Assignment / declaration | Sets or initializes state with const label = code.startsWith("Shift") ? "Shift" : keyLabel(code);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | expect(shown.has(label) \|\| shown.has(code), code).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | expect(Object.keys(MOTION_KEYS).map(keyLabel).sort()).toEqual(["A", "D", "E", "Q", "S", "W"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 167 | expect(PRESET_KEYS.F4).toBe("custom"); // F4 exists but is not configurable: not advertised | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 168 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | it("STOP is a motion stop in the legend, never an emergency stop", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 171 | const text = KEY_LEGEND.map((k) =&gt; `${k.action} ${k.note ?? ""}`).join(" "); | Assignment / declaration | Sets or initializes state with const text = KEY_LEGEND.map((k) =&gt; `${k.action} ${k.note ?? ""}`).join(" ");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 172 | expect(text).not.toMatch(/E-STOP\|Emergency/i); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 173 | expect(KEY_LEGEND.find((k) =&gt; k.keys === "Esc")?.action).toBe("STOP"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 174 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | it("a disabled keyboard sends nothing, STOP included", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 177 | const { state } = run([down("KeyZ")]); | Assignment / declaration | Sets or initializes state with const { state } = run([down("KeyZ")]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 178 | expect(effectsToSend(["stop", "publishDeadman", "publishExecute"], state, { enabled: false, blocked: false })).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 179 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | it("while blocked, no enabling request goes out; STOP and a release do", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 182 | const pressed = run([down("KeyZ")]).state; | Assignment / declaration | Sets or initializes state with const pressed = run([down("KeyZ")]).state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 183 | expect(effectsToSend(["publishDeadman"], pressed, { enabled: true, blocked: true })).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 184 | expect(effectsToSend(["publishExecute"], pressed, { enabled: true, blocked: true })).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 185 | const released = run([down("KeyZ"), up("KeyZ")]).state; | Assignment / declaration | Sets or initializes state with const released = run([down("KeyZ"), up("KeyZ")]).state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 186 | expect(effectsToSend(["publishDeadman"], released, { enabled: true, blocked: true })).toEqual(["publishDeadman"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 187 | expect(effectsToSend(["stop"], pressed, { enabled: true, blocked: true })).toEqual(["stop"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 188 | expect(effectsToSend(["publishDeadman", "publishExecute"], pressed, { enabled: true, blocked: false })).toEqual(["publishDeadman", "publishExecute"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 189 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | it("the backend's command block stops sending after the link check", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 192 | const ok = { socket: "CONNECTED", frozen: null, teleopState: "IDLE", stopLatched: false, focused: true }; | Assignment / declaration | Sets or initializes state with const ok = { socket: "CONNECTED", frozen: null, teleopState: "IDLE", stopLatched: false, focused: true };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 193 | expect(sendBlockReason({ ...ok, commandBlock: "only STOP is accepted" })).toBe("only STOP is accepted"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 194 | expect(sendBlockReason({ ...ok, socket: "RECONNECTING", commandBlock: "x" })).toBe("Backend link not live"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 195 | expect(sendBlockReason({ ...ok, commandBlock: null })).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 196 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | describe("Stage 14 robot switch", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 200 | it("retarget drops everything held for the previous robot and sends nothing", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 201 | const held = run([down("KeyZ"), down("KeyW"), down("KeyX"), down("ShiftLeft"), down("F3")]).state; | Assignment / declaration | Sets or initializes state with const held = run([down("KeyZ"), down("KeyW"), down("KeyX"), down("ShiftLeft"), down("F3")]).state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 | expect(held.deadman && held.motion.forward && held.executeRequested && held.fast).toBe(true); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 203 | const { state, effects } = teleopReducer({ ...held, helpVisible: false }, { type: "retarget" }); | Assignment / declaration | Sets or initializes state with const { state, effects } = teleopReducer({ ...held, helpVisible: false }, { type: "retarget" });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 204 | expect(effects).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 205 | expect(state).toEqual({ ...initialTeleopState, helpVisible: false }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 206 | // A STOP latch from the previous robot does not carry over either. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | expect(teleopReducer(run([down("Space")]).state, { type: "retarget" }).state.stopLatched).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 208 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | it("commands go only to the robot the keyboard state was built for", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 211 | expect(commandTarget("booster_t2", "booster_t2", true)).toBe("booster_t2"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 212 | // Selection moved on, state not yet re-owned: nothing to either robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 213 | expect(commandTarget("booster_t2", "unitree_r1", true)).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 214 | expect(commandTarget("unitree_r1", "booster_t2", true)).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 215 | // No teleop path (Unitree today) or no active robot: nothing. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 216 | expect(commandTarget("unitree_r1", "unitree_r1", false)).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 217 | expect(commandTarget(null, null, true)).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 218 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | it("keyboard behaviour is unchanged: same transitions and effects as Stage 13", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 221 | const { state, effects } = run([down("KeyZ"), down("KeyW"), up("KeyW"), down("Space"), down("KeyZ"), up("KeyZ")]); | Assignment / declaration | Sets or initializes state with const { state, effects } = run([down("KeyZ"), down("KeyW"), up("KeyW"), down("Space"), down("KeyZ"), up("KeyZ")]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 222 | expect(effects).toEqual(["publishDeadman", "stop", "publishDeadman", "publishDeadman"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 223 | expect(state.deadman).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 224 | expect(state.stopLatched).toBe(false); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 225 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-70e8686d130716"></a>

#### 10.711 Booster_T2/dashboard/frontend/src/utils/keyboardTeleop.ts

- Package and format — · typescript · browser / Node.js build. 344 lines.
- Role keyboardTeleop — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Keyboard teleoperation logic (pure, no React, no I/O).
    3   *
    4   * The reducer turns key events into operator intent plus a list of side
    5   * effects (publish deadman / execute request / STOP) that the hook performs.
    6   * The browser never authorizes motion: it only sends requests, and the ROS
    7   * teleop core decides. These rules only ever *restrict* what is sent:
    8   *
    9   * - Deadman (Z) is hold-to-enable. Key-up, window blur, tab hidden and page
   10   *   unmount all release it.
   11   * - STOP (Space / Esc) latches: nothing is sent until Z is released and
   12   *   pressed again (auto-repeat key-downs do not count).
   13   * - Velocities are clamped to the configured limits; slow wins over fast.
   14   * - Keys are matched by KeyboardEvent.code (physical position), so W/A/S/D
   15   *   keep working when a non-Latin IME such as Hangul is active.
   16   */
   17  
   18  import type { LocomotionLimits, Velocity } from "@/types/api";
   19  
   20  export type MotionKey = "forward" | "backward" | "left" | "right" | "rotateLeft" | "rotateRight";
   21  export type PresetId = "slow" | "normal" | "fast" | "custom";
   22  
   23  export const MOTION_KEYS: Record<string, MotionKey> = {
   24    KeyW: "forward",
   25    KeyS: "backward",
   26    KeyA: "left",
   27    KeyD: "right",
   28    KeyQ: "rotateLeft",
   29    KeyE: "rotateRight",
   30  };
   31  
   32  /** Physical key codes the teleop page handles (default browser action suppressed). */
   33  export const HANDLED_CODES = new Set([
   34    ...Object.keys(MOTION_KEYS),
   35    "KeyZ",
   36    "KeyX",
   37    "KeyC",
   38    "KeyR",
   39    "KeyH",
   40    "Space",
   41    "Escape",
   42    "ShiftLeft",
   43    "ShiftRight",
   44    "F1",
   45    "F2",
   46    "F3",
   47    "F4",
   48  ]);
   49  
   50  export const PRESET_KEYS: Record<string, PresetId> = { F1: "slow", F2: "normal", F3: "fast", F4: "custom" };
   51  
   52  /** Velocity axis a motion key drives (its limit decides whether the robot supports it). */
   53  export const MOTION_AXIS: Record<MotionKey, "vx" | "vy" | "vyaw"> = {
   54    forward: "vx",
   55    backward: "vx",
   56    left: "vy",
   57    right: "vy",
   58    rotateLeft: "vyaw",
   59    rotateRight: "vyaw",
   60  };
   61  
   62  export const MOTION_LABELS: Record<MotionKey, { caption: string; sub: string }> = {
   63    forward: { caption: "Forward", sub: "+X" },
   64    backward: { caption: "Backward", sub: "−X" },
   65    left: { caption: "Left", sub: "+Y" },
   66    right: { caption: "Right", sub: "−Y" },
   67    rotateLeft: { caption: "Rotate left", sub: "Yaw +" },
   68    rotateRight: { caption: "Rotate right", sub: "Yaw −" },
   69  };
   70  
   71  /** "KeyW" -> "W", "Space" -> "Space", "Escape" -> "Esc". */
   72  export function keyLabel(code: string): string {
   73    if (code === "Escape") return "Esc";
   74    return code.replace(/^Key/, "");
   75  }
   76  
   77  /** The motion key for each action, from MOTION_KEYS (the one mapping). */
   78  export const MOTION_KEY_CODES = Object.fromEntries(
   79    Object.entries(MOTION_KEYS).map(([code, motion]) => [motion, code]),
   80  ) as Record<MotionKey, string>;
   81  
   82  /**
   83   * Every non-motion key the reducer handles, in display order. The help and
   84   * legend render this list; a test checks it matches the reducer.
   85   */
   86  export const KEY_LEGEND: { keys: string; action: string; note?: string }[] = [
   87    { keys: "Space", action: "STOP (all motion)", note: "Latches until Z is pressed again" },
   88    { keys: "Esc", action: "STOP", note: "Same as Space" },
   89    { keys: "Z", action: "Deadman", note: "Hold to enable · release stops" },
   90    { keys: "Shift", action: "Fast (×2)", note: "Hold while moving · clamped to limits" },
   91    { keys: "C", action: "Slow (×0.5)", note: "Hold while moving · Ctrl is reserved by the browser" },
   92    { keys: "X", action: "Toggle execute request", note: "Operator intent only (dry run)" },
   93    { keys: "R", action: "Reset velocities", note: "Back to the Normal preset" },
   94    { keys: "F1–F3", action: "Slow / Normal / Fast preset" },
   95    { keys: "H", action: "Show / hide help" },
   96  ];
   97  
   98  export interface Preset {
   99    id: PresetId;
  100    label: string;
  101    key: string;
  102    /** null = not configurable yet (custom). */
  103    velocity: Velocity | null;
  104  }
  105  
  106  export const FAST_FACTOR = 2;
  107  export const SLOW_FACTOR = 0.5;
  108  
  109  /** Presets; "normal" uses the backend's configured development defaults. */
  110  export function buildPresets(normal: Velocity): Preset[] {
  111    return [
  112      { id: "slow", label: "Slow", key: "F1", velocity: { vx: 0.20, vy: 0.10, vyaw: 0.20 } },
  113      { id: "normal", label: "Normal", key: "F2", velocity: normal },
  114      { id: "fast", label: "Fast", key: "F3", velocity: { vx: 2.00, vy: 0.50, vyaw: 1.00 } },
  115      { id: "custom", label: "Custom", key: "F4", velocity: null },
  116    ];
  117  }
  118  
  119  export interface KeyboardTeleopState {
  120    motion: Record<MotionKey, boolean>;
  121    deadman: boolean;
  122    executeRequested: boolean;
  123    fast: boolean;
  124    slow: boolean;
  125    preset: PresetId;
  126    stopLatched: boolean;
  127    helpVisible: boolean;
  128    focused: boolean;
  129  }
  130  
  131  export type KeyEventLike = { code: string; repeat: boolean };
  132  
  133  export type TeleopEvent =
  134    | { type: "keydown"; key: KeyEventLike }
  135    | { type: "keyup"; key: KeyEventLike }
  136    | { type: "blur" }
  137    | { type: "focus" }
  138    /** Sending became blocked (link lost, teleop stale...): drop deadman and keys. */
  139    | { type: "release" }
  140    /** The active robot changed (Stage 14): drop what was held for the previous one; sends nothing. */
  141    | { type: "retarget" }
  142    | { type: "stop" }
  143    | { type: "preset"; id: PresetId }
  144    | { type: "toggleHelp" };
  145  
  146  export type TeleopEffect = "publishDeadman" | "publishExecute" | "stop";
  147  
  148  const NO_MOTION: Record<MotionKey, boolean> = {
  149    forward: false,
  150    backward: false,
  151    left: false,
  152    right: false,
  153    rotateLeft: false,
  154    rotateRight: false,
  155  };
  156  
  157  export const initialTeleopState: KeyboardTeleopState = {
  158    motion: { ...NO_MOTION },
  159    deadman: false,
  160    executeRequested: false,
  161    fast: false,
  162    slow: false,
  163    preset: "normal",
  164    stopLatched: false,
  165    helpVisible: true,
  166    focused: true,
  167  };
  168  
  169  export interface TeleopTransition {
  170    state: KeyboardTeleopState;
  171    effects: TeleopEffect[];
  172  }
  173  
  174  function releaseAll(state: KeyboardTeleopState): TeleopTransition {
  175    return {
  176      state: { ...state, motion: { ...NO_MOTION }, fast: false, slow: false, deadman: false },
  177      effects: state.deadman ? ["publishDeadman"] : [],
  178    };
  179  }
  180  
  181  function applyStop(state: KeyboardTeleopState): TeleopTransition {
  182    return {
  183      state: {
  184        ...state,
  185        motion: { ...NO_MOTION },
  186        deadman: false,
  187        executeRequested: false,
  188        stopLatched: true,
  189      },
  190      // Backend /stop publishes zero cmd_vel, deadman=false and execute=false.
  191      effects: ["stop"],
  192    };
  193  }
  194  
  195  export function teleopReducer(state: KeyboardTeleopState, event: TeleopEvent): TeleopTransition {
  196    switch (event.type) {
  197      case "blur": {
  198        const released = releaseAll(state);
  199        return { state: { ...released.state, focused: false }, effects: released.effects };
  200      }
  201      case "focus":
  202        return { state: { ...state, focused: true }, effects: [] };
  203      case "release":
  204        return releaseAll(state);
  205      case "retarget":
  206        // Local cleanup only: nothing goes to the previous robot (its commands are
  207        // refused once it is not active) or to the new one.
  208        return { state: { ...initialTeleopState, helpVisible: state.helpVisible, focused: state.focused }, effects: [] };
  209      case "stop":
  210        return applyStop(state);
  211      case "toggleHelp":
  212        return { state: { ...state, helpVisible: !state.helpVisible }, effects: [] };
  213      case "preset":
  214        if (event.id === "custom") return { state, effects: [] };
  215        return { state: { ...state, preset: event.id }, effects: [] };
  216      case "keyup": {
  217        const { code } = event.key;
  218        const motion = MOTION_KEYS[code];
  219        if (motion) return { state: { ...state, motion: { ...state.motion, [motion]: false } }, effects: [] };
  220        if (code === "KeyZ" && state.deadman) {
  221          return { state: { ...state, deadman: false }, effects: ["publishDeadman"] };
  222        }
  223        if (code === "ShiftLeft" || code === "ShiftRight") return { state: { ...state, fast: false }, effects: [] };
  224        if (code === "KeyC") return { state: { ...state, slow: false }, effects: [] };
  225        return { state, effects: [] };
  226      }
  227      case "keydown": {
  228        const { code, repeat } = event.key;
  229        if (code === "Space" || code === "Escape") return repeat ? { state, effects: [] } : applyStop(state);
  230  
  231        const motion = MOTION_KEYS[code];
  232        if (motion) return { state: { ...state, motion: { ...state.motion, [motion]: true } }, effects: [] };
  233  
  234        if (code === "KeyZ") {
  235          // A fresh press (not auto-repeat) is required, which also clears a STOP latch.
  236          if (repeat || state.deadman) return { state, effects: [] };
  237          return { state: { ...state, deadman: true, stopLatched: false }, effects: ["publishDeadman"] };
  238        }
  239        if (repeat) return { state, effects: [] };
  240        if (code === "ShiftLeft" || code === "ShiftRight") return { state: { ...state, fast: true }, effects: [] };
  241        if (code === "KeyC") return { state: { ...state, slow: true }, effects: [] };
  242        if (code === "KeyX") {
  243          return { state: { ...state, executeRequested: !state.executeRequested }, effects: ["publishExecute"] };
  244        }
  245        if (code === "KeyR") return { state: { ...state, preset: "normal", motion: { ...NO_MOTION } }, effects: [] };
  246        if (code === "KeyH") return { state: { ...state, helpVisible: !state.helpVisible }, effects: [] };
  247        const preset = PRESET_KEYS[code];
  248        if (preset) return teleopReducer(state, { type: "preset", id: preset });
  249        return { state, effects: [] };
  250      }
  251    }
  252  }
  253  
  254  /**
  255   * Which reducer effects may be sent (Stage 13 UI gating; only ever removes).
  256   * Disabled (no teleop path): nothing. Blocked: no enabling request (deadman
  257   * press, execute toggle); STOP and a deadman release still go out.
  258   */
  259  export function effectsToSend(
  260    effects: TeleopEffect[],
  261    next: KeyboardTeleopState,
  262    gate: { enabled: boolean; blocked: boolean },
  263  ): TeleopEffect[] {
  264    if (!gate.enabled) return [];
  265    if (!gate.blocked) return effects;
  266    return effects.filter((e) => e === "stop" || (e === "publishDeadman" && !next.deadman));
  267  }
  268  
  269  export interface CommandResult {
  270    command: Velocity;
  271    /** True when any axis was reduced to its limit. */
  272    clamped: boolean;
  273    /** True when any motion key is held. */
  274    moving: boolean;
  275    factor: number;
  276  }
  277  
  278  function axis(pos: boolean, neg: boolean): number {
  279    return (pos ? 1 : 0) - (neg ? 1 : 0);
  280  }
  281  
  282  function clamp(value: number, limit: number): number {
  283    return Math.max(-limit, Math.min(limit, value));
  284  }
  285  
  286  /** Velocity request for the current keys. Opposite keys cancel; zero when idle. */
  287  export function computeCommand(
  288    state: KeyboardTeleopState,
  289    preset: Velocity,
  290    limits: LocomotionLimits,
  291  ): CommandResult {
  292    // Slow wins when both modifiers are held (the conservative choice).
  293    const factor = state.slow ? SLOW_FACTOR : state.fast ? FAST_FACTOR : 1;
  294    const m = state.motion;
  295    const raw = {
  296      vx: axis(m.forward, m.backward) * preset.vx * factor,
  297      vy: axis(m.left, m.right) * preset.vy * factor,
  298      vyaw: axis(m.rotateLeft, m.rotateRight) * preset.vyaw * factor,
  299    };
  300    const command = {
  301      vx: clamp(raw.vx, limits.vx_max),
  302      vy: clamp(raw.vy, limits.vy_max),
  303      vyaw: clamp(raw.vyaw, limits.vyaw_max),
  304    };
  305    // Normalise -0 so the UI never shows "-0.00".
  306    for (const k of ["vx", "vy", "vyaw"] as const) if (Object.is(command[k], -0)) command[k] = 0;
  307    return {
  308      command,
  309      clamped: command.vx !== raw.vx || command.vy !== raw.vy || command.vyaw !== raw.vyaw,
  310      moving: Object.values(m).some(Boolean),
  311      factor,
  312    };
  313  }
  314  
  315  /** Why the page must not send anything right now, or null when it may. */
  316  export function sendBlockReason(args: {
  317    socket: string;
  318    frozen: string | null;
  319    /** Why the backend does not accept motion commands now (Stage 10/11), or null. */
  320    commandBlock?: string | null;
  321    teleopState: string | null;
  322    stopLatched: boolean;
  323    focused: boolean;
  324  }): string | null {
  325    if (args.socket !== "CONNECTED" || args.frozen) return "Backend link not live";
  326    if (args.commandBlock) return args.commandBlock;
  327    if (!args.focused) return "Keyboard inactive: click the page to focus";
  328    if (args.stopLatched) return "STOP latched: release and press Z to resume";
  329    if (args.teleopState === "UNAVAILABLE") return "Teleop node not running";
  330    if (args.teleopState === "STALE") return "Teleop status stale";
  331    if (args.teleopState === "ERROR") return "Teleop status error";
  332    return null;
  333  }
  334  
  335  /**
  336   * The robot a keyboard command may go to (Stage 14): the active robot, only
  337   * while it has a teleop path (`enabled`) and the keyboard state was built for
  338   * it (`owner`). Otherwise null, and nothing is sent: a command is never
  339   * redirected to a newly selected robot and never relies on the server's
  340   * notion of the active robot.
  341   */
  342  export function commandTarget<Id extends string>(owner: Id | null, active: Id | null, enabled: boolean): Id | null {
  343    return enabled && active !== null && owner === active ? active : null;
  344  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Keyboard teleoperation logic (pure, no React, no I/O). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | * The reducer turns key events into operator intent plus a list of side | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * effects (publish deadman / execute request / STOP) that the hook performs. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * The browser never authorizes motion: it only sends requests, and the ROS | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * teleop core decides. These rules only ever *restrict* what is sent: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | * - Deadman (Z) is hold-to-enable. Key-up, window blur, tab hidden and page | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | *   unmount all release it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * - STOP (Space / Esc) latches: nothing is sent until Z is released and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | *   pressed again (auto-repeat key-downs do not count). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * - Velocities are clamped to the configured limits; slow wins over fast. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * - Keys are matched by KeyboardEvent.code (physical position), so W/A/S/D | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | *   keep working when a non-Latin IME such as Hangul is active. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | import type { LocomotionLimits, Velocity } from "@/types/api"; | Statement / continuation | Contributes import type { LocomotionLimits, Velocity } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | export type MotionKey = "forward" \| "backward" \| "left" \| "right" \| "rotateLeft" \| "rotateRight"; | Assignment / declaration | Sets or initializes state with export type MotionKey = "forward" \| "backward" \| "left" \| "right" \| "rotateLeft" \| "rotateRight";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | export type PresetId = "slow" \| "normal" \| "fast" \| "custom"; | Assignment / declaration | Sets or initializes state with export type PresetId = "slow" \| "normal" \| "fast" \| "custom";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | export const MOTION_KEYS: Record&lt;string, MotionKey&gt; = { | Assignment / declaration | Sets or initializes state with export const MOTION_KEYS: Record&lt;string, MotionKey&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | KeyW: "forward", | Statement / continuation | Contributes KeyW: "forward", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | KeyS: "backward", | Statement / continuation | Contributes KeyS: "backward", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | KeyA: "left", | Statement / continuation | Contributes KeyA: "left", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | KeyD: "right", | Statement / continuation | Contributes KeyD: "right", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | KeyQ: "rotateLeft", | Statement / continuation | Contributes KeyQ: "rotateLeft", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | KeyE: "rotateRight", | Statement / continuation | Contributes KeyE: "rotateRight", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | /** Physical key codes the teleop page handles (default browser action suppressed). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | export const HANDLED_CODES = new Set([ | Assignment / declaration | Sets or initializes state with export const HANDLED_CODES = new Set([. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | ...Object.keys(MOTION_KEYS), | Call, signature or argument list | Uses ...Object.keys in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ...Object.keys |
| 35 | "KeyZ", | Statement / continuation | Contributes "KeyZ", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | "KeyX", | Statement / continuation | Contributes "KeyX", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | "KeyC", | Statement / continuation | Contributes "KeyC", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "KeyR", | Statement / continuation | Contributes "KeyR", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "KeyH", | Statement / continuation | Contributes "KeyH", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "Space", | Statement / continuation | Contributes "Space", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | "Escape", | Statement / continuation | Contributes "Escape", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "ShiftLeft", | Statement / continuation | Contributes "ShiftLeft", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "ShiftRight", | Statement / continuation | Contributes "ShiftRight", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "F1", | Statement / continuation | Contributes "F1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "F2", | Statement / continuation | Contributes "F2", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "F3", | Statement / continuation | Contributes "F3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "F4", | Statement / continuation | Contributes "F4", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | ]); | Statement / continuation | Contributes ]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | export const PRESET_KEYS: Record&lt;string, PresetId&gt; = { F1: "slow", F2: "normal", F3: "fast", F4: "custom" }; | Assignment / declaration | Sets or initializes state with export const PRESET_KEYS: Record&lt;string, PresetId&gt; = { F1: "slow", F2: "normal", F3: "fast", F4: "custom" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | /** Velocity axis a motion key drives (its limit decides whether the robot supports it). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | export const MOTION_AXIS: Record&lt;MotionKey, "vx" \| "vy" \| "vyaw"&gt; = { | Assignment / declaration | Sets or initializes state with export const MOTION_AXIS: Record&lt;MotionKey, "vx" \| "vy" \| "vyaw"&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | forward: "vx", | Statement / continuation | Contributes forward: "vx", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | backward: "vx", | Statement / continuation | Contributes backward: "vx", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | left: "vy", | Statement / continuation | Contributes left: "vy", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | right: "vy", | Statement / continuation | Contributes right: "vy", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | rotateLeft: "vyaw", | Statement / continuation | Contributes rotateLeft: "vyaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | rotateRight: "vyaw", | Statement / continuation | Contributes rotateRight: "vyaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | export const MOTION_LABELS: Record&lt;MotionKey, { caption: string; sub: string }&gt; = { | Assignment / declaration | Sets or initializes state with export const MOTION_LABELS: Record&lt;MotionKey, { caption: string; sub: string }&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | forward: { caption: "Forward", sub: "+X" }, | Statement / continuation | Contributes forward: { caption: "Forward", sub: "+X" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | backward: { caption: "Backward", sub: "−X" }, | Statement / continuation | Contributes backward: { caption: "Backward", sub: "−X" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | left: { caption: "Left", sub: "+Y" }, | Statement / continuation | Contributes left: { caption: "Left", sub: "+Y" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | right: { caption: "Right", sub: "−Y" }, | Statement / continuation | Contributes right: { caption: "Right", sub: "−Y" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | rotateLeft: { caption: "Rotate left", sub: "Yaw +" }, | Statement / continuation | Contributes rotateLeft: { caption: "Rotate left", sub: "Yaw +" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | rotateRight: { caption: "Rotate right", sub: "Yaw −" }, | Statement / continuation | Contributes rotateRight: { caption: "Rotate right", sub: "Yaw −" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | /** "KeyW" -&gt; "W", "Space" -&gt; "Space", "Escape" -&gt; "Esc". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | export function keyLabel(code: string): string { | Type, namespace or function declaration | Introduces export function keyLabel(code: string): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 73 | if (code === "Escape") return "Esc"; | Branch, loop or handler | Controls the following block with if (code === "Escape") return "Esc";. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | return code.replace(/^Key/, ""); | Control transfer | Executes return code.replace(/^Key/, ""); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | /** The motion key for each action, from MOTION_KEYS (the one mapping). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | export const MOTION_KEY_CODES = Object.fromEntries( | Assignment / declaration | Sets or initializes state with export const MOTION_KEY_CODES = Object.fromEntries(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | Object.entries(MOTION_KEYS).map(([code, motion]) =&gt; [motion, code]), | Call, signature or argument list | Uses Object.entries in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Object.entries |
| 80 | ) as Record&lt;MotionKey, string&gt;; | Statement / continuation | Contributes ) as Record&lt;MotionKey, string&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * Every non-motion key the reducer handles, in display order. The help and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | * legend render this list; a test checks it matches the reducer. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | export const KEY_LEGEND: { keys: string; action: string; note?: string }[] = [ | Assignment / declaration | Sets or initializes state with export const KEY_LEGEND: { keys: string; action: string; note?: string }[] = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | { keys: "Space", action: "STOP (all motion)", note: "Latches until Z is pressed again" }, | Call, signature or argument list | Uses STOP in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | STOP |
| 88 | { keys: "Esc", action: "STOP", note: "Same as Space" }, | Statement / continuation | Contributes { keys: "Esc", action: "STOP", note: "Same as Space" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | { keys: "Z", action: "Deadman", note: "Hold to enable · release stops" }, | Statement / continuation | Contributes { keys: "Z", action: "Deadman", note: "Hold to enable · release stops" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | { keys: "Shift", action: "Fast (×2)", note: "Hold while moving · clamped to limits" }, | Call, signature or argument list | Uses Fast in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Fast |
| 91 | { keys: "C", action: "Slow (×0.5)", note: "Hold while moving · Ctrl is reserved by the browser" }, | Call, signature or argument list | Uses Slow in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Slow |
| 92 | { keys: "X", action: "Toggle execute request", note: "Operator intent only (dry run)" }, | Call, signature or argument list | Uses only in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | only |
| 93 | { keys: "R", action: "Reset velocities", note: "Back to the Normal preset" }, | Statement / continuation | Contributes { keys: "R", action: "Reset velocities", note: "Back to the Normal preset" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | { keys: "F1–F3", action: "Slow / Normal / Fast preset" }, | Statement / continuation | Contributes { keys: "F1–F3", action: "Slow / Normal / Fast preset" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | { keys: "H", action: "Show / hide help" }, | Statement / continuation | Contributes { keys: "H", action: "Show / hide help" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | export interface Preset { | Statement / continuation | Contributes export interface Preset { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | id: PresetId; | Statement / continuation | Contributes id: PresetId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | /** null = not configurable yet (custom). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 103 | velocity: Velocity \| null; | Statement / continuation | Contributes velocity: Velocity \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | export const FAST_FACTOR = 2; | Assignment / declaration | Sets or initializes state with export const FAST_FACTOR = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 | export const SLOW_FACTOR = 0.5; | Assignment / declaration | Sets or initializes state with export const SLOW_FACTOR = 0.5;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | /** Presets; "normal" uses the backend's configured development defaults. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | export function buildPresets(normal: Velocity): Preset[] { | Type, namespace or function declaration | Introduces export function buildPresets(normal: Velocity): Preset[] {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 111 | return [ | Control transfer | Executes return [ to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 112 | { id: "slow", label: "Slow", key: "F1", velocity: { vx: 0.20, vy: 0.10, vyaw: 0.20 } }, | Statement / continuation | Contributes { id: "slow", label: "Slow", key: "F1", velocity: { vx: 0.20, vy: 0.10, vyaw: 0.20 } }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | { id: "normal", label: "Normal", key: "F2", velocity: normal }, | Statement / continuation | Contributes { id: "normal", label: "Normal", key: "F2", velocity: normal }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | { id: "fast", label: "Fast", key: "F3", velocity: { vx: 2.00, vy: 0.50, vyaw: 1.00 } }, | Statement / continuation | Contributes { id: "fast", label: "Fast", key: "F3", velocity: { vx: 2.00, vy: 0.50, vyaw: 1.00 } }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | { id: "custom", label: "Custom", key: "F4", velocity: null }, | Statement / continuation | Contributes { id: "custom", label: "Custom", key: "F4", velocity: null }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | export interface KeyboardTeleopState { | Statement / continuation | Contributes export interface KeyboardTeleopState { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | motion: Record&lt;MotionKey, boolean&gt;; | Statement / continuation | Contributes motion: Record&lt;MotionKey, boolean&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | deadman: boolean; | Statement / continuation | Contributes deadman: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | executeRequested: boolean; | Statement / continuation | Contributes executeRequested: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | fast: boolean; | Statement / continuation | Contributes fast: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | slow: boolean; | Statement / continuation | Contributes slow: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | preset: PresetId; | Statement / continuation | Contributes preset: PresetId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | stopLatched: boolean; | Statement / continuation | Contributes stopLatched: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | helpVisible: boolean; | Statement / continuation | Contributes helpVisible: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | focused: boolean; | Statement / continuation | Contributes focused: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | export type KeyEventLike = { code: string; repeat: boolean }; | Assignment / declaration | Sets or initializes state with export type KeyEventLike = { code: string; repeat: boolean };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | export type TeleopEvent = | Statement / continuation | Contributes export type TeleopEvent = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | \| { type: "keydown"; key: KeyEventLike } | Statement / continuation | Contributes \| { type: "keydown"; key: KeyEventLike } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | \| { type: "keyup"; key: KeyEventLike } | Statement / continuation | Contributes \| { type: "keyup"; key: KeyEventLike } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | \| { type: "blur" } | Statement / continuation | Contributes \| { type: "blur" } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | \| { type: "focus" } | Statement / continuation | Contributes \| { type: "focus" } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | /** Sending became blocked (link lost, teleop stale...): drop deadman and keys. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | \| { type: "release" } | Statement / continuation | Contributes \| { type: "release" } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | /** The active robot changed (Stage 14): drop what was held for the previous one; sends nothing. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 141 | \| { type: "retarget" } | Statement / continuation | Contributes \| { type: "retarget" } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | \| { type: "stop" } | Statement / continuation | Contributes \| { type: "stop" } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | \| { type: "preset"; id: PresetId } | Statement / continuation | Contributes \| { type: "preset"; id: PresetId } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | \| { type: "toggleHelp" }; | Statement / continuation | Contributes \| { type: "toggleHelp" }; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | export type TeleopEffect = "publishDeadman" \| "publishExecute" \| "stop"; | Assignment / declaration | Sets or initializes state with export type TeleopEffect = "publishDeadman" \| "publishExecute" \| "stop";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | const NO_MOTION: Record&lt;MotionKey, boolean&gt; = { | Assignment / declaration | Sets or initializes state with const NO_MOTION: Record&lt;MotionKey, boolean&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 | forward: false, | Statement / continuation | Contributes forward: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | backward: false, | Statement / continuation | Contributes backward: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | left: false, | Statement / continuation | Contributes left: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | right: false, | Statement / continuation | Contributes right: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | rotateLeft: false, | Statement / continuation | Contributes rotateLeft: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | rotateRight: false, | Statement / continuation | Contributes rotateRight: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | export const initialTeleopState: KeyboardTeleopState = { | Assignment / declaration | Sets or initializes state with export const initialTeleopState: KeyboardTeleopState = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 158 | motion: { ...NO_MOTION }, | Statement / continuation | Contributes motion: { ...NO_MOTION }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | deadman: false, | Statement / continuation | Contributes deadman: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | executeRequested: false, | Statement / continuation | Contributes executeRequested: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | fast: false, | Statement / continuation | Contributes fast: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | slow: false, | Statement / continuation | Contributes slow: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | preset: "normal", | Statement / continuation | Contributes preset: "normal", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | stopLatched: false, | Statement / continuation | Contributes stopLatched: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | helpVisible: true, | Statement / continuation | Contributes helpVisible: true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | focused: true, | Statement / continuation | Contributes focused: true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | export interface TeleopTransition { | Statement / continuation | Contributes export interface TeleopTransition { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | state: KeyboardTeleopState; | Statement / continuation | Contributes state: KeyboardTeleopState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | effects: TeleopEffect[]; | Statement / continuation | Contributes effects: TeleopEffect[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | function releaseAll(state: KeyboardTeleopState): TeleopTransition { | Call, signature or argument list | Uses releaseAll in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | releaseAll |
| 175 | return { | Control transfer | Executes return { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 176 | state: { ...state, motion: { ...NO_MOTION }, fast: false, slow: false, deadman: false }, | Statement / continuation | Contributes state: { ...state, motion: { ...NO_MOTION }, fast: false, slow: false, deadman: false }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | effects: state.deadman ? ["publishDeadman"] : [], | Statement / continuation | Contributes effects: state.deadman ? ["publishDeadman"] : [], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | function applyStop(state: KeyboardTeleopState): TeleopTransition { | Call, signature or argument list | Uses applyStop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | applyStop |
| 182 | return { | Control transfer | Executes return { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 183 | state: { | Statement / continuation | Contributes state: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | ...state, | Statement / continuation | Contributes ...state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | motion: { ...NO_MOTION }, | Statement / continuation | Contributes motion: { ...NO_MOTION }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | deadman: false, | Statement / continuation | Contributes deadman: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | executeRequested: false, | Statement / continuation | Contributes executeRequested: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | stopLatched: true, | Statement / continuation | Contributes stopLatched: true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | // Backend /stop publishes zero cmd_vel, deadman=false and execute=false. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | effects: ["stop"], | Statement / continuation | Contributes effects: ["stop"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | export function teleopReducer(state: KeyboardTeleopState, event: TeleopEvent): TeleopTransition { | Type, namespace or function declaration | Introduces export function teleopReducer(state: KeyboardTeleopState, event: TeleopEvent): TeleopTransition {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 196 | switch (event.type) { | Branch, loop or handler | Controls the following block with switch (event.type) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 197 | case "blur": { | Branch, loop or handler | Controls the following block with case "blur": {. | Can change which calls and state updates execute. | Enclosing implementation |
| 198 | const released = releaseAll(state); | Assignment / declaration | Sets or initializes state with const released = releaseAll(state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 199 | return { state: { ...released.state, focused: false }, effects: released.effects }; | Control transfer | Executes return { state: { ...released.state, focused: false }, effects: released.effects }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | case "focus": | Branch, loop or handler | Controls the following block with case "focus":. | Can change which calls and state updates execute. | Enclosing implementation |
| 202 | return { state: { ...state, focused: true }, effects: [] }; | Control transfer | Executes return { state: { ...state, focused: true }, effects: [] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 203 | case "release": | Branch, loop or handler | Controls the following block with case "release":. | Can change which calls and state updates execute. | Enclosing implementation |
| 204 | return releaseAll(state); | Control transfer | Executes return releaseAll(state); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 205 | case "retarget": | Branch, loop or handler | Controls the following block with case "retarget":. | Can change which calls and state updates execute. | Enclosing implementation |
| 206 | // Local cleanup only: nothing goes to the previous robot (its commands are | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | // refused once it is not active) or to the new one. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 208 | return { state: { ...initialTeleopState, helpVisible: state.helpVisible, focused: state.focused }, effects: [] }; | Control transfer | Executes return { state: { ...initialTeleopState, helpVisible: state.helpVisible, focused: state.focused }, effects: [] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 209 | case "stop": | Branch, loop or handler | Controls the following block with case "stop":. | Can change which calls and state updates execute. | Enclosing implementation |
| 210 | return applyStop(state); | Control transfer | Executes return applyStop(state); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 211 | case "toggleHelp": | Branch, loop or handler | Controls the following block with case "toggleHelp":. | Can change which calls and state updates execute. | Enclosing implementation |
| 212 | return { state: { ...state, helpVisible: !state.helpVisible }, effects: [] }; | Control transfer | Executes return { state: { ...state, helpVisible: !state.helpVisible }, effects: [] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 213 | case "preset": | Branch, loop or handler | Controls the following block with case "preset":. | Can change which calls and state updates execute. | Enclosing implementation |
| 214 | if (event.id === "custom") return { state, effects: [] }; | Branch, loop or handler | Controls the following block with if (event.id === "custom") return { state, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 215 | return { state: { ...state, preset: event.id }, effects: [] }; | Control transfer | Executes return { state: { ...state, preset: event.id }, effects: [] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 216 | case "keyup": { | Branch, loop or handler | Controls the following block with case "keyup": {. | Can change which calls and state updates execute. | Enclosing implementation |
| 217 | const { code } = event.key; | Assignment / declaration | Sets or initializes state with const { code } = event.key;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 218 | const motion = MOTION_KEYS[code]; | Assignment / declaration | Sets or initializes state with const motion = MOTION_KEYS[code];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 219 | if (motion) return { state: { ...state, motion: { ...state.motion, [motion]: false } }, effects: [] }; | Branch, loop or handler | Controls the following block with if (motion) return { state: { ...state, motion: { ...state.motion, [motion]: false } }, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 220 | if (code === "KeyZ" && state.deadman) { | Branch, loop or handler | Controls the following block with if (code === "KeyZ" && state.deadman) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 221 | return { state: { ...state, deadman: false }, effects: ["publishDeadman"] }; | Control transfer | Executes return { state: { ...state, deadman: false }, effects: ["publishDeadman"] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 222 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | if (code === "ShiftLeft" \|\| code === "ShiftRight") return { state: { ...state, fast: false }, effects: [] }; | Branch, loop or handler | Controls the following block with if (code === "ShiftLeft" \|\| code === "ShiftRight") return { state: { ...state, fast: false }, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 224 | if (code === "KeyC") return { state: { ...state, slow: false }, effects: [] }; | Branch, loop or handler | Controls the following block with if (code === "KeyC") return { state: { ...state, slow: false }, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 225 | return { state, effects: [] }; | Control transfer | Executes return { state, effects: [] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 226 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | case "keydown": { | Branch, loop or handler | Controls the following block with case "keydown": {. | Can change which calls and state updates execute. | Enclosing implementation |
| 228 | const { code, repeat } = event.key; | Assignment / declaration | Sets or initializes state with const { code, repeat } = event.key;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 229 | if (code === "Space" \|\| code === "Escape") return repeat ? { state, effects: [] } : applyStop(state); | Branch, loop or handler | Controls the following block with if (code === "Space" \|\| code === "Escape") return repeat ? { state, effects: [] } : applyStop(state);. | Can change which calls and state updates execute. | Enclosing implementation |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | const motion = MOTION_KEYS[code]; | Assignment / declaration | Sets or initializes state with const motion = MOTION_KEYS[code];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 232 | if (motion) return { state: { ...state, motion: { ...state.motion, [motion]: true } }, effects: [] }; | Branch, loop or handler | Controls the following block with if (motion) return { state: { ...state, motion: { ...state.motion, [motion]: true } }, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | if (code === "KeyZ") { | Branch, loop or handler | Controls the following block with if (code === "KeyZ") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 235 | // A fresh press (not auto-repeat) is required, which also clears a STOP latch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 236 | if (repeat \|\| state.deadman) return { state, effects: [] }; | Branch, loop or handler | Controls the following block with if (repeat \|\| state.deadman) return { state, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 237 | return { state: { ...state, deadman: true, stopLatched: false }, effects: ["publishDeadman"] }; | Control transfer | Executes return { state: { ...state, deadman: true, stopLatched: false }, effects: ["publishDeadman"] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 238 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | if (repeat) return { state, effects: [] }; | Branch, loop or handler | Controls the following block with if (repeat) return { state, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 240 | if (code === "ShiftLeft" \|\| code === "ShiftRight") return { state: { ...state, fast: true }, effects: [] }; | Branch, loop or handler | Controls the following block with if (code === "ShiftLeft" \|\| code === "ShiftRight") return { state: { ...state, fast: true }, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 241 | if (code === "KeyC") return { state: { ...state, slow: true }, effects: [] }; | Branch, loop or handler | Controls the following block with if (code === "KeyC") return { state: { ...state, slow: true }, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 242 | if (code === "KeyX") { | Branch, loop or handler | Controls the following block with if (code === "KeyX") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 243 | return { state: { ...state, executeRequested: !state.executeRequested }, effects: ["publishExecute"] }; | Control transfer | Executes return { state: { ...state, executeRequested: !state.executeRequested }, effects: ["publishExecute"] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 244 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 | if (code === "KeyR") return { state: { ...state, preset: "normal", motion: { ...NO_MOTION } }, effects: [] }; | Branch, loop or handler | Controls the following block with if (code === "KeyR") return { state: { ...state, preset: "normal", motion: { ...NO_MOTION } }, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 246 | if (code === "KeyH") return { state: { ...state, helpVisible: !state.helpVisible }, effects: [] }; | Branch, loop or handler | Controls the following block with if (code === "KeyH") return { state: { ...state, helpVisible: !state.helpVisible }, effects: [] };. | Can change which calls and state updates execute. | Enclosing implementation |
| 247 | const preset = PRESET_KEYS[code]; | Assignment / declaration | Sets or initializes state with const preset = PRESET_KEYS[code];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 248 | if (preset) return teleopReducer(state, { type: "preset", id: preset }); | Branch, loop or handler | Controls the following block with if (preset) return teleopReducer(state, { type: "preset", id: preset });. | Can change which calls and state updates execute. | Enclosing implementation |
| 249 | return { state, effects: [] }; | Control transfer | Executes return { state, effects: [] }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 250 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 | * Which reducer effects may be sent (Stage 13 UI gating; only ever removes). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 256 | * Disabled (no teleop path): nothing. Blocked: no enabling request (deadman | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 257 | * press, execute toggle); STOP and a deadman release still go out. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 258 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 259 | export function effectsToSend( | Type, namespace or function declaration | Introduces export function effectsToSend(. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 260 | effects: TeleopEffect[], | Statement / continuation | Contributes effects: TeleopEffect[], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | next: KeyboardTeleopState, | Statement / continuation | Contributes next: KeyboardTeleopState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | gate: { enabled: boolean; blocked: boolean }, | Statement / continuation | Contributes gate: { enabled: boolean; blocked: boolean }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | ): TeleopEffect[] { | Statement / continuation | Contributes ): TeleopEffect[] { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | if (!gate.enabled) return []; | Branch, loop or handler | Controls the following block with if (!gate.enabled) return [];. | Can change which calls and state updates execute. | Enclosing implementation |
| 265 | if (!gate.blocked) return effects; | Branch, loop or handler | Controls the following block with if (!gate.blocked) return effects;. | Can change which calls and state updates execute. | Enclosing implementation |
| 266 | return effects.filter((e) =&gt; e === "stop" \|\| (e === "publishDeadman" && !next.deadman)); | Control transfer | Executes return effects.filter((e) =&gt; e === "stop" \|\| (e === "publishDeadman" && !next.deadman)); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 267 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | export interface CommandResult { | Statement / continuation | Contributes export interface CommandResult { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | command: Velocity; | Statement / continuation | Contributes command: Velocity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | /** True when any axis was reduced to its limit. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | clamped: boolean; | Statement / continuation | Contributes clamped: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | /** True when any motion key is held. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 274 | moving: boolean; | Statement / continuation | Contributes moving: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | factor: number; | Statement / continuation | Contributes factor: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | function axis(pos: boolean, neg: boolean): number { | Call, signature or argument list | Uses axis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axis |
| 279 | return (pos ? 1 : 0) - (neg ? 1 : 0); | Control transfer | Executes return (pos ? 1 : 0) - (neg ? 1 : 0); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 280 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | function clamp(value: number, limit: number): number { | Call, signature or argument list | Uses clamp in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clamp |
| 283 | return Math.max(-limit, Math.min(limit, value)); | Control transfer | Executes return Math.max(-limit, Math.min(limit, value)); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | /** Velocity request for the current keys. Opposite keys cancel; zero when idle. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 287 | export function computeCommand( | Type, namespace or function declaration | Introduces export function computeCommand(. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 288 | state: KeyboardTeleopState, | Statement / continuation | Contributes state: KeyboardTeleopState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | preset: Velocity, | Statement / continuation | Contributes preset: Velocity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | limits: LocomotionLimits, | Statement / continuation | Contributes limits: LocomotionLimits, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | ): CommandResult { | Statement / continuation | Contributes ): CommandResult { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | // Slow wins when both modifiers are held (the conservative choice). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 293 | const factor = state.slow ? SLOW_FACTOR : state.fast ? FAST_FACTOR : 1; | Assignment / declaration | Sets or initializes state with const factor = state.slow ? SLOW_FACTOR : state.fast ? FAST_FACTOR : 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 294 | const m = state.motion; | Assignment / declaration | Sets or initializes state with const m = state.motion;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 295 | const raw = { | Assignment / declaration | Sets or initializes state with const raw = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 296 | vx: axis(m.forward, m.backward) * preset.vx * factor, | Call, signature or argument list | Uses axis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axis |
| 297 | vy: axis(m.left, m.right) * preset.vy * factor, | Call, signature or argument list | Uses axis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axis |
| 298 | vyaw: axis(m.rotateLeft, m.rotateRight) * preset.vyaw * factor, | Call, signature or argument list | Uses axis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axis |
| 299 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | const command = { | Assignment / declaration | Sets or initializes state with const command = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 301 | vx: clamp(raw.vx, limits.vx_max), | Call, signature or argument list | Uses clamp in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clamp |
| 302 | vy: clamp(raw.vy, limits.vy_max), | Call, signature or argument list | Uses clamp in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clamp |
| 303 | vyaw: clamp(raw.vyaw, limits.vyaw_max), | Call, signature or argument list | Uses clamp in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clamp |
| 304 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 | // Normalise -0 so the UI never shows "-0.00". | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 306 | for (const k of ["vx", "vy", "vyaw"] as const) if (Object.is(command[k], -0)) command[k] = 0; | Branch, loop or handler | Controls the following block with for (const k of ["vx", "vy", "vyaw"] as const) if (Object.is(command[k], -0)) command[k] = 0;. | Can change which calls and state updates execute. | Enclosing implementation |
| 307 | return { | Control transfer | Executes return { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 308 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | clamped: command.vx !== raw.vx \|\| command.vy !== raw.vy \|\| command.vyaw !== raw.vyaw, | Statement / continuation | Contributes clamped: command.vx !== raw.vx \|\| command.vy !== raw.vy \|\| command.vyaw !== raw.vyaw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | moving: Object.values(m).some(Boolean), | Call, signature or argument list | Uses Object.values in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Object.values |
| 311 | factor, | Statement / continuation | Contributes factor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | /** Why the page must not send anything right now, or null when it may. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 316 | export function sendBlockReason(args: { | Type, namespace or function declaration | Introduces export function sendBlockReason(args: {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 317 | socket: string; | Statement / continuation | Contributes socket: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | frozen: string \| null; | Statement / continuation | Contributes frozen: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | /** Why the backend does not accept motion commands now (Stage 10/11), or null. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 320 | commandBlock?: string \| null; | Statement / continuation | Contributes commandBlock?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | teleopState: string \| null; | Statement / continuation | Contributes teleopState: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | stopLatched: boolean; | Statement / continuation | Contributes stopLatched: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | focused: boolean; | Statement / continuation | Contributes focused: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | }): string \| null { | Statement / continuation | Contributes }): string \| null { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | if (args.socket !== "CONNECTED" \|\| args.frozen) return "Backend link not live"; | Branch, loop or handler | Controls the following block with if (args.socket !== "CONNECTED" \|\| args.frozen) return "Backend link not live";. | Can change which calls and state updates execute. | Enclosing implementation |
| 326 | if (args.commandBlock) return args.commandBlock; | Branch, loop or handler | Controls the following block with if (args.commandBlock) return args.commandBlock;. | Can change which calls and state updates execute. | Enclosing implementation |
| 327 | if (!args.focused) return "Keyboard inactive: click the page to focus"; | Branch, loop or handler | Controls the following block with if (!args.focused) return "Keyboard inactive: click the page to focus";. | Can change which calls and state updates execute. | Enclosing implementation |
| 328 | if (args.stopLatched) return "STOP latched: release and press Z to resume"; | Branch, loop or handler | Controls the following block with if (args.stopLatched) return "STOP latched: release and press Z to resume";. | Can change which calls and state updates execute. | Enclosing implementation |
| 329 | if (args.teleopState === "UNAVAILABLE") return "Teleop node not running"; | Branch, loop or handler | Controls the following block with if (args.teleopState === "UNAVAILABLE") return "Teleop node not running";. | Can change which calls and state updates execute. | Enclosing implementation |
| 330 | if (args.teleopState === "STALE") return "Teleop status stale"; | Branch, loop or handler | Controls the following block with if (args.teleopState === "STALE") return "Teleop status stale";. | Can change which calls and state updates execute. | Enclosing implementation |
| 331 | if (args.teleopState === "ERROR") return "Teleop status error"; | Branch, loop or handler | Controls the following block with if (args.teleopState === "ERROR") return "Teleop status error";. | Can change which calls and state updates execute. | Enclosing implementation |
| 332 | return null; | Control transfer | Executes return null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 333 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 336 | * The robot a keyboard command may go to (Stage 14): the active robot, only | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 337 | * while it has a teleop path (`enabled`) and the keyboard state was built for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 338 | * it (`owner`). Otherwise null, and nothing is sent: a command is never | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 339 | * redirected to a newly selected robot and never relies on the server's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 340 | * notion of the active robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 341 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 342 | export function commandTarget&lt;Id extends string&gt;(owner: Id \| null, active: Id \| null, enabled: boolean): Id \| null { | Type, namespace or function declaration | Introduces export function commandTarget&lt;Id extends string&gt;(owner: Id \| null, active: Id \| null, enabled: boolean): Id \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 343 | return enabled && active !== null && owner === active ? active : null; | Control transfer | Executes return enabled && active !== null && owner === active ? active : null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 344 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b4f89dd1eb9451"></a>

#### 10.712 Booster_T2/dashboard/frontend/src/utils/motionPoses.ts

- Package and format — · typescript · browser / Node.js build. 85 lines.
- Role motionPoses — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Card thumbnails for the motion catalog. The images are rendered from the
    3   * official T2 URDF by dashboard/scripts/render_t2_poses.py with hand-picked
    4   * joint angles that resemble each action. They are illustrations only and
    5   * say nothing about how the Booster controller performs the motion.
    6   */
    7  import type { MotionAction, MotionCategoryKey } from "@/types/motions";
    8  
    9  const FILES = import.meta.glob<string>("../assets/poses/*.png", { eager: true, import: "default" });
   10  const POSES: Record<string, string> = Object.fromEntries(
   11    Object.entries(FILES).map(([path, url]) => [path.replace(/^.*\/(.+)\.png$/, "$1"), url]),
   12  );
   13  
   14  /** Action id -> pose name; `~` mirrors the image (the opposite side). */
   15  const BY_ACTION: Record<string, string> = {
   16    mode_prepare: "stand",
   17    mode_walking: "walk",
   18    mode_damping: "damping",
   19    get_up: "crouch",
   20    get_up_walking: "rise",
   21    lie_down: "lie",
   22    get_up_soccer: "crouch",
   23    wave_hand: "wave",
   24    handshake: "handshake",
   25    hand_on_chest: "chest",
   26    dance_bow_and_arrow: "bow",
   27    dance_charleston: "dance",
   28    dance: "dance",
   29    lion_dance: "lion",
   30    shoot: "kick",
   31    visual_kick: "kick",
   32    wbc_gait_enter: "walk",
   33    wbc_gait_exit: "stand",
   34    head_center: "stand",
   35    head_yaw_pos: "head_yaw",
   36    head_yaw_neg: "~head_yaw",
   37    head_pitch_pos: "head_pitch",
   38    head_pitch_neg: "head_pitch",
   39    hand_ee_move: "reach_right",
   40    dual_hand_ee_move: "reach_both",
   41    hand_ee_stop: "stand",
   42    upper_body_custom: "upper_body",
   43  };
   44  
   45  const BY_CATEGORY: Record<MotionCategoryKey, string> = {
   46    posture: "stand",
   47    builtin: "wave",
   48    head: "stand",
   49    arms: "reach_both",
   50    gripper: "reach_right",
   51    dexterous_hand: "reach_right",
   52    trajectory: "upper_body",
   53  };
   54  
   55  export interface PoseImage {
   56    src: string;
   57    mirrored: boolean;
   58  }
   59  
   60  /** The robot the renders show: other robots' catalogs get no thumbnail (Stage 15). */
   61  const POSE_ROBOT_ID = "booster_t2";
   62  
   63  export function poseFor(action: Pick<MotionAction, "id" | "category">, robotId: string): PoseImage | null {
   64    if (robotId !== POSE_ROBOT_ID) return null;
   65    let name = BY_ACTION[action.id];
   66    if (!name && (action.category === "gripper" || action.category === "dexterous_hand")) {
   67      name = action.id.endsWith("_left") ? "reach_left" : "reach_right";
   68    }
   69    name ??= BY_CATEGORY[action.category];
   70    if (!name) return null;
   71    const mirrored = name.startsWith("~");
   72    const src = POSES[name.replace(/^~/, "")];
   73    return src ? { src, mirrored } : null;
   74  }
   75  
   76  /** Render for a locomotion tile (walking or standing), for the robot the renders show; null for any other robot. */
   77  export function locomotionPose(robotId: string, moving: boolean): string | null {
   78    if (robotId !== POSE_ROBOT_ID) return null;
   79    return POSES[moving ? "walk" : "stand"] ?? null;
   80  }
   81  
   82  /** Head render for the head-angle box, for the robot the renders show; null otherwise. */
   83  export function headPose(robotId: string): string | null {
   84    return robotId === POSE_ROBOT_ID ? (POSES.head_pitch ?? null) : null;
   85  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Card thumbnails for the motion catalog. The images are rendered from the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * official T2 URDF by dashboard/scripts/render_t2_poses.py with hand-picked | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * joint angles that resemble each action. They are illustrations only and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * say nothing about how the Booster controller performs the motion. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import type { MotionAction, MotionCategoryKey } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionAction, MotionCategoryKey } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | const FILES = import.meta.glob&lt;string&gt;("../assets/poses/*.png", { eager: true, import: "default" }); | Assignment / declaration | Sets or initializes state with const FILES = import.meta.glob&lt;string&gt;("../assets/poses/*.png", { eager: true, import: "default" });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | const POSES: Record&lt;string, string&gt; = Object.fromEntries( | Assignment / declaration | Sets or initializes state with const POSES: Record&lt;string, string&gt; = Object.fromEntries(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | Object.entries(FILES).map(([path, url]) =&gt; [path.replace(/^.*\\/(.+)\\.png$/, "$1"), url]), | Call, signature or argument list | Uses Object.entries in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Object.entries |
| 12 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | /** Action id -&gt; pose name; `~` mirrors the image (the opposite side). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | const BY_ACTION: Record&lt;string, string&gt; = { | Assignment / declaration | Sets or initializes state with const BY_ACTION: Record&lt;string, string&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | mode_prepare: "stand", | Statement / continuation | Contributes mode_prepare: "stand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | mode_walking: "walk", | Statement / continuation | Contributes mode_walking: "walk", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | mode_damping: "damping", | Statement / continuation | Contributes mode_damping: "damping", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | get_up: "crouch", | Statement / continuation | Contributes get_up: "crouch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | get_up_walking: "rise", | Statement / continuation | Contributes get_up_walking: "rise", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | lie_down: "lie", | Statement / continuation | Contributes lie_down: "lie", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | get_up_soccer: "crouch", | Statement / continuation | Contributes get_up_soccer: "crouch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | wave_hand: "wave", | Statement / continuation | Contributes wave_hand: "wave", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | handshake: "handshake", | Statement / continuation | Contributes handshake: "handshake", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | hand_on_chest: "chest", | Statement / continuation | Contributes hand_on_chest: "chest", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | dance_bow_and_arrow: "bow", | Statement / continuation | Contributes dance_bow_and_arrow: "bow", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | dance_charleston: "dance", | Statement / continuation | Contributes dance_charleston: "dance", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | dance: "dance", | Statement / continuation | Contributes dance: "dance", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | lion_dance: "lion", | Statement / continuation | Contributes lion_dance: "lion", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | shoot: "kick", | Statement / continuation | Contributes shoot: "kick", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | visual_kick: "kick", | Statement / continuation | Contributes visual_kick: "kick", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | wbc_gait_enter: "walk", | Statement / continuation | Contributes wbc_gait_enter: "walk", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | wbc_gait_exit: "stand", | Statement / continuation | Contributes wbc_gait_exit: "stand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | head_center: "stand", | Statement / continuation | Contributes head_center: "stand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | head_yaw_pos: "head_yaw", | Statement / continuation | Contributes head_yaw_pos: "head_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | head_yaw_neg: "~head_yaw", | Statement / continuation | Contributes head_yaw_neg: "~head_yaw", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | head_pitch_pos: "head_pitch", | Statement / continuation | Contributes head_pitch_pos: "head_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | head_pitch_neg: "head_pitch", | Statement / continuation | Contributes head_pitch_neg: "head_pitch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | hand_ee_move: "reach_right", | Statement / continuation | Contributes hand_ee_move: "reach_right", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | dual_hand_ee_move: "reach_both", | Statement / continuation | Contributes dual_hand_ee_move: "reach_both", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | hand_ee_stop: "stand", | Statement / continuation | Contributes hand_ee_stop: "stand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | upper_body_custom: "upper_body", | Statement / continuation | Contributes upper_body_custom: "upper_body", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | const BY_CATEGORY: Record&lt;MotionCategoryKey, string&gt; = { | Assignment / declaration | Sets or initializes state with const BY_CATEGORY: Record&lt;MotionCategoryKey, string&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | posture: "stand", | Statement / continuation | Contributes posture: "stand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | builtin: "wave", | Statement / continuation | Contributes builtin: "wave", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | head: "stand", | Statement / continuation | Contributes head: "stand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | arms: "reach_both", | Statement / continuation | Contributes arms: "reach_both", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | gripper: "reach_right", | Statement / continuation | Contributes gripper: "reach_right", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | dexterous_hand: "reach_right", | Statement / continuation | Contributes dexterous_hand: "reach_right", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | trajectory: "upper_body", | Statement / continuation | Contributes trajectory: "upper_body", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | export interface PoseImage { | Statement / continuation | Contributes export interface PoseImage { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | src: string; | Statement / continuation | Contributes src: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | mirrored: boolean; | Statement / continuation | Contributes mirrored: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | /** The robot the renders show: other robots' catalogs get no thumbnail (Stage 15). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | const POSE_ROBOT_ID = "booster_t2"; | Assignment / declaration | Sets or initializes state with const POSE_ROBOT_ID = "booster_t2";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | export function poseFor(action: Pick&lt;MotionAction, "id" \| "category"&gt;, robotId: string): PoseImage \| null { | Type, namespace or function declaration | Introduces export function poseFor(action: Pick&lt;MotionAction, "id" \| "category"&gt;, robotId: string): PoseImage \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 64 | if (robotId !== POSE_ROBOT_ID) return null; | Branch, loop or handler | Controls the following block with if (robotId !== POSE_ROBOT_ID) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | let name = BY_ACTION[action.id]; | Assignment / declaration | Sets or initializes state with let name = BY_ACTION[action.id];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | if (!name && (action.category === "gripper" \|\| action.category === "dexterous_hand")) { | Branch, loop or handler | Controls the following block with if (!name && (action.category === "gripper" \|\| action.category === "dexterous_hand")) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | name = action.id.endsWith("_left") ? "reach_left" : "reach_right"; | Assignment / declaration | Sets or initializes state with name = action.id.endsWith("_left") ? "reach_left" : "reach_right";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | name ??= BY_CATEGORY[action.category]; | Assignment / declaration | Sets or initializes state with name ??= BY_CATEGORY[action.category];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | if (!name) return null; | Branch, loop or handler | Controls the following block with if (!name) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 71 | const mirrored = name.startsWith("~"); | Assignment / declaration | Sets or initializes state with const mirrored = name.startsWith("~");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | const src = POSES[name.replace(/^~/, "")]; | Assignment / declaration | Sets or initializes state with const src = POSES[name.replace(/^~/, "")];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | return src ? { src, mirrored } : null; | Control transfer | Executes return src ? { src, mirrored } : null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | /** Render for a locomotion tile (walking or standing), for the robot the renders show; null for any other robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | export function locomotionPose(robotId: string, moving: boolean): string \| null { | Type, namespace or function declaration | Introduces export function locomotionPose(robotId: string, moving: boolean): string \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 78 | if (robotId !== POSE_ROBOT_ID) return null; | Branch, loop or handler | Controls the following block with if (robotId !== POSE_ROBOT_ID) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 79 | return POSES[moving ? "walk" : "stand"] ?? null; | Control transfer | Executes return POSES[moving ? "walk" : "stand"] ?? null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | /** Head render for the head-angle box, for the robot the renders show; null otherwise. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | export function headPose(robotId: string): string \| null { | Type, namespace or function declaration | Introduces export function headPose(robotId: string): string \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 84 | return robotId === POSE_ROBOT_ID ? (POSES.head_pitch ?? null) : null; | Control transfer | Executes return robotId === POSE_ROBOT_ID ? (POSES.head_pitch ?? null) : null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-129b4ab90cc2de"></a>

#### 10.713 Booster_T2/dashboard/frontend/src/utils/motionView.ts

- Package and format — · typescript · browser / Node.js build. 63 lines.
- Role motionView — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Display of the robot-neutral motion model (Stage 16). Robot-specific facts
    3   * (`action.extensions`) are shown generically when a robot reports them; no
    4   * common UI needs them.
    5   */
    6  import { ACTIVE_STATES, type MotionAction, type MotionState } from "@/types/motions";
    7  import type { Tone } from "./status";
    8  
    9  const STATES: Record<MotionState, { label: string; tone: Tone; text: string }> = {
   10    VALIDATED: { label: "VALIDATED", tone: "dryrun", text: "Validated (dry run)" },
   11    REJECTED: { label: "REJECTED", tone: "error", text: "Rejected" },
   12    ACCEPTED: { label: "ACCEPTED", tone: "info", text: "Accepted" },
   13    RUNNING: { label: "RUNNING", tone: "info", text: "Running" },
   14    COMPLETED: { label: "COMPLETED", tone: "ok", text: "Completed" },
   15    ACKNOWLEDGED: { label: "ACKNOWLEDGED", tone: "info", text: "Acknowledged (completion not reported)" },
   16    FAILED: { label: "FAILED", tone: "error", text: "Failed" },
   17    TIMED_OUT: { label: "TIMED OUT", tone: "warn", text: "Timed out" },
   18    UNCONFIRMED: { label: "UNCONFIRMED", tone: "warn", text: "Outcome unknown" },
   19  };
   20  
   21  /** Operator wording of an unmet physical-execution prerequisite (Stage 22). */
   22  export const PHYSICAL_REASON_TEXT: Record<string, string> = {
   23    supports_physical: "No hardware adapter for this robot",
   24    backend_configured: "Hardware backend not configured",
   25    policy_enabled: "Physical execution disabled by project policy",
   26    target_active: "Robot is not the active robot",
   27    not_switching: "A robot switch is in progress",
   28    runtime_ready: "Robot runtime not running",
   29    link_connected: "Command path not connected",
   30    telemetry_fresh: "Robot telemetry stale",
   31    capability_available: "Motions capability unavailable",
   32    robot_prerequisites_met: "Robot-specific prerequisites not met",
   33    hardware_accepted: "Hardware acceptance pending",
   34  };
   35  
   36  /** The request is still in progress (ACCEPTED / RUNNING). */
   37  export const isActiveState = (state: MotionState) => (ACTIVE_STATES as readonly string[]).includes(state);
   38  
   39  /** How the request was handled: what decided its state. */
   40  export function backendText(backend: string | undefined): string {
   41    return backend === "simulation" ? "Simulation" : backend === "hardware" ? "Robot" : "Validation";
   42  }
   43  
   44  /** Badge label, tone and plain text of a request's lifecycle state. */
   45  export function motionStateView(state: MotionState): { label: string; tone: Tone; text: string } {
   46    return STATES[state] ?? { label: String(state).toUpperCase(), tone: "neutral", text: String(state) };
   47  }
   48  
   49  const humanize = (key: string) => (key.charAt(0).toUpperCase() + key.slice(1)).replace(/_/g, " ");
   50  
   51  /** The action's robot-specific facts as "Key: value" lines; [] when it has none. */
   52  export function extensionLines(action: Pick<MotionAction, "extensions">): string[] {
   53    return Object.entries(action.extensions ?? {})
   54      .filter(([, v]) => v !== null && v !== undefined && v !== "")
   55      .map(([k, v]) => `${humanize(k)}: ${typeof v === "string" ? v : JSON.stringify(v)}`);
   56  }
   57  
   58  /** Tooltip text: availability, requirement, hazard, then any robot-specific facts. */
   59  export function actionNotes(action: MotionAction): string {
   60    return [action.availability_detail, action.requirement, action.hazard && `Hazard: ${action.hazard}`, ...extensionLines(action)]
   61      .filter(Boolean)
   62      .join("\n");
   63  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Display of the robot-neutral motion model (Stage 16). Robot-specific facts | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * (`action.extensions`) are shown generically when a robot reports them; no | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * common UI needs them. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { ACTIVE_STATES, type MotionAction, type MotionState } from "@/types/motions"; | Statement / continuation | Contributes import { ACTIVE_STATES, type MotionAction, type MotionState } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { Tone } from "./status"; | Statement / continuation | Contributes import type { Tone } from "./status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | const STATES: Record&lt;MotionState, { label: string; tone: Tone; text: string }&gt; = { | Assignment / declaration | Sets or initializes state with const STATES: Record&lt;MotionState, { label: string; tone: Tone; text: string }&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | VALIDATED: { label: "VALIDATED", tone: "dryrun", text: "Validated (dry run)" }, | Call, signature or argument list | Uses Validated in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Validated |
| 11 | REJECTED: { label: "REJECTED", tone: "error", text: "Rejected" }, | Statement / continuation | Contributes REJECTED: { label: "REJECTED", tone: "error", text: "Rejected" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ACCEPTED: { label: "ACCEPTED", tone: "info", text: "Accepted" }, | Statement / continuation | Contributes ACCEPTED: { label: "ACCEPTED", tone: "info", text: "Accepted" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | RUNNING: { label: "RUNNING", tone: "info", text: "Running" }, | Statement / continuation | Contributes RUNNING: { label: "RUNNING", tone: "info", text: "Running" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | COMPLETED: { label: "COMPLETED", tone: "ok", text: "Completed" }, | Statement / continuation | Contributes COMPLETED: { label: "COMPLETED", tone: "ok", text: "Completed" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ACKNOWLEDGED: { label: "ACKNOWLEDGED", tone: "info", text: "Acknowledged (completion not reported)" }, | Call, signature or argument list | Uses Acknowledged in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Acknowledged |
| 16 | FAILED: { label: "FAILED", tone: "error", text: "Failed" }, | Statement / continuation | Contributes FAILED: { label: "FAILED", tone: "error", text: "Failed" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | TIMED_OUT: { label: "TIMED OUT", tone: "warn", text: "Timed out" }, | Statement / continuation | Contributes TIMED_OUT: { label: "TIMED OUT", tone: "warn", text: "Timed out" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | UNCONFIRMED: { label: "UNCONFIRMED", tone: "warn", text: "Outcome unknown" }, | Statement / continuation | Contributes UNCONFIRMED: { label: "UNCONFIRMED", tone: "warn", text: "Outcome unknown" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | /** Operator wording of an unmet physical-execution prerequisite (Stage 22). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | export const PHYSICAL_REASON_TEXT: Record&lt;string, string&gt; = { | Assignment / declaration | Sets or initializes state with export const PHYSICAL_REASON_TEXT: Record&lt;string, string&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | supports_physical: "No hardware adapter for this robot", | Statement / continuation | Contributes supports_physical: "No hardware adapter for this robot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | backend_configured: "Hardware backend not configured", | Statement / continuation | Contributes backend_configured: "Hardware backend not configured", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | policy_enabled: "Physical execution disabled by project policy", | Statement / continuation | Contributes policy_enabled: "Physical execution disabled by project policy", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | target_active: "Robot is not the active robot", | Statement / continuation | Contributes target_active: "Robot is not the active robot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | not_switching: "A robot switch is in progress", | Statement / continuation | Contributes not_switching: "A robot switch is in progress", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | runtime_ready: "Robot runtime not running", | Statement / continuation | Contributes runtime_ready: "Robot runtime not running", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | link_connected: "Command path not connected", | Statement / continuation | Contributes link_connected: "Command path not connected", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | telemetry_fresh: "Robot telemetry stale", | Statement / continuation | Contributes telemetry_fresh: "Robot telemetry stale", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | capability_available: "Motions capability unavailable", | Statement / continuation | Contributes capability_available: "Motions capability unavailable", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | robot_prerequisites_met: "Robot-specific prerequisites not met", | Statement / continuation | Contributes robot_prerequisites_met: "Robot-specific prerequisites not met", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | hardware_accepted: "Hardware acceptance pending", | Statement / continuation | Contributes hardware_accepted: "Hardware acceptance pending", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | /** The request is still in progress (ACCEPTED / RUNNING). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | export const isActiveState = (state: MotionState) =&gt; (ACTIVE_STATES as readonly string[]).includes(state); | Assignment / declaration | Sets or initializes state with export const isActiveState = (state: MotionState) =&gt; (ACTIVE_STATES as readonly string[]).includes(state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | /** How the request was handled: what decided its state. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | export function backendText(backend: string \| undefined): string { | Type, namespace or function declaration | Introduces export function backendText(backend: string \| undefined): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 41 | return backend === "simulation" ? "Simulation" : backend === "hardware" ? "Robot" : "Validation"; | Control transfer | Executes return backend === "simulation" ? "Simulation" : backend === "hardware" ? "Robot" : "Validation"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | /** Badge label, tone and plain text of a request's lifecycle state. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | export function motionStateView(state: MotionState): { label: string; tone: Tone; text: string } { | Type, namespace or function declaration | Introduces export function motionStateView(state: MotionState): { label: string; tone: Tone; text: string } {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 46 | return STATES[state] ?? { label: String(state).toUpperCase(), tone: "neutral", text: String(state) }; | Control transfer | Executes return STATES[state] ?? { label: String(state).toUpperCase(), tone: "neutral", text: String(state) }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | const humanize = (key: string) =&gt; (key.charAt(0).toUpperCase() + key.slice(1)).replace(/_/g, " "); | Assignment / declaration | Sets or initializes state with const humanize = (key: string) =&gt; (key.charAt(0).toUpperCase() + key.slice(1)).replace(/_/g, " ");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | /** The action's robot-specific facts as "Key: value" lines; [] when it has none. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | export function extensionLines(action: Pick&lt;MotionAction, "extensions"&gt;): string[] { | Type, namespace or function declaration | Introduces export function extensionLines(action: Pick&lt;MotionAction, "extensions"&gt;): string[] {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 53 | return Object.entries(action.extensions ?? {}) | Control transfer | Executes return Object.entries(action.extensions ?? {}) to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | .filter(([, v]) =&gt; v !== null && v !== undefined && v !== "") | Call, signature or argument list | Uses .filter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .filter |
| 55 | .map(([k, v]) =&gt; `${humanize(k)}: ${typeof v === "string" ? v : JSON.stringify(v)}`); | Call, signature or argument list | Uses .map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .map |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | /** Tooltip text: availability, requirement, hazard, then any robot-specific facts. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | export function actionNotes(action: MotionAction): string { | Type, namespace or function declaration | Introduces export function actionNotes(action: MotionAction): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 60 | return [action.availability_detail, action.requirement, action.hazard && `Hazard: ${action.hazard}`, ...extensionLines(action)] | Control transfer | Executes return [action.availability_detail, action.requirement, action.hazard && `Hazard: ${action.hazard}`, ...extensionLines(action)] to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | .filter(Boolean) | Call, signature or argument list | Uses .filter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .filter |
| 62 | .join("\\n"); | Call, signature or argument list | Uses .join in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .join |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-bc6b0395d37681"></a>

#### 10.714 Booster_T2/dashboard/frontend/src/utils/occupancyGrid.test.ts

- Package and format — · typescript · browser / Node.js build. 70 lines.
- Role occupancyGrid.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  import { describe, expect, it } from "vitest";
    2  import type { OccupancyGrid } from "@/types/mapping";
    3  import { gridFromResponse, gridToRgba, knownBounds, parseColor, scaleStep, unionBounds, type MapPalette } from "./occupancyGrid";
    4  
    5  const PALETTE: MapPalette = { free: [10, 20, 30, 255], occupied: [250, 240, 230, 255], unknown: [0, 0, 0, 0] };
    6  
    7  /** 3 x 2 cells, row 0 at the origin: [free, occupied, unknown] / [50 %, unknown, free]. */
    8  const GRID: OccupancyGrid = { width: 3, height: 2, resolution: 0.5, originX: -1, originY: 2, cells: new Uint8Array([0, 100, 255, 50, 255, 0]) };
    9  
   10  const pixel = (rgba: Uint8ClampedArray, i: number) => [...rgba.slice(i * 4, i * 4 + 4)];
   11  
   12  describe("occupancy grid drawing", () => {
   13    it("draws the grid's top row first, with the map colours", () => {
   14      const rgba = gridToRgba(GRID, PALETTE);
   15      expect(rgba).toHaveLength(3 * 2 * 4);
   16      // image row 0 = grid row 1 (y up in the map, down in the image)
   17      expect(pixel(rgba, 0)).toEqual([130, 130, 130, 255]); // 50 %: halfway between free and occupied
   18      expect(pixel(rgba, 1)).toEqual([0, 0, 0, 0]);
   19      expect(pixel(rgba, 2)).toEqual([10, 20, 30, 255]);
   20      expect(pixel(rgba, 3)).toEqual([10, 20, 30, 255]);
   21      expect(pixel(rgba, 4)).toEqual([250, 240, 230, 255]);
   22      expect(pixel(rgba, 5)).toEqual([0, 0, 0, 0]);
   23    });
   24  
   25    it("reads the colour tokens", () => {
   26      expect(parseColor("#33486b")).toEqual([0x33, 0x48, 0x6b, 255]);
   27      expect(parseColor(" #fff ")).toEqual([255, 255, 255, 255]);
   28      expect(parseColor("#0b132280")).toEqual([0x0b, 0x13, 0x22, 0x80]);
   29      expect(parseColor("rgba(255, 255, 255, 0.5)")).toEqual([255, 255, 255, 128]);
   30      expect(parseColor("rgb(1 2 3)")).toEqual([1, 2, 3, 255]);
   31      expect(parseColor("transparent")).toEqual([0, 0, 0, 0]);
   32      expect(parseColor("var(--x)")).toBeNull();
   33      expect(parseColor("#12345")).toBeNull();
   34    });
   35  });
   36  
   37  describe("occupancy grid responses", () => {
   38    const headers = (h: Record<string, string>) => new Headers({ "X-Map-Width": "3", "X-Map-Height": "2", "X-Map-Resolution": "0.050000", "X-Map-Origin-X": "-6.2", "X-Map-Origin-Y": "-4", ...h });
   39  
   40    it("takes the size and origin from the headers", () => {
   41      const grid = gridFromResponse(headers({}), new Uint8Array([0, 1, 2, 3, 4, 5]).buffer);
   42      expect(grid).toMatchObject({ width: 3, height: 2, resolution: 0.05, originX: -6.2, originY: -4 });
   43      expect([...grid!.cells]).toEqual([0, 1, 2, 3, 4, 5]);
   44    });
   45  
   46    it("refuses cells that do not match the headers", () => {
   47      expect(gridFromResponse(headers({}), new ArrayBuffer(5))).toBeNull();
   48      expect(gridFromResponse(headers({ "X-Map-Resolution": "0" }), new ArrayBuffer(6))).toBeNull();
   49      expect(gridFromResponse(headers({ "X-Map-Width": "1.5" }), new ArrayBuffer(6))).toBeNull();
   50      expect(gridFromResponse(new Headers(), new ArrayBuffer(0))).toBeNull();
   51    });
   52  });
   53  
   54  describe("map view", () => {
   55    it("fits the known cells, not the unknown margin", () => {
   56      expect(knownBounds(GRID)).toEqual({ minX: -1, maxX: 0.5, minY: 2, maxY: 3 });
   57      const margin: OccupancyGrid = { ...GRID, cells: new Uint8Array([255, 255, 255, 255, 0, 255]) };
   58      expect(knownBounds(margin)).toEqual({ minX: -0.5, maxX: 0, minY: 2.5, maxY: 3 });
   59      expect(knownBounds({ ...GRID, cells: new Uint8Array(6).fill(255) })).toBeNull();
   60    });
   61  
   62    it("grows the view with the trajectory and the robot", () => {
   63      expect(unionBounds([knownBounds(GRID)], [[4, -1]])).toEqual({ minX: -1, maxX: 4, minY: -1, maxY: 3 });
   64      expect(unionBounds([null], [])).toBeNull();
   65    });
   66  
   67    it("picks round scale-bar lengths", () => {
   68      expect([2, 8, 16, 40, 100, 800].map(scaleStep)).toEqual([0.5, 1, 2, 5, 20, 100]);
   69    });
   70  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import type { OccupancyGrid } from "@/types/mapping"; | Statement / continuation | Contributes import type { OccupancyGrid } from "@/types/mapping"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { gridFromResponse, gridToRgba, knownBounds, parseColor, scaleStep, unionBounds, type MapPalette } from "./occupancyGrid"; | Statement / continuation | Contributes import { gridFromResponse, gridToRgba, knownBounds, parseColor, scaleStep, unionBounds, type MapPalette } from "./occupancyGrid"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const PALETTE: MapPalette = { free: [10, 20, 30, 255], occupied: [250, 240, 230, 255], unknown: [0, 0, 0, 0] }; | Assignment / declaration | Sets or initializes state with const PALETTE: MapPalette = { free: [10, 20, 30, 255], occupied: [250, 240, 230, 255], unknown: [0, 0, 0, 0] };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | /** 3 x 2 cells, row 0 at the origin: [free, occupied, unknown] / [50 %, unknown, free]. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | const GRID: OccupancyGrid = { width: 3, height: 2, resolution: 0.5, originX: -1, originY: 2, cells: new Uint8Array([0, 100, 255, 50, 255, 0]) }; | Assignment / declaration | Sets or initializes state with const GRID: OccupancyGrid = { width: 3, height: 2, resolution: 0.5, originX: -1, originY: 2, cells: new Uint8Array([0, 100, 255, 50, 255, 0]) };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | const pixel = (rgba: Uint8ClampedArray, i: number) =&gt; [...rgba.slice(i * 4, i * 4 + 4)]; | Assignment / declaration | Sets or initializes state with const pixel = (rgba: Uint8ClampedArray, i: number) =&gt; [...rgba.slice(i * 4, i * 4 + 4)];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | describe("occupancy grid drawing", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 13 | it("draws the grid's top row first, with the map colours", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 14 | const rgba = gridToRgba(GRID, PALETTE); | Assignment / declaration | Sets or initializes state with const rgba = gridToRgba(GRID, PALETTE);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | expect(rgba).toHaveLength(3 * 2 * 4); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 16 | // image row 0 = grid row 1 (y up in the map, down in the image) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | expect(pixel(rgba, 0)).toEqual([130, 130, 130, 255]); // 50 %: halfway between free and occupied | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 18 | expect(pixel(rgba, 1)).toEqual([0, 0, 0, 0]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 19 | expect(pixel(rgba, 2)).toEqual([10, 20, 30, 255]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 20 | expect(pixel(rgba, 3)).toEqual([10, 20, 30, 255]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 21 | expect(pixel(rgba, 4)).toEqual([250, 240, 230, 255]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 22 | expect(pixel(rgba, 5)).toEqual([0, 0, 0, 0]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 23 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | it("reads the colour tokens", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 26 | expect(parseColor("#33486b")).toEqual([0x33, 0x48, 0x6b, 255]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 27 | expect(parseColor(" #fff ")).toEqual([255, 255, 255, 255]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 28 | expect(parseColor("#0b132280")).toEqual([0x0b, 0x13, 0x22, 0x80]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 29 | expect(parseColor("rgba(255, 255, 255, 0.5)")).toEqual([255, 255, 255, 128]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 30 | expect(parseColor("rgb(1 2 3)")).toEqual([1, 2, 3, 255]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 31 | expect(parseColor("transparent")).toEqual([0, 0, 0, 0]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 32 | expect(parseColor("var(--x)")).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 33 | expect(parseColor("#12345")).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 34 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | describe("occupancy grid responses", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 38 | const headers = (h: Record&lt;string, string&gt;) =&gt; new Headers({ "X-Map-Width": "3", "X-Map-Height": "2", "X-Map-Resolution": "0.050000", "X-Map-Origin-X": "-6.2", "X-Map-Origin-Y": "-4", ...h }); | Assignment / declaration | Sets or initializes state with const headers = (h: Record&lt;string, string&gt;) =&gt; new Headers({ "X-Map-Width": "3", "X-Map-Height": "2", "X-Map-Resolution": "0.050000", "X-Map-Ori…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | it("takes the size and origin from the headers", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 41 | const grid = gridFromResponse(headers({}), new Uint8Array([0, 1, 2, 3, 4, 5]).buffer); | Assignment / declaration | Sets or initializes state with const grid = gridFromResponse(headers({}), new Uint8Array([0, 1, 2, 3, 4, 5]).buffer);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | expect(grid).toMatchObject({ width: 3, height: 2, resolution: 0.05, originX: -6.2, originY: -4 }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 43 | expect([...grid!.cells]).toEqual([0, 1, 2, 3, 4, 5]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 44 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | it("refuses cells that do not match the headers", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 47 | expect(gridFromResponse(headers({}), new ArrayBuffer(5))).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 48 | expect(gridFromResponse(headers({ "X-Map-Resolution": "0" }), new ArrayBuffer(6))).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 49 | expect(gridFromResponse(headers({ "X-Map-Width": "1.5" }), new ArrayBuffer(6))).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 50 | expect(gridFromResponse(new Headers(), new ArrayBuffer(0))).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 51 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | describe("map view", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 55 | it("fits the known cells, not the unknown margin", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 56 | expect(knownBounds(GRID)).toEqual({ minX: -1, maxX: 0.5, minY: 2, maxY: 3 }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 57 | const margin: OccupancyGrid = { ...GRID, cells: new Uint8Array([255, 255, 255, 255, 0, 255]) }; | Assignment / declaration | Sets or initializes state with const margin: OccupancyGrid = { ...GRID, cells: new Uint8Array([255, 255, 255, 255, 0, 255]) };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | expect(knownBounds(margin)).toEqual({ minX: -0.5, maxX: 0, minY: 2.5, maxY: 3 }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 59 | expect(knownBounds({ ...GRID, cells: new Uint8Array(6).fill(255) })).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 60 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | it("grows the view with the trajectory and the robot", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 63 | expect(unionBounds([knownBounds(GRID)], [[4, -1]])).toEqual({ minX: -1, maxX: 4, minY: -1, maxY: 3 }); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 64 | expect(unionBounds([null], [])).toBeNull(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 65 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | it("picks round scale-bar lengths", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 68 | expect([2, 8, 16, 40, 100, 800].map(scaleStep)).toEqual([0.5, 1, 2, 5, 20, 100]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 69 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8a54b4ce0c8d6b"></a>

#### 10.715 Booster_T2/dashboard/frontend/src/utils/occupancyGrid.ts

- Package and format — · typescript · browser / Node.js build. 129 lines.
- Role occupancyGrid — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Occupancy grids (Navigation page): cells from the backend's grid routes, drawn as an image.
    3   * Cells are one byte each, row 0 at the grid origin (y up): 0 free, 100 occupied, 1-99 the
    4   * occupancy probability, 255 unknown.
    5   */
    6  import type { OccupancyGrid } from "@/types/mapping";
    7  
    8  export type Rgba = readonly [number, number, number, number];
    9  
   10  export interface MapPalette {
   11    free: Rgba;
   12    occupied: Rgba;
   13    unknown: Rgba;
   14  }
   15  
   16  export const UNKNOWN = 255;
   17  
   18  const mix = (a: Rgba, b: Rgba, t: number): Rgba => [0, 1, 2, 3].map((i) => Math.round(a[i]! + (b[i]! - a[i]!) * t)) as unknown as Rgba;
   19  
   20  /** RGBA pixels for an ImageData of the grid: image row 0 is the grid's last (top) row. */
   21  export function gridToRgba(grid: OccupancyGrid, palette: MapPalette): Uint8ClampedArray<ArrayBuffer> {
   22    const { width, height, cells } = grid;
   23    const lut = new Uint8ClampedArray(256 * 4);
   24    for (let v = 0; v < 256; v++) {
   25      const color = v > 100 ? palette.unknown : v === 0 ? palette.free : v === 100 ? palette.occupied : mix(palette.free, palette.occupied, v / 100);
   26      lut.set(color, v * 4);
   27    }
   28    const out = new Uint8ClampedArray(width * height * 4);
   29    for (let row = 0; row < height; row++) {
   30      const src = (height - 1 - row) * width;
   31      let dst = row * width * 4;
   32      for (let col = 0; col < width; col++, dst += 4) {
   33        const at = cells[src + col]! * 4;
   34        out[dst] = lut[at]!;
   35        out[dst + 1] = lut[at + 1]!;
   36        out[dst + 2] = lut[at + 2]!;
   37        out[dst + 3] = lut[at + 3]!;
   38      }
   39    }
   40    return out;
   41  }
   42  
   43  /** A CSS colour value (#rgb, #rrggbb, #rrggbbaa, rgb(), rgba(), transparent) as RGBA 0-255. */
   44  export function parseColor(text: string): Rgba | null {
   45    const value = text.trim().toLowerCase();
   46    if (value === "transparent") return [0, 0, 0, 0];
   47    const hex = /^#([0-9a-f]{3,8})$/.exec(value)?.[1];
   48    if (hex && [3, 6, 8].includes(hex.length)) {
   49      const full = hex.length === 3 ? [...hex].map((c) => c + c).join("") : hex;
   50      const n = (i: number) => parseInt(full.slice(i, i + 2), 16);
   51      return [n(0), n(2), n(4), full.length === 8 ? n(6) : 255];
   52    }
   53    const fn = /^rgba?\(([^)]+)\)$/.exec(value)?.[1];
   54    if (fn) {
   55      const parts = fn.split(/[\s,/]+/).filter(Boolean).map(Number);
   56      if (parts.length >= 3 && parts.every((p) => Number.isFinite(p))) {
   57        const alpha = parts.length > 3 ? Math.round(Math.min(1, Math.max(0, parts[3]!)) * 255) : 255;
   58        return [parts[0]!, parts[1]!, parts[2]!, alpha];
   59      }
   60    }
   61    return null;
   62  }
   63  
   64  /** The grid in a grid route's response (cells + X-Map-* headers), or null when they disagree. */
   65  export function gridFromResponse(headers: Headers, data: ArrayBuffer): OccupancyGrid | null {
   66    const num = (name: string) => Number(headers.get(name));
   67    const grid: OccupancyGrid = {
   68      width: num("X-Map-Width"),
   69      height: num("X-Map-Height"),
   70      resolution: num("X-Map-Resolution"),
   71      originX: num("X-Map-Origin-X"),
   72      originY: num("X-Map-Origin-Y"),
   73      cells: new Uint8Array(data),
   74    };
   75    const valid =
   76      Number.isInteger(grid.width) &&
   77      Number.isInteger(grid.height) &&
   78      grid.width > 0 &&
   79      grid.height > 0 &&
   80      grid.resolution > 0 &&
   81      Number.isFinite(grid.originX) &&
   82      Number.isFinite(grid.originY) &&
   83      grid.cells.length === grid.width * grid.height;
   84    return valid ? grid : null;
   85  }
   86  
   87  export interface Bounds {
   88    minX: number;
   89    minY: number;
   90    maxX: number;
   91    maxY: number;
   92  }
   93  
   94  /** World bounds (metres) of the cells that are known (free or occupied); null for an all-unknown grid. */
   95  export function knownBounds(grid: OccupancyGrid): Bounds | null {
   96    let [minCol, maxCol, minRow, maxRow] = [Infinity, -Infinity, Infinity, -Infinity];
   97    for (let row = 0; row < grid.height; row++) {
   98      const base = row * grid.width;
   99      for (let col = 0; col < grid.width; col++) {
  100        if (grid.cells[base + col] !== UNKNOWN) {
  101          if (col < minCol) minCol = col;
  102          if (col > maxCol) maxCol = col;
  103          if (row < minRow) minRow = row;
  104          if (row > maxRow) maxRow = row;
  105        }
  106      }
  107    }
  108    if (minCol === Infinity) return null;
  109    const r = grid.resolution;
  110    return { minX: grid.originX + minCol * r, maxX: grid.originX + (maxCol + 1) * r, minY: grid.originY + minRow * r, maxY: grid.originY + (maxRow + 1) * r };
  111  }
  112  
  113  /** The union of bounds and points (null entries ignored). */
  114  export function unionBounds(bounds: (Bounds | null)[], points: (readonly [number, number])[]): Bounds | null {
  115    let out: Bounds | null = null;
  116    const grow = (b: Bounds) => {
  117      out = out ? { minX: Math.min(out.minX, b.minX), minY: Math.min(out.minY, b.minY), maxX: Math.max(out.maxX, b.maxX), maxY: Math.max(out.maxY, b.maxY) } : { ...b };
  118    };
  119    for (const b of bounds) if (b) grow(b);
  120    for (const [x, y] of points) grow({ minX: x, minY: y, maxX: x, maxY: y });
  121    return out;
  122  }
  123  
  124  /** A round length (1, 2, 5 × 10ⁿ m) for a scale bar about an eighth of `span` metres wide. */
  125  export function scaleStep(span: number): number {
  126    const target = span / 8;
  127    const pow = 10 ** Math.floor(Math.log10(target));
  128    return [1, 2, 5, 10].map((m) => m * pow).find((s) => s >= target) ?? 10 * pow;
  129  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Occupancy grids (Navigation page): cells from the backend's grid routes, drawn as an image. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Cells are one byte each, row 0 at the grid origin (y up): 0 free, 100 occupied, 1-99 the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * occupancy probability, 255 unknown. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import type { OccupancyGrid } from "@/types/mapping"; | Statement / continuation | Contributes import type { OccupancyGrid } from "@/types/mapping"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export type Rgba = readonly [number, number, number, number]; | Assignment / declaration | Sets or initializes state with export type Rgba = readonly [number, number, number, number];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | export interface MapPalette { | Statement / continuation | Contributes export interface MapPalette { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | free: Rgba; | Statement / continuation | Contributes free: Rgba; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | occupied: Rgba; | Statement / continuation | Contributes occupied: Rgba; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | unknown: Rgba; | Statement / continuation | Contributes unknown: Rgba; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | export const UNKNOWN = 255; | Assignment / declaration | Sets or initializes state with export const UNKNOWN = 255;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | const mix = (a: Rgba, b: Rgba, t: number): Rgba =&gt; [0, 1, 2, 3].map((i) =&gt; Math.round(a[i]! + (b[i]! - a[i]!) * t)) as unknown as Rgba; | Assignment / declaration | Sets or initializes state with const mix = (a: Rgba, b: Rgba, t: number): Rgba =&gt; [0, 1, 2, 3].map((i) =&gt; Math.round(a[i]! + (b[i]! - a[i]!) * t)) as unknown as Rgba;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | /** RGBA pixels for an ImageData of the grid: image row 0 is the grid's last (top) row. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | export function gridToRgba(grid: OccupancyGrid, palette: MapPalette): Uint8ClampedArray&lt;ArrayBuffer&gt; { | Type, namespace or function declaration | Introduces export function gridToRgba(grid: OccupancyGrid, palette: MapPalette): Uint8ClampedArray&lt;ArrayBuffer&gt; {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | const { width, height, cells } = grid; | Assignment / declaration | Sets or initializes state with const { width, height, cells } = grid;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | const lut = new Uint8ClampedArray(256 * 4); | Assignment / declaration | Sets or initializes state with const lut = new Uint8ClampedArray(256 * 4);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | for (let v = 0; v &lt; 256; v++) { | Branch, loop or handler | Controls the following block with for (let v = 0; v &lt; 256; v++) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | const color = v &gt; 100 ? palette.unknown : v === 0 ? palette.free : v === 100 ? palette.occupied : mix(palette.free, palette.occupied, v / 100); | Assignment / declaration | Sets or initializes state with const color = v &gt; 100 ? palette.unknown : v === 0 ? palette.free : v === 100 ? palette.occupied : mix(palette.free, palette.occupied, v / 100);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | lut.set(color, v * 4); | Call, signature or argument list | Uses lut.set in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lut.set |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | const out = new Uint8ClampedArray(width * height * 4); | Assignment / declaration | Sets or initializes state with const out = new Uint8ClampedArray(width * height * 4);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | for (let row = 0; row &lt; height; row++) { | Branch, loop or handler | Controls the following block with for (let row = 0; row &lt; height; row++) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | const src = (height - 1 - row) * width; | Assignment / declaration | Sets or initializes state with const src = (height - 1 - row) * width;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | let dst = row * width * 4; | Assignment / declaration | Sets or initializes state with let dst = row * width * 4;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | for (let col = 0; col &lt; width; col++, dst += 4) { | Branch, loop or handler | Controls the following block with for (let col = 0; col &lt; width; col++, dst += 4) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | const at = cells[src + col]! * 4; | Assignment / declaration | Sets or initializes state with const at = cells[src + col]! * 4;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | out[dst] = lut[at]!; | Assignment / declaration | Sets or initializes state with out[dst] = lut[at]!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | out[dst + 1] = lut[at + 1]!; | Assignment / declaration | Sets or initializes state with out[dst + 1] = lut[at + 1]!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | out[dst + 2] = lut[at + 2]!; | Assignment / declaration | Sets or initializes state with out[dst + 2] = lut[at + 2]!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | out[dst + 3] = lut[at + 3]!; | Assignment / declaration | Sets or initializes state with out[dst + 3] = lut[at + 3]!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | return out; | Control transfer | Executes return out; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | /** A CSS colour value (#rgb, #rrggbb, #rrggbbaa, rgb(), rgba(), transparent) as RGBA 0-255. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | export function parseColor(text: string): Rgba \| null { | Type, namespace or function declaration | Introduces export function parseColor(text: string): Rgba \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 45 | const value = text.trim().toLowerCase(); | Assignment / declaration | Sets or initializes state with const value = text.trim().toLowerCase();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | if (value === "transparent") return [0, 0, 0, 0]; | Branch, loop or handler | Controls the following block with if (value === "transparent") return [0, 0, 0, 0];. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | const hex = /^#([0-9a-f]{3,8})$/.exec(value)?.[1]; | Assignment / declaration | Sets or initializes state with const hex = /^#([0-9a-f]{3,8})$/.exec(value)?.[1];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | if (hex && [3, 6, 8].includes(hex.length)) { | Branch, loop or handler | Controls the following block with if (hex && [3, 6, 8].includes(hex.length)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | const full = hex.length === 3 ? [...hex].map((c) =&gt; c + c).join("") : hex; | Assignment / declaration | Sets or initializes state with const full = hex.length === 3 ? [...hex].map((c) =&gt; c + c).join("") : hex;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | const n = (i: number) =&gt; parseInt(full.slice(i, i + 2), 16); | Assignment / declaration | Sets or initializes state with const n = (i: number) =&gt; parseInt(full.slice(i, i + 2), 16);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | return [n(0), n(2), n(4), full.length === 8 ? n(6) : 255]; | Control transfer | Executes return [n(0), n(2), n(4), full.length === 8 ? n(6) : 255]; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | const fn = /^rgba?\\(([^)]+)\\)$/.exec(value)?.[1]; | Assignment / declaration | Sets or initializes state with const fn = /^rgba?\\(([^)]+)\\)$/.exec(value)?.[1];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | if (fn) { | Branch, loop or handler | Controls the following block with if (fn) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | const parts = fn.split(/[\\s,/]+/).filter(Boolean).map(Number); | Assignment / declaration | Sets or initializes state with const parts = fn.split(/[\\s,/]+/).filter(Boolean).map(Number);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | if (parts.length &gt;= 3 && parts.every((p) =&gt; Number.isFinite(p))) { | Branch, loop or handler | Controls the following block with if (parts.length &gt;= 3 && parts.every((p) =&gt; Number.isFinite(p))) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | const alpha = parts.length &gt; 3 ? Math.round(Math.min(1, Math.max(0, parts[3]!)) * 255) : 255; | Assignment / declaration | Sets or initializes state with const alpha = parts.length &gt; 3 ? Math.round(Math.min(1, Math.max(0, parts[3]!)) * 255) : 255;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | return [parts[0]!, parts[1]!, parts[2]!, alpha]; | Control transfer | Executes return [parts[0]!, parts[1]!, parts[2]!, alpha]; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | return null; | Control transfer | Executes return null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | /** The grid in a grid route's response (cells + X-Map-* headers), or null when they disagree. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | export function gridFromResponse(headers: Headers, data: ArrayBuffer): OccupancyGrid \| null { | Type, namespace or function declaration | Introduces export function gridFromResponse(headers: Headers, data: ArrayBuffer): OccupancyGrid \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 66 | const num = (name: string) =&gt; Number(headers.get(name)); | Assignment / declaration | Sets or initializes state with const num = (name: string) =&gt; Number(headers.get(name));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | const grid: OccupancyGrid = { | Assignment / declaration | Sets or initializes state with const grid: OccupancyGrid = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | width: num("X-Map-Width"), | Call, signature or argument list | Uses num in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | num |
| 69 | height: num("X-Map-Height"), | Call, signature or argument list | Uses num in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | num |
| 70 | resolution: num("X-Map-Resolution"), | Call, signature or argument list | Uses num in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | num |
| 71 | originX: num("X-Map-Origin-X"), | Call, signature or argument list | Uses num in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | num |
| 72 | originY: num("X-Map-Origin-Y"), | Call, signature or argument list | Uses num in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | num |
| 73 | cells: new Uint8Array(data), | Call, signature or argument list | Uses Uint8Array in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Uint8Array |
| 74 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | const valid = | Statement / continuation | Contributes const valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | Number.isInteger(grid.width) && | Call, signature or argument list | Uses Number.isInteger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Number.isInteger |
| 77 | Number.isInteger(grid.height) && | Call, signature or argument list | Uses Number.isInteger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Number.isInteger |
| 78 | grid.width &gt; 0 && | Statement / continuation | Contributes grid.width &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | grid.height &gt; 0 && | Statement / continuation | Contributes grid.height &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | grid.resolution &gt; 0 && | Statement / continuation | Contributes grid.resolution &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | Number.isFinite(grid.originX) && | Call, signature or argument list | Uses Number.isFinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Number.isFinite |
| 82 | Number.isFinite(grid.originY) && | Call, signature or argument list | Uses Number.isFinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Number.isFinite |
| 83 | grid.cells.length === grid.width * grid.height; | Statement / continuation | Contributes grid.cells.length === grid.width * grid.height; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | return valid ? grid : null; | Control transfer | Executes return valid ? grid : null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | export interface Bounds { | Statement / continuation | Contributes export interface Bounds { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | minX: number; | Statement / continuation | Contributes minX: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | minY: number; | Statement / continuation | Contributes minY: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | maxX: number; | Statement / continuation | Contributes maxX: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | maxY: number; | Statement / continuation | Contributes maxY: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | /** World bounds (metres) of the cells that are known (free or occupied); null for an all-unknown grid. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | export function knownBounds(grid: OccupancyGrid): Bounds \| null { | Type, namespace or function declaration | Introduces export function knownBounds(grid: OccupancyGrid): Bounds \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 96 | let [minCol, maxCol, minRow, maxRow] = [Infinity, -Infinity, Infinity, -Infinity]; | Assignment / declaration | Sets or initializes state with let [minCol, maxCol, minRow, maxRow] = [Infinity, -Infinity, Infinity, -Infinity];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | for (let row = 0; row &lt; grid.height; row++) { | Branch, loop or handler | Controls the following block with for (let row = 0; row &lt; grid.height; row++) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 98 | const base = row * grid.width; | Assignment / declaration | Sets or initializes state with const base = row * grid.width;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | for (let col = 0; col &lt; grid.width; col++) { | Branch, loop or handler | Controls the following block with for (let col = 0; col &lt; grid.width; col++) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 100 | if (grid.cells[base + col] !== UNKNOWN) { | Branch, loop or handler | Controls the following block with if (grid.cells[base + col] !== UNKNOWN) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 101 | if (col &lt; minCol) minCol = col; | Branch, loop or handler | Controls the following block with if (col &lt; minCol) minCol = col;. | Can change which calls and state updates execute. | Enclosing implementation |
| 102 | if (col &gt; maxCol) maxCol = col; | Branch, loop or handler | Controls the following block with if (col &gt; maxCol) maxCol = col;. | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | if (row &lt; minRow) minRow = row; | Branch, loop or handler | Controls the following block with if (row &lt; minRow) minRow = row;. | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | if (row &gt; maxRow) maxRow = row; | Branch, loop or handler | Controls the following block with if (row &gt; maxRow) maxRow = row;. | Can change which calls and state updates execute. | Enclosing implementation |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | if (minCol === Infinity) return null; | Branch, loop or handler | Controls the following block with if (minCol === Infinity) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 109 | const r = grid.resolution; | Assignment / declaration | Sets or initializes state with const r = grid.resolution;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 | return { minX: grid.originX + minCol * r, maxX: grid.originX + (maxCol + 1) * r, minY: grid.originY + minRow * r, maxY: grid.originY + (maxRow + 1) * r }; | Control transfer | Executes return { minX: grid.originX + minCol * r, maxX: grid.originX + (maxCol + 1) * r, minY: grid.originY + minRow * r, maxY: grid.originY + (maxRow +… to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | /** The union of bounds and points (null entries ignored). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | export function unionBounds(bounds: (Bounds \| null)[], points: (readonly [number, number])[]): Bounds \| null { | Type, namespace or function declaration | Introduces export function unionBounds(bounds: (Bounds \| null)[], points: (readonly [number, number])[]): Bounds \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 115 | let out: Bounds \| null = null; | Assignment / declaration | Sets or initializes state with let out: Bounds \| null = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 | const grow = (b: Bounds) =&gt; { | Assignment / declaration | Sets or initializes state with const grow = (b: Bounds) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 117 | out = out ? { minX: Math.min(out.minX, b.minX), minY: Math.min(out.minY, b.minY), maxX: Math.max(out.maxX, b.maxX), maxY: Math.max(out.maxY, b.maxY) } : { ...b }; | Assignment / declaration | Sets or initializes state with out = out ? { minX: Math.min(out.minX, b.minX), minY: Math.min(out.minY, b.minY), maxX: Math.max(out.maxX, b.maxX), maxY: Math.max(out.maxY, b.m…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 118 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | for (const b of bounds) if (b) grow(b); | Branch, loop or handler | Controls the following block with for (const b of bounds) if (b) grow(b);. | Can change which calls and state updates execute. | Enclosing implementation |
| 120 | for (const [x, y] of points) grow({ minX: x, minY: y, maxX: x, maxY: y }); | Branch, loop or handler | Controls the following block with for (const [x, y] of points) grow({ minX: x, minY: y, maxX: x, maxY: y });. | Can change which calls and state updates execute. | Enclosing implementation |
| 121 | return out; | Control transfer | Executes return out; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | /** A round length (1, 2, 5 × 10ⁿ m) for a scale bar about an eighth of `span` metres wide. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | export function scaleStep(span: number): number { | Type, namespace or function declaration | Introduces export function scaleStep(span: number): number {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 126 | const target = span / 8; | Assignment / declaration | Sets or initializes state with const target = span / 8;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 127 | const pow = 10 ** Math.floor(Math.log10(target)); | Assignment / declaration | Sets or initializes state with const pow = 10 ** Math.floor(Math.log10(target));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 | return [1, 2, 5, 10].map((m) =&gt; m * pow).find((s) =&gt; s &gt;= target) ?? 10 * pow; | Control transfer | Executes return [1, 2, 5, 10].map((m) =&gt; m * pow).find((s) =&gt; s &gt;= target) ?? 10 * pow; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

