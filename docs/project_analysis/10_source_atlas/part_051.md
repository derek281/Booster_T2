# Source atlas · Part 51

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_050.md) · [Next part](part_052.md)

<a id="f-b78964d70e915b"></a>

#### 10.465 Booster_T2/dashboard/frontend/src/components/SimulationDrive.tsx

- Package and format — · tsx · browser / Node.js build. 88 lines.
- Role SimulationDrive — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { useEffect, useState } from "react";
    2  import { api, type SimulationMotion } from "@/services/apiClient";
    3  
    4  const directions = ["forward", "backward", "left", "right"] as const;
    5  
    6  export function SimulationDrive({ automatic }: { automatic: boolean | null }) {
    7    const [direction, setDirection] = useState<SimulationMotion>("stop");
    8    const [error, setError] = useState("");
    9    const [switching, setSwitching] = useState(false);
   10  
   11    useEffect(() => {
   12      if (direction === "stop" || automatic !== false) return;
   13      let active = true;
   14      let timer: ReturnType<typeof setTimeout>;
   15      const release = () => setDirection("stop");
   16      async function drive() {
   17        try {
   18          await api.simulationMotion(direction);
   19        } catch {
   20          if (active) {
   21            setError("Virtual drive command failed.");
   22            release();
   23          }
   24        } finally {
   25          if (active) timer = setTimeout(drive, 120);
   26          else void api.simulationMotion("stop").catch(() => {});
   27        }
   28      }
   29      void drive();
   30      window.addEventListener("blur", release);
   31      document.addEventListener("visibilitychange", release);
   32      return () => {
   33        active = false;
   34        clearTimeout(timer);
   35        window.removeEventListener("blur", release);
   36        document.removeEventListener("visibilitychange", release);
   37        void api.simulationMotion("stop").catch(() => {});
   38      };
   39    }, [automatic, direction]);
   40  
   41    async function switchMode(enabled: boolean) {
   42      setDirection("stop");
   43      setError("");
   44      setSwitching(true);
   45      try {
   46        await api.simulationMotion(enabled ? "automatic" : "manual");
   47      } catch {
   48        setError("Could not change the virtual drive mode.");
   49      } finally {
   50        setSwitching(false);
   51      }
   52    }
   53  
   54    return (
   55      <section className="simulation__task" aria-label="Virtual robot movement">
   56        <label>
   57          <input type="checkbox" checked={automatic === true} disabled={automatic === null || switching}
   58            onChange={(event) => void switchMode(event.target.checked)} /> Automation
   59        </label>
   60        <div>
   61          {directions.map((value) => (
   62            <button key={value} type="button" disabled={automatic !== false || switching}
   63              aria-pressed={direction === value}
   64              onPointerDown={(event) => {
   65                if (event.button !== 0) return;
   66                event.currentTarget.setPointerCapture(event.pointerId);
   67                setDirection(value);
   68              }}
   69              onPointerUp={() => setDirection("stop")}
   70              onPointerCancel={() => setDirection("stop")}
   71              onLostPointerCapture={() => setDirection("stop")}
   72              onKeyDown={(event) => {
   73                if (event.key === " " || event.key === "Enter") {
   74                  event.preventDefault();
   75                  setDirection(value);
   76                }
   77              }}
   78              onKeyUp={() => setDirection("stop")}
   79              onBlur={() => setDirection("stop")}>
   80              {value[0]!.toUpperCase() + value.slice(1)}
   81            </button>
   82          ))}
   83        </div>
   84        <p role="status">{error || (automatic === null ? "Waiting for virtual drive" :
   85          automatic ? "Automatic movement enabled" : "Hold a direction to move. Release to stop.")}</p>
   86      </section>
   87    );
   88  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { useEffect, useState } from "react"; | Statement / continuation | Contributes import { useEffect, useState } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { api, type SimulationMotion } from "@/services/apiClient"; | Statement / continuation | Contributes import { api, type SimulationMotion } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | const directions = ["forward", "backward", "left", "right"] as const; | Assignment / declaration | Sets or initializes state with const directions = ["forward", "backward", "left", "right"] as const;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | export function SimulationDrive({ automatic }: { automatic: boolean \| null }) { | Type, namespace or function declaration | Introduces export function SimulationDrive({ automatic }: { automatic: boolean \| null }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | const [direction, setDirection] = useState&lt;SimulationMotion&gt;("stop"); | Assignment / declaration | Sets or initializes state with const [direction, setDirection] = useState&lt;SimulationMotion&gt;("stop");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 8 | const [error, setError] = useState(""); | Assignment / declaration | Sets or initializes state with const [error, setError] = useState("");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 | const [switching, setSwitching] = useState(false); | Assignment / declaration | Sets or initializes state with const [switching, setSwitching] = useState(false);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | useEffect(() =&gt; { | Call, signature or argument list | Uses useEffect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useEffect |
| 12 | if (direction === "stop" \|\| automatic !== false) return; | Branch, loop or handler | Controls the following block with if (direction === "stop" \|\| automatic !== false) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | let active = true; | Assignment / declaration | Sets or initializes state with let active = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | let timer: ReturnType&lt;typeof setTimeout&gt;; | Statement / continuation | Contributes let timer: ReturnType&lt;typeof setTimeout&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | const release = () =&gt; setDirection("stop"); | Assignment / declaration | Sets or initializes state with const release = () =&gt; setDirection("stop");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | async function drive() { | Call, signature or argument list | Uses drive in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | drive |
| 17 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | await api.simulationMotion(direction); | Call, signature or argument list | Uses api.simulationMotion in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.simulationMotion |
| 19 | } catch { | Statement / continuation | Contributes } catch { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | if (active) { | Branch, loop or handler | Controls the following block with if (active) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | setError("Virtual drive command failed."); | Call, signature or argument list | Uses setError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setError |
| 22 | release(); | Call, signature or argument list | Uses release in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | release |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | if (active) timer = setTimeout(drive, 120); | Branch, loop or handler | Controls the following block with if (active) timer = setTimeout(drive, 120);. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | else void api.simulationMotion("stop").catch(() =&gt; {}); | Branch, loop or handler | Controls the following block with else void api.simulationMotion("stop").catch(() =&gt; {});. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | void drive(); | Call, signature or argument list | Uses drive in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | drive |
| 30 | window.addEventListener("blur", release); | Call, signature or argument list | Uses window.addEventListener in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | window.addEventListener |
| 31 | document.addEventListener("visibilitychange", release); | Call, signature or argument list | Uses document.addEventListener in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | document.addEventListener |
| 32 | return () =&gt; { | Control transfer | Executes return () =&gt; { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | active = false; | Assignment / declaration | Sets or initializes state with active = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | clearTimeout(timer); | Call, signature or argument list | Uses clearTimeout in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clearTimeout |
| 35 | window.removeEventListener("blur", release); | Call, signature or argument list | Uses window.removeEventListener in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | window.removeEventListener |
| 36 | document.removeEventListener("visibilitychange", release); | Call, signature or argument list | Uses document.removeEventListener in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | document.removeEventListener |
| 37 | void api.simulationMotion("stop").catch(() =&gt; {}); | Call, signature or argument list | Uses api.simulationMotion in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.simulationMotion |
| 38 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | }, [automatic, direction]); | Statement / continuation | Contributes }, [automatic, direction]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | async function switchMode(enabled: boolean) { | Call, signature or argument list | Uses switchMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | switchMode |
| 42 | setDirection("stop"); | Call, signature or argument list | Uses setDirection in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setDirection |
| 43 | setError(""); | Call, signature or argument list | Uses setError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setError |
| 44 | setSwitching(true); | Call, signature or argument list | Uses setSwitching in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setSwitching |
| 45 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | await api.simulationMotion(enabled ? "automatic" : "manual"); | Call, signature or argument list | Uses api.simulationMotion in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.simulationMotion |
| 47 | } catch { | Statement / continuation | Contributes } catch { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | setError("Could not change the virtual drive mode."); | Call, signature or argument list | Uses setError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setError |
| 49 | } finally { | Statement / continuation | Contributes } finally { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | setSwitching(false); | Call, signature or argument list | Uses setSwitching in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setSwitching |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | &lt;section className="simulation__task" aria-label="Virtual robot movement"&gt; | Assignment / declaration | Sets or initializes state with &lt;section className="simulation__task" aria-label="Virtual robot movement"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | &lt;label&gt; | JSX or markup | Contributes &lt;label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;input type="checkbox" checked={automatic === true} disabled={automatic === null \|\| switching} | Assignment / declaration | Sets or initializes state with &lt;input type="checkbox" checked={automatic === true} disabled={automatic === null \|\| switching}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | onChange={(event) =&gt; void switchMode(event.target.checked)} /&gt; Automation | Assignment / declaration | Sets or initializes state with onChange={(event) =&gt; void switchMode(event.target.checked)} /&gt; Automation. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;div&gt; | JSX or markup | Contributes &lt;div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | {directions.map((value) =&gt; ( | Call, signature or argument list | Uses directions.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | directions.map |
| 62 | &lt;button key={value} type="button" disabled={automatic !== false \|\| switching} | Assignment / declaration | Sets or initializes state with &lt;button key={value} type="button" disabled={automatic !== false \|\| switching}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | aria-pressed={direction === value} | Assignment / declaration | Sets or initializes state with aria-pressed={direction === value}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | onPointerDown={(event) =&gt; { | Assignment / declaration | Sets or initializes state with onPointerDown={(event) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | if (event.button !== 0) return; | Branch, loop or handler | Controls the following block with if (event.button !== 0) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 66 | event.currentTarget.setPointerCapture(event.pointerId); | Call, signature or argument list | Uses event.currentTarget.setPointerCapture in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | event.currentTarget.setPointerCapture |
| 67 | setDirection(value); | Call, signature or argument list | Uses setDirection in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setDirection |
| 68 | }} | Statement / continuation | Contributes }} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | onPointerUp={() =&gt; setDirection("stop")} | Assignment / declaration | Sets or initializes state with onPointerUp={() =&gt; setDirection("stop")}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | onPointerCancel={() =&gt; setDirection("stop")} | Assignment / declaration | Sets or initializes state with onPointerCancel={() =&gt; setDirection("stop")}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | onLostPointerCapture={() =&gt; setDirection("stop")} | Assignment / declaration | Sets or initializes state with onLostPointerCapture={() =&gt; setDirection("stop")}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | onKeyDown={(event) =&gt; { | Assignment / declaration | Sets or initializes state with onKeyDown={(event) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | if (event.key === " " \|\| event.key === "Enter") { | Branch, loop or handler | Controls the following block with if (event.key === " " \|\| event.key === "Enter") {. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | event.preventDefault(); | Call, signature or argument list | Uses event.preventDefault in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | event.preventDefault |
| 75 | setDirection(value); | Call, signature or argument list | Uses setDirection in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setDirection |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | }} | Statement / continuation | Contributes }} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | onKeyUp={() =&gt; setDirection("stop")} | Assignment / declaration | Sets or initializes state with onKeyUp={() =&gt; setDirection("stop")}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | onBlur={() =&gt; setDirection("stop")}&gt; | Assignment / declaration | Sets or initializes state with onBlur={() =&gt; setDirection("stop")}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | {value[0]!.toUpperCase() + value.slice(1)} | Call, signature or argument list | Uses .toUpperCase in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .toUpperCase |
| 81 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;p role="status"&gt;{error \|\| (automatic === null ? "Waiting for virtual drive" : | Assignment / declaration | Sets or initializes state with &lt;p role="status"&gt;{error \|\| (automatic === null ? "Waiting for virtual drive" :. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | automatic ? "Automatic movement enabled" : "Hold a direction to move. Release to stop.")}&lt;/p&gt; | Statement / continuation | Contributes automatic ? "Automatic movement enabled" : "Hold a direction to move. Release to stop.")}&lt;/p&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | &lt;/section&gt; | JSX or markup | Contributes &lt;/section&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2ff6d5f393df87"></a>

#### 10.466 Booster_T2/dashboard/frontend/src/components/StatePill.tsx

- Package and format — · tsx · browser / Node.js build. 19 lines.
- Role StatePill — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { stateLabel, toneFor, type Tone } from "@/utils/status";
    2  
    3  interface StatePillProps {
    4    label: string;
    5    state: string;
    6    tone?: Tone;
    7    detail?: string;
    8  }
    9  
   10  /** Top bar "label over solid pill" item (App State / Execution / ...). */
   11  export function StatePill({ label, state, tone, detail }: StatePillProps) {
   12    const t = tone ?? toneFor(state);
   13    return (
   14      <div className="state-pill" title={detail ? `${label}: ${detail}` : label}>
   15        <span className="state-pill__label">{label}</span>
   16        <span className={`badge badge--solid badge--md tone-${t}`}>{stateLabel(state)}</span>
   17      </div>
   18    );
   19  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { stateLabel, toneFor, type Tone } from "@/utils/status"; | Statement / continuation | Contributes import { stateLabel, toneFor, type Tone } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | interface StatePillProps { | Type, namespace or function declaration | Introduces interface StatePillProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | state: string; | Statement / continuation | Contributes state: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | tone?: Tone; | Statement / continuation | Contributes tone?: Tone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | detail?: string; | Statement / continuation | Contributes detail?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | /** Top bar "label over solid pill" item (App State / Execution / ...). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | export function StatePill({ label, state, tone, detail }: StatePillProps) { | Type, namespace or function declaration | Introduces export function StatePill({ label, state, tone, detail }: StatePillProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | const t = tone ?? toneFor(state); | Assignment / declaration | Sets or initializes state with const t = tone ?? toneFor(state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | &lt;div className="state-pill" title={detail ? `${label}: ${detail}` : label}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="state-pill" title={detail ? `${label}: ${detail}` : label}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | &lt;span className="state-pill__label"&gt;{label}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="state-pill__label"&gt;{label}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | &lt;span className={`badge badge--solid badge--md tone-${t}`}&gt;{stateLabel(state)}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={`badge badge--solid badge--md tone-${t}`}&gt;{stateLabel(state)}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b0f80a0a54b705"></a>

#### 10.467 Booster_T2/dashboard/frontend/src/components/StatusBadge.tsx

- Package and format — · tsx · browser / Node.js build. 22 lines.
- Role StatusBadge — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { stateLabel, toneFor, type Tone } from "@/utils/status";
    2  
    3  interface StatusBadgeProps {
    4    state: string | null | undefined;
    5    /** Override the tone derived from `state`. */
    6    tone?: Tone;
    7    /** Override the displayed text (defaults to the humanized state). */
    8    label?: string;
    9    /** solid = filled pill (state pills), soft = tinted outline (tags). */
   10    variant?: "solid" | "soft";
   11    size?: "sm" | "md";
   12    title?: string;
   13  }
   14  
   15  export function StatusBadge({ state, tone, label, variant = "soft", size = "md", title }: StatusBadgeProps) {
   16    const t = tone ?? toneFor(state);
   17    return (
   18      <span className={`badge badge--${variant} badge--${size} tone-${t}`} title={title}>
   19        {label ?? stateLabel(state)}
   20      </span>
   21    );
   22  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { stateLabel, toneFor, type Tone } from "@/utils/status"; | Statement / continuation | Contributes import { stateLabel, toneFor, type Tone } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | interface StatusBadgeProps { | Type, namespace or function declaration | Introduces interface StatusBadgeProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | state: string \| null \| undefined; | Statement / continuation | Contributes state: string \| null \| undefined; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | /** Override the tone derived from `state`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | tone?: Tone; | Statement / continuation | Contributes tone?: Tone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | /** Override the displayed text (defaults to the humanized state). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | label?: string; | Statement / continuation | Contributes label?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | /** solid = filled pill (state pills), soft = tinted outline (tags). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | variant?: "solid" \| "soft"; | Statement / continuation | Contributes variant?: "solid" \| "soft"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | size?: "sm" \| "md"; | Statement / continuation | Contributes size?: "sm" \| "md"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | title?: string; | Statement / continuation | Contributes title?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | export function StatusBadge({ state, tone, label, variant = "soft", size = "md", title }: StatusBadgeProps) { | Type, namespace or function declaration | Introduces export function StatusBadge({ state, tone, label, variant = "soft", size = "md", title }: StatusBadgeProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 | const t = tone ?? toneFor(state); | Assignment / declaration | Sets or initializes state with const t = tone ?? toneFor(state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | &lt;span className={`badge badge--${variant} badge--${size} tone-${t}`} title={title}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={`badge badge--${variant} badge--${size} tone-${t}`} title={title}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | {label ?? stateLabel(state)} | Call, signature or argument list | Uses stateLabel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stateLabel |
| 20 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-70d66a1ff7aa85"></a>

#### 10.468 Booster_T2/dashboard/frontend/src/components/StatusDot.tsx

- Package and format — · tsx · browser / Node.js build. 21 lines.
- Role StatusDot — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { titleLabel, toneFor, type Tone } from "@/utils/status";
    2  
    3  interface StatusDotProps {
    4    state: string | null | undefined;
    5    tone?: Tone;
    6    /** Override the displayed text (defaults to a title-cased state). */
    7    label?: string;
    8    title?: string;
    9    strong?: boolean;
   10  }
   11  
   12  /** Coloured dot + status text ("● Connected"). */
   13  export function StatusDot({ state, tone, label, title, strong }: StatusDotProps) {
   14    const t = tone ?? toneFor(state);
   15    return (
   16      <span className={`sdot tone-${t} ${strong ? "sdot--strong" : ""}`} title={title}>
   17        <span className="sdot__dot" aria-hidden />
   18        <span className="sdot__text">{label ?? titleLabel(state)}</span>
   19      </span>
   20    );
   21  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { titleLabel, toneFor, type Tone } from "@/utils/status"; | Statement / continuation | Contributes import { titleLabel, toneFor, type Tone } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | interface StatusDotProps { | Type, namespace or function declaration | Introduces interface StatusDotProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | state: string \| null \| undefined; | Statement / continuation | Contributes state: string \| null \| undefined; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | tone?: Tone; | Statement / continuation | Contributes tone?: Tone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | /** Override the displayed text (defaults to a title-cased state). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | label?: string; | Statement / continuation | Contributes label?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | title?: string; | Statement / continuation | Contributes title?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | strong?: boolean; | Statement / continuation | Contributes strong?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** Coloured dot + status text ("● Connected"). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | export function StatusDot({ state, tone, label, title, strong }: StatusDotProps) { | Type, namespace or function declaration | Introduces export function StatusDot({ state, tone, label, title, strong }: StatusDotProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | const t = tone ?? toneFor(state); | Assignment / declaration | Sets or initializes state with const t = tone ?? toneFor(state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | &lt;span className={`sdot tone-${t} ${strong ? "sdot--strong" : ""}`} title={title}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={`sdot tone-${t} ${strong ? "sdot--strong" : ""}`} title={title}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | &lt;span className="sdot__dot" aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="sdot__dot" aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | &lt;span className="sdot__text"&gt;{label ?? titleLabel(state)}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="sdot__text"&gt;{label ?? titleLabel(state)}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-7aaa13c64bcad4"></a>

#### 10.469 Booster_T2/dashboard/frontend/src/components/SubsystemCard.tsx

- Package and format — · tsx · browser / Node.js build. 29 lines.
- Role SubsystemCard — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { SystemHealth } from "@/types/api";
    2  import { Icon, type IconName } from "./Icon";
    3  import { StatusDot } from "./StatusDot";
    4  
    5  const ICON: Record<string, IconName> = {
    6    robot: "robot",
    7    ros: "ros",
    8    backend: "backend",
    9    network: "network",
   10    sensors: "camera",
   11    perception: "perception",
   12    navigation: "navigation",
   13    ai: "ai",
   14  };
   15  
   16  export function SubsystemCard({ health, frozen }: { health: SystemHealth; frozen?: boolean }) {
   17    const state = frozen && health.key !== "backend" ? "STALE" : health.state;
   18    return (
   19      <div className="tile" title={health.detail}>
   20        <span className="tile__icon">
   21          <Icon name={ICON[health.key] ?? "telemetry"} size={26} strokeWidth={1.6} />
   22        </span>
   23        <span className="tile__body">
   24          <span className="tile__label">{health.label}</span>
   25          <StatusDot state={state} strong />
   26        </span>
   27      </div>
   28    );
   29  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { SystemHealth } from "@/types/api"; | Statement / continuation | Contributes import type { SystemHealth } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Icon, type IconName } from "./Icon"; | Statement / continuation | Contributes import { Icon, type IconName } from "./Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { StatusDot } from "./StatusDot"; | Statement / continuation | Contributes import { StatusDot } from "./StatusDot"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const ICON: Record&lt;string, IconName&gt; = { | Assignment / declaration | Sets or initializes state with const ICON: Record&lt;string, IconName&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 6 | robot: "robot", | Statement / continuation | Contributes robot: "robot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ros: "ros", | Statement / continuation | Contributes ros: "ros", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | backend: "backend", | Statement / continuation | Contributes backend: "backend", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | network: "network", | Statement / continuation | Contributes network: "network", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | sensors: "camera", | Statement / continuation | Contributes sensors: "camera", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | perception: "perception", | Statement / continuation | Contributes perception: "perception", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | navigation: "navigation", | Statement / continuation | Contributes navigation: "navigation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ai: "ai", | Statement / continuation | Contributes ai: "ai", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | export function SubsystemCard({ health, frozen }: { health: SystemHealth; frozen?: boolean }) { | Type, namespace or function declaration | Introduces export function SubsystemCard({ health, frozen }: { health: SystemHealth; frozen?: boolean }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 | const state = frozen && health.key !== "backend" ? "STALE" : health.state; | Assignment / declaration | Sets or initializes state with const state = frozen && health.key !== "backend" ? "STALE" : health.state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | &lt;div className="tile" title={health.detail}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tile" title={health.detail}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | &lt;span className="tile__icon"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tile__icon"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | &lt;Icon name={ICON[health.key] ?? "telemetry"} size={26} strokeWidth={1.6} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name={ICON[health.key] ?? "telemetry"} size={26} strokeWidth={1.6} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;span className="tile__body"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tile__body"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;span className="tile__label"&gt;{health.label}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tile__label"&gt;{health.label}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | &lt;StatusDot state={state} strong /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={state} strong /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1f187f9eb04529"></a>

#### 10.470 Booster_T2/dashboard/frontend/src/components/TelemetryChart.test.tsx

- Package and format — · tsx · browser / Node.js build. 39 lines.
- Role TelemetryChart.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { renderToString } from "react-dom/server";
    2  import { describe, expect, it } from "vitest";
    3  import type { TelemetrySample } from "@/stores/telemetryHistory";
    4  import { TelemetryChart, type SeriesDef } from "./TelemetryChart";
    5  
    6  const vx: SeriesDef = { key: "vx", title: "Linear X", unit: "m/s", color: "red", limit: 0.25 };
    7  
    8  function render(samples: TelemetrySample[]) {
    9    return renderToString(
   10      <TelemetryChart
   11        series={vx}
   12        allSeries={[vx]}
   13        samples={samples}
   14        now={10_000}
   15        windowMs={10_000}
   16        hoverAgoMs={null}
   17        hovered={false}
   18        onHover={() => undefined}
   19      />,
   20    );
   21  }
   22  
   23  const s = (t: number, v: number | null): TelemetrySample => ({ t, vx: v, vy: null, vyaw: null });
   24  
   25  describe("TelemetryChart", () => {
   26    it("breaks the line where data is missing", () => {
   27      const html = render([s(1000, 0.1), s(2000, 0.1), s(3000, null), s(4000, 0.2), s(5000, 0.2)]);
   28      expect(html.match(/<polyline/g)).toHaveLength(2);
   29    });
   30  
   31    it("maps values onto a fixed ±limit scale", () => {
   32      const html = render([s(9000, 0.25), s(10_000, -0.25)]);
   33      expect(html).toContain('points="90.00,0.00 100.00,100.00"');
   34    });
   35  
   36    it("shows no value when the latest sample is a gap", () => {
   37      expect(render([s(9000, 0.1), s(10_000, null)])).toContain("—");
   38    });
   39  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { renderToString } from "react-dom/server"; | Statement / continuation | Contributes import { renderToString } from "react-dom/server"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import type { TelemetrySample } from "@/stores/telemetryHistory"; | Statement / continuation | Contributes import type { TelemetrySample } from "@/stores/telemetryHistory"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { TelemetryChart, type SeriesDef } from "./TelemetryChart"; | Statement / continuation | Contributes import { TelemetryChart, type SeriesDef } from "./TelemetryChart"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | const vx: SeriesDef = { key: "vx", title: "Linear X", unit: "m/s", color: "red", limit: 0.25 }; | Assignment / declaration | Sets or initializes state with const vx: SeriesDef = { key: "vx", title: "Linear X", unit: "m/s", color: "red", limit: 0.25 };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | function render(samples: TelemetrySample[]) { | Call, signature or argument list | Uses render in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | render |
| 9 | return renderToString( | Control transfer | Executes return renderToString( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 10 | &lt;TelemetryChart | JSX or markup | Contributes &lt;TelemetryChart to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 11 | series={vx} | Assignment / declaration | Sets or initializes state with series={vx}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | allSeries={[vx]} | Assignment / declaration | Sets or initializes state with allSeries={[vx]}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | samples={samples} | Assignment / declaration | Sets or initializes state with samples={samples}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | now={10_000} | Assignment / declaration | Sets or initializes state with now={10_000}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | windowMs={10_000} | Assignment / declaration | Sets or initializes state with windowMs={10_000}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | hoverAgoMs={null} | Assignment / declaration | Sets or initializes state with hoverAgoMs={null}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | hovered={false} | Assignment / declaration | Sets or initializes state with hovered={false}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | onHover={() =&gt; undefined} | Assignment / declaration | Sets or initializes state with onHover={() =&gt; undefined}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | /&gt;, | Statement / continuation | Contributes /&gt;, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const s = (t: number, v: number \| null): TelemetrySample =&gt; ({ t, vx: v, vy: null, vyaw: null }); | Assignment / declaration | Sets or initializes state with const s = (t: number, v: number \| null): TelemetrySample =&gt; ({ t, vx: v, vy: null, vyaw: null });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | describe("TelemetryChart", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 26 | it("breaks the line where data is missing", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 27 | const html = render([s(1000, 0.1), s(2000, 0.1), s(3000, null), s(4000, 0.2), s(5000, 0.2)]); | Assignment / declaration | Sets or initializes state with const html = render([s(1000, 0.1), s(2000, 0.1), s(3000, null), s(4000, 0.2), s(5000, 0.2)]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | expect(html.match(/&lt;polyline/g)).toHaveLength(2); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 29 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | it("maps values onto a fixed ±limit scale", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 32 | const html = render([s(9000, 0.25), s(10_000, -0.25)]); | Assignment / declaration | Sets or initializes state with const html = render([s(9000, 0.25), s(10_000, -0.25)]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | expect(html).toContain('points="90.00,0.00 100.00,100.00"'); | Assignment / declaration | Sets or initializes state with expect(html).toContain('points="90.00,0.00 100.00,100.00"');. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | it("shows no value when the latest sample is a gap", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 37 | expect(render([s(9000, 0.1), s(10_000, null)])).toContain("—"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 38 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-de87c1d3de1e0d"></a>

#### 10.471 Booster_T2/dashboard/frontend/src/components/TelemetryChart.tsx

- Package and format — · tsx · browser / Node.js build. 173 lines.
- Role TelemetryChart — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  /**
    2   * Single-series rolling line chart (one small multiple).
    3   *
    4   * - fixed y-scale at ±limit so the three charts compare honestly
    5   * - null samples break the line: missing/stale data is a gap, never a line
    6   * - crosshair is shared across small multiples via `hoverAgoMs`; the hovered
    7   *   chart shows one tooltip listing every series at that instant
    8   * - keyboard: focus the chart, ←/→ move the crosshair, Esc clears it
    9   */
   10  import { useMemo, type KeyboardEvent, type PointerEvent } from "react";
   11  import type { TelemetrySample } from "@/stores/telemetryHistory";
   12  import { formatNumber } from "@/utils/format";
   13  
   14  export type SeriesKey = "vx" | "vy" | "vyaw";
   15  
   16  export interface SeriesDef {
   17    key: SeriesKey;
   18    title: string;
   19    unit: string;
   20    color: string;
   21    limit: number;
   22  }
   23  
   24  interface TelemetryChartProps {
   25    series: SeriesDef;
   26    /** All series, for the tooltip readout. */
   27    allSeries: SeriesDef[];
   28    samples: TelemetrySample[];
   29    now: number;
   30    windowMs: number;
   31    hoverAgoMs: number | null;
   32    hovered: boolean;
   33    onHover: (agoMs: number | null, owner: SeriesKey | null) => void;
   34  }
   35  
   36  const X_TICKS_S = [10, 8, 6, 4, 2, 0];
   37  const NEAREST_TOLERANCE_MS = 450;
   38  
   39  function nearestSample(samples: TelemetrySample[], t: number): TelemetrySample | null {
   40    let best: TelemetrySample | null = null;
   41    let bestDt = Infinity;
   42    for (const s of samples) {
   43      const dt = Math.abs(s.t - t);
   44      if (dt < bestDt) {
   45        best = s;
   46        bestDt = dt;
   47      }
   48    }
   49    return best && bestDt <= NEAREST_TOLERANCE_MS ? best : null;
   50  }
   51  
   52  export function TelemetryChart({
   53    series,
   54    allSeries,
   55    samples,
   56    now,
   57    windowMs,
   58    hoverAgoMs,
   59    hovered,
   60    onHover,
   61  }: TelemetryChartProps) {
   62    const { key, limit } = series;
   63  
   64    const segments = useMemo(() => {
   65      const out: string[] = [];
   66      let current: string[] = [];
   67      for (const s of samples) {
   68        const age = now - s.t;
   69        const v = s[key];
   70        if (age > windowMs || v === null) {
   71          if (current.length > 1) out.push(current.join(" "));
   72          current = [];
   73          continue;
   74        }
   75        const x = 100 * (1 - age / windowMs);
   76        const y = 50 - 50 * Math.max(-1, Math.min(1, v / limit));
   77        current.push(`${x.toFixed(2)},${y.toFixed(2)}`);
   78      }
   79      if (current.length > 1) out.push(current.join(" "));
   80      else if (current.length === 1) out.push(`${current[0]} ${current[0]}`);
   81      return out;
   82    }, [samples, now, windowMs, key, limit]);
   83  
   84    const latest = samples.length ? samples[samples.length - 1]![key] : null;
   85    const hoverSample = hoverAgoMs === null ? null : nearestSample(samples, now - hoverAgoMs);
   86    const crossX = hoverAgoMs === null ? null : 100 * (1 - hoverAgoMs / windowMs);
   87  
   88    const handleMove = (e: PointerEvent<HTMLDivElement>) => {
   89      const rect = e.currentTarget.getBoundingClientRect();
   90      const frac = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
   91      onHover((1 - frac) * windowMs, key);
   92    };
   93    const handleKey = (e: KeyboardEvent<HTMLDivElement>) => {
   94      const ago = hoverAgoMs ?? 0;
   95      if (e.key === "ArrowLeft") onHover(Math.min(windowMs, ago + 500), key);
   96      else if (e.key === "ArrowRight") onHover(Math.max(0, ago - 500), key);
   97      else if (e.key === "Escape") onHover(null, null);
   98      else return;
   99      e.preventDefault();
  100    };
  101  
  102    return (
  103      <figure className="tchart" style={{ ["--series" as string]: series.color }}>
  104        <figcaption className="tchart__head">
  105          <span className="tchart__title">
  106            {series.title} <span className="muted">({series.unit})</span>
  107          </span>
  108          <span className="tchart__value mono">{latest === null ? "—" : formatNumber(latest, 2).replace(/^\+/, "")}</span>
  109        </figcaption>
  110  
  111        <div className="tchart__grid">
  112          <div className="tchart__yaxis mono" aria-hidden>
  113            <span>{limit.toFixed(2)}</span>
  114            <span>0.00</span>
  115            <span>-{limit.toFixed(2)}</span>
  116          </div>
  117  
  118          <div
  119            className="tchart__plot"
  120            role="img"
  121            tabIndex={0}
  122            aria-label={`${series.title}, last ${windowMs / 1000} seconds. Current ${latest === null ? "no data" : latest.toFixed(3)} ${series.unit}. Use arrow keys to inspect.`}
  123            onPointerMove={handleMove}
  124            onPointerLeave={() => onHover(null, null)}
  125            onFocus={() => onHover(0, key)}
  126            onBlur={() => onHover(null, null)}
  127            onKeyDown={handleKey}
  128          >
  129            <svg viewBox="0 0 100 100" preserveAspectRatio="none" className="tchart__svg">
  130              {[0, 25, 75, 100].map((y) => (
  131                <line key={y} x1="0" x2="100" y1={y} y2={y} className="tchart__gridline" vectorEffect="non-scaling-stroke" />
  132              ))}
  133              <line x1="0" x2="100" y1="50" y2="50" className="tchart__zero" vectorEffect="non-scaling-stroke" />
  134              {segments.map((points, i) => (
  135                <polyline key={i} points={points} className="tchart__line" vectorEffect="non-scaling-stroke" />
  136              ))}
  137              {crossX !== null && (
  138                <line x1={crossX} x2={crossX} y1="0" y2="100" className="tchart__cross" vectorEffect="non-scaling-stroke" />
  139              )}
  140            </svg>
  141  
  142            {hovered && crossX !== null && (
  143              <div className={`tchart__tooltip ${crossX > 60 ? "tchart__tooltip--left" : ""}`} style={{ left: `${crossX}%` }}>
  144                <div className="tchart__tooltip-time mono">−{((hoverAgoMs ?? 0) / 1000).toFixed(1)} s</div>
  145                {hoverSample === null ? (
  146                  <div className="muted">No data</div>
  147                ) : (
  148                  allSeries.map((s) => (
  149                    <div key={s.key} className="tchart__tooltip-row">
  150                      <span className="tchart__key" style={{ background: s.color }} aria-hidden />
  151                      <strong className="mono">
  152                        {hoverSample[s.key] === null ? "—" : hoverSample[s.key]!.toFixed(3)}
  153                      </strong>
  154                      <span className="muted">
  155                        {s.key} {s.unit}
  156                      </span>
  157                    </div>
  158                  ))
  159                )}
  160              </div>
  161            )}
  162          </div>
  163  
  164          <div />
  165          <div className="tchart__xaxis mono" aria-hidden>
  166            {X_TICKS_S.map((s) => (
  167              <span key={s}>{s === 0 ? "0s" : `-${s}s`}</span>
  168            ))}
  169          </div>
  170        </div>
  171      </figure>
  172    );
  173  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Single-series rolling line chart (one small multiple). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | * - fixed y-scale at ±limit so the three charts compare honestly | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * - null samples break the line: missing/stale data is a gap, never a line | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * - crosshair is shared across small multiples via `hoverAgoMs`; the hovered | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | *   chart shows one tooltip listing every series at that instant | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | * - keyboard: focus the chart, ←/→ move the crosshair, Esc clears it | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | import { useMemo, type KeyboardEvent, type PointerEvent } from "react"; | Statement / continuation | Contributes import { useMemo, type KeyboardEvent, type PointerEvent } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import type { TelemetrySample } from "@/stores/telemetryHistory"; | Statement / continuation | Contributes import type { TelemetrySample } from "@/stores/telemetryHistory"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import { formatNumber } from "@/utils/format"; | Statement / continuation | Contributes import { formatNumber } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | export type SeriesKey = "vx" \| "vy" \| "vyaw"; | Assignment / declaration | Sets or initializes state with export type SeriesKey = "vx" \| "vy" \| "vyaw";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | export interface SeriesDef { | Statement / continuation | Contributes export interface SeriesDef { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | key: SeriesKey; | Statement / continuation | Contributes key: SeriesKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | title: string; | Statement / continuation | Contributes title: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | unit: string; | Statement / continuation | Contributes unit: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | color: string; | Statement / continuation | Contributes color: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | limit: number; | Statement / continuation | Contributes limit: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | interface TelemetryChartProps { | Type, namespace or function declaration | Introduces interface TelemetryChartProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 25 | series: SeriesDef; | Statement / continuation | Contributes series: SeriesDef; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | /** All series, for the tooltip readout. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | allSeries: SeriesDef[]; | Statement / continuation | Contributes allSeries: SeriesDef[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | samples: TelemetrySample[]; | Statement / continuation | Contributes samples: TelemetrySample[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | now: number; | Statement / continuation | Contributes now: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | windowMs: number; | Statement / continuation | Contributes windowMs: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | hoverAgoMs: number \| null; | Statement / continuation | Contributes hoverAgoMs: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | hovered: boolean; | Statement / continuation | Contributes hovered: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | onHover: (agoMs: number \| null, owner: SeriesKey \| null) =&gt; void; | Call, signature or argument list | Uses onHover: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onHover: |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | const X_TICKS_S = [10, 8, 6, 4, 2, 0]; | Assignment / declaration | Sets or initializes state with const X_TICKS_S = [10, 8, 6, 4, 2, 0];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | const NEAREST_TOLERANCE_MS = 450; | Assignment / declaration | Sets or initializes state with const NEAREST_TOLERANCE_MS = 450;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | function nearestSample(samples: TelemetrySample[], t: number): TelemetrySample \| null { | Call, signature or argument list | Uses nearestSample in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | nearestSample |
| 40 | let best: TelemetrySample \| null = null; | Assignment / declaration | Sets or initializes state with let best: TelemetrySample \| null = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | let bestDt = Infinity; | Assignment / declaration | Sets or initializes state with let bestDt = Infinity;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | for (const s of samples) { | Branch, loop or handler | Controls the following block with for (const s of samples) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | const dt = Math.abs(s.t - t); | Assignment / declaration | Sets or initializes state with const dt = Math.abs(s.t - t);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | if (dt &lt; bestDt) { | Branch, loop or handler | Controls the following block with if (dt &lt; bestDt) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | best = s; | Assignment / declaration | Sets or initializes state with best = s;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | bestDt = dt; | Assignment / declaration | Sets or initializes state with bestDt = dt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | return best && bestDt &lt;= NEAREST_TOLERANCE_MS ? best : null; | Control transfer | Executes return best && bestDt &lt;= NEAREST_TOLERANCE_MS ? best : null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | export function TelemetryChart({ | Type, namespace or function declaration | Introduces export function TelemetryChart({. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 53 | series, | Statement / continuation | Contributes series, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | allSeries, | Statement / continuation | Contributes allSeries, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | samples, | Statement / continuation | Contributes samples, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | now, | Statement / continuation | Contributes now, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | windowMs, | Statement / continuation | Contributes windowMs, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | hoverAgoMs, | Statement / continuation | Contributes hoverAgoMs, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | hovered, | Statement / continuation | Contributes hovered, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | onHover, | Statement / continuation | Contributes onHover, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | }: TelemetryChartProps) { | Statement / continuation | Contributes }: TelemetryChartProps) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | const { key, limit } = series; | Assignment / declaration | Sets or initializes state with const { key, limit } = series;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | const segments = useMemo(() =&gt; { | Assignment / declaration | Sets or initializes state with const segments = useMemo(() =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | const out: string[] = []; | Assignment / declaration | Sets or initializes state with const out: string[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | let current: string[] = []; | Assignment / declaration | Sets or initializes state with let current: string[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | for (const s of samples) { | Branch, loop or handler | Controls the following block with for (const s of samples) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | const age = now - s.t; | Assignment / declaration | Sets or initializes state with const age = now - s.t;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | const v = s[key]; | Assignment / declaration | Sets or initializes state with const v = s[key];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | if (age &gt; windowMs \|\| v === null) { | Branch, loop or handler | Controls the following block with if (age &gt; windowMs \|\| v === null) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 71 | if (current.length &gt; 1) out.push(current.join(" ")); | Branch, loop or handler | Controls the following block with if (current.length &gt; 1) out.push(current.join(" "));. | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | current = []; | Assignment / declaration | Sets or initializes state with current = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | continue; | Control transfer | Executes continue; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | const x = 100 * (1 - age / windowMs); | Assignment / declaration | Sets or initializes state with const x = 100 * (1 - age / windowMs);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | const y = 50 - 50 * Math.max(-1, Math.min(1, v / limit)); | Assignment / declaration | Sets or initializes state with const y = 50 - 50 * Math.max(-1, Math.min(1, v / limit));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | current.push(`${x.toFixed(2)},${y.toFixed(2)}`); | Call, signature or argument list | Uses current.push in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | current.push |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | if (current.length &gt; 1) out.push(current.join(" ")); | Branch, loop or handler | Controls the following block with if (current.length &gt; 1) out.push(current.join(" "));. | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | else if (current.length === 1) out.push(`${current[0]} ${current[0]}`); | Branch, loop or handler | Controls the following block with else if (current.length === 1) out.push(`${current[0]} ${current[0]}`);. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | return out; | Control transfer | Executes return out; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 82 | }, [samples, now, windowMs, key, limit]); | Statement / continuation | Contributes }, [samples, now, windowMs, key, limit]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | const latest = samples.length ? samples[samples.length - 1]![key] : null; | Assignment / declaration | Sets or initializes state with const latest = samples.length ? samples[samples.length - 1]![key] : null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | const hoverSample = hoverAgoMs === null ? null : nearestSample(samples, now - hoverAgoMs); | Assignment / declaration | Sets or initializes state with const hoverSample = hoverAgoMs === null ? null : nearestSample(samples, now - hoverAgoMs);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | const crossX = hoverAgoMs === null ? null : 100 * (1 - hoverAgoMs / windowMs); | Assignment / declaration | Sets or initializes state with const crossX = hoverAgoMs === null ? null : 100 * (1 - hoverAgoMs / windowMs);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | const handleMove = (e: PointerEvent&lt;HTMLDivElement&gt;) =&gt; { | Assignment / declaration | Sets or initializes state with const handleMove = (e: PointerEvent&lt;HTMLDivElement&gt;) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | const rect = e.currentTarget.getBoundingClientRect(); | Assignment / declaration | Sets or initializes state with const rect = e.currentTarget.getBoundingClientRect();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | const frac = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width)); | Assignment / declaration | Sets or initializes state with const frac = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | onHover((1 - frac) * windowMs, key); | Call, signature or argument list | Uses onHover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onHover |
| 92 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | const handleKey = (e: KeyboardEvent&lt;HTMLDivElement&gt;) =&gt; { | Assignment / declaration | Sets or initializes state with const handleKey = (e: KeyboardEvent&lt;HTMLDivElement&gt;) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | const ago = hoverAgoMs ?? 0; | Assignment / declaration | Sets or initializes state with const ago = hoverAgoMs ?? 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | if (e.key === "ArrowLeft") onHover(Math.min(windowMs, ago + 500), key); | Branch, loop or handler | Controls the following block with if (e.key === "ArrowLeft") onHover(Math.min(windowMs, ago + 500), key);. | Can change which calls and state updates execute. | Enclosing implementation |
| 96 | else if (e.key === "ArrowRight") onHover(Math.max(0, ago - 500), key); | Branch, loop or handler | Controls the following block with else if (e.key === "ArrowRight") onHover(Math.max(0, ago - 500), key);. | Can change which calls and state updates execute. | Enclosing implementation |
| 97 | else if (e.key === "Escape") onHover(null, null); | Branch, loop or handler | Controls the following block with else if (e.key === "Escape") onHover(null, null);. | Can change which calls and state updates execute. | Enclosing implementation |
| 98 | else return; | Branch, loop or handler | Controls the following block with else return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | e.preventDefault(); | Call, signature or argument list | Uses e.preventDefault in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | e.preventDefault |
| 100 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | &lt;figure className="tchart" style={{ ["--series" as string]: series.color }}&gt; | Assignment / declaration | Sets or initializes state with &lt;figure className="tchart" style={{ ["--series" as string]: series.color }}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 104 | &lt;figcaption className="tchart__head"&gt; | Assignment / declaration | Sets or initializes state with &lt;figcaption className="tchart__head"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | &lt;span className="tchart__title"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tchart__title"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | {series.title} &lt;span className="muted"&gt;({series.unit})&lt;/span&gt; | Assignment / declaration | Sets or initializes state with {series.title} &lt;span className="muted"&gt;({series.unit})&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;span className="tchart__value mono"&gt;{latest === null ? "—" : formatNumber(latest, 2).replace(/^\\+/, "")}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tchart__value mono"&gt;{latest === null ? "—" : formatNumber(latest, 2).replace(/^\\+/, "")}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | &lt;/figcaption&gt; | JSX or markup | Contributes &lt;/figcaption&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | &lt;div className="tchart__grid"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tchart__grid"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | &lt;div className="tchart__yaxis mono" aria-hidden&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tchart__yaxis mono" aria-hidden&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 113 | &lt;span&gt;{limit.toFixed(2)}&lt;/span&gt; | Call, signature or argument list | Uses limit.toFixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limit.toFixed |
| 114 | &lt;span&gt;0.00&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;0.00&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;span&gt;-{limit.toFixed(2)}&lt;/span&gt; | Call, signature or argument list | Uses limit.toFixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limit.toFixed |
| 116 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | &lt;div | JSX or markup | Contributes &lt;div to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | className="tchart__plot" | Assignment / declaration | Sets or initializes state with className="tchart__plot". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | role="img" | Assignment / declaration | Sets or initializes state with role="img". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | tabIndex={0} | Assignment / declaration | Sets or initializes state with tabIndex={0}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | aria-label={`${series.title}, last ${windowMs / 1000} seconds. Current ${latest === null ? "no data" : latest.toFixed(3)} ${series.unit}. Use arrow keys to inspect.`} | Assignment / declaration | Sets or initializes state with aria-label={`${series.title}, last ${windowMs / 1000} seconds. Current ${latest === null ? "no data" : latest.toFixed(3)} ${series.unit}. Use ar…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | onPointerMove={handleMove} | Assignment / declaration | Sets or initializes state with onPointerMove={handleMove}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | onPointerLeave={() =&gt; onHover(null, null)} | Assignment / declaration | Sets or initializes state with onPointerLeave={() =&gt; onHover(null, null)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | onFocus={() =&gt; onHover(0, key)} | Assignment / declaration | Sets or initializes state with onFocus={() =&gt; onHover(0, key)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 | onBlur={() =&gt; onHover(null, null)} | Assignment / declaration | Sets or initializes state with onBlur={() =&gt; onHover(null, null)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 127 | onKeyDown={handleKey} | Assignment / declaration | Sets or initializes state with onKeyDown={handleKey}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | &lt;svg viewBox="0 0 100 100" preserveAspectRatio="none" className="tchart__svg"&gt; | Assignment / declaration | Sets or initializes state with &lt;svg viewBox="0 0 100 100" preserveAspectRatio="none" className="tchart__svg"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 130 | {[0, 25, 75, 100].map((y) =&gt; ( | Call, signature or argument list | Uses .map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .map |
| 131 | &lt;line key={y} x1="0" x2="100" y1={y} y2={y} className="tchart__gridline" vectorEffect="non-scaling-stroke" /&gt; | Assignment / declaration | Sets or initializes state with &lt;line key={y} x1="0" x2="100" y1={y} y2={y} className="tchart__gridline" vectorEffect="non-scaling-stroke" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 132 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | &lt;line x1="0" x2="100" y1="50" y2="50" className="tchart__zero" vectorEffect="non-scaling-stroke" /&gt; | Assignment / declaration | Sets or initializes state with &lt;line x1="0" x2="100" y1="50" y2="50" className="tchart__zero" vectorEffect="non-scaling-stroke" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | {segments.map((points, i) =&gt; ( | Call, signature or argument list | Uses segments.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | segments.map |
| 135 | &lt;polyline key={i} points={points} className="tchart__line" vectorEffect="non-scaling-stroke" /&gt; | Assignment / declaration | Sets or initializes state with &lt;polyline key={i} points={points} className="tchart__line" vectorEffect="non-scaling-stroke" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | {crossX !== null && ( | Statement / continuation | Contributes {crossX !== null && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | &lt;line x1={crossX} x2={crossX} y1="0" y2="100" className="tchart__cross" vectorEffect="non-scaling-stroke" /&gt; | Assignment / declaration | Sets or initializes state with &lt;line x1={crossX} x2={crossX} y1="0" y2="100" className="tchart__cross" vectorEffect="non-scaling-stroke" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 139 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | &lt;/svg&gt; | JSX or markup | Contributes &lt;/svg&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | {hovered && crossX !== null && ( | Statement / continuation | Contributes {hovered && crossX !== null && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | &lt;div className={`tchart__tooltip ${crossX &gt; 60 ? "tchart__tooltip--left" : ""}`} style={{ left: `${crossX}%` }}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className={`tchart__tooltip ${crossX &gt; 60 ? "tchart__tooltip--left" : ""}`} style={{ left: `${crossX}%` }}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 144 | &lt;div className="tchart__tooltip-time mono"&gt;−{((hoverAgoMs ?? 0) / 1000).toFixed(1)} s&lt;/div&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tchart__tooltip-time mono"&gt;−{((hoverAgoMs ?? 0) / 1000).toFixed(1)} s&lt;/div&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 145 | {hoverSample === null ? ( | Statement / continuation | Contributes {hoverSample === null ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | &lt;div className="muted"&gt;No data&lt;/div&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="muted"&gt;No data&lt;/div&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 148 | allSeries.map((s) =&gt; ( | Call, signature or argument list | Uses allSeries.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | allSeries.map |
| 149 | &lt;div key={s.key} className="tchart__tooltip-row"&gt; | Assignment / declaration | Sets or initializes state with &lt;div key={s.key} className="tchart__tooltip-row"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 150 | &lt;span className="tchart__key" style={{ background: s.color }} aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tchart__key" style={{ background: s.color }} aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 151 | &lt;strong className="mono"&gt; | Assignment / declaration | Sets or initializes state with &lt;strong className="mono"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 152 | {hoverSample[s.key] === null ? "—" : hoverSample[s.key]!.toFixed(3)} | Call, signature or argument list | Uses .toFixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .toFixed |
| 153 | &lt;/strong&gt; | JSX or markup | Contributes &lt;/strong&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;span className="muted"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="muted"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 155 | {s.key} {s.unit} | Statement / continuation | Contributes {s.key} {s.unit} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | &lt;div /&gt; | JSX or markup | Contributes &lt;div /&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;div className="tchart__xaxis mono" aria-hidden&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tchart__xaxis mono" aria-hidden&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 166 | {X_TICKS_S.map((s) =&gt; ( | Call, signature or argument list | Uses X_TICKS_S.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | X_TICKS_S.map |
| 167 | &lt;span key={s}&gt;{s === 0 ? "0s" : `-${s}s`}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span key={s}&gt;{s === 0 ? "0s" : `-${s}s`}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 168 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 | &lt;/figure&gt; | JSX or markup | Contributes &lt;/figure&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-020cc8ce27a3f6"></a>

#### 10.472 Booster_T2/dashboard/frontend/src/components/TelemetryValue.tsx

- Package and format — · tsx · browser / Node.js build. 40 lines.
- Role TelemetryValue — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { ReactNode } from "react";
    2  import { Icon, type IconName } from "./Icon";
    3  
    4  interface TelemetryValueProps {
    5    label: string;
    6    /** null/undefined renders as an N/A pill, never as a fake value. */
    7    value: ReactNode | null | undefined;
    8    icon?: IconName;
    9    unit?: string;
   10    hint?: string;
   11    stale?: boolean;
   12    mono?: boolean;
   13  }
   14  
   15  /** One icon/label/value row in a key-value list. */
   16  export function TelemetryValue({ label, value, icon, unit, hint, stale, mono = false }: TelemetryValueProps) {
   17    const missing = value === null || value === undefined || value === "";
   18    return (
   19      <div className={`tv ${stale ? "tv--stale" : ""}`} title={hint}>
   20        {icon && (
   21          <span className="tv__icon">
   22            <Icon name={icon} size={17} />
   23          </span>
   24        )}
   25        <span className="tv__label">{label}</span>
   26        <span className={`tv__value ${mono ? "mono" : ""}`}>
   27          {missing ? (
   28            <span className="badge badge--solid badge--sm tone-neutral" title={hint ?? "Not published yet"}>
   29              N/A
   30            </span>
   31          ) : (
   32            <>
   33              {value}
   34              {unit && <span className="tv__unit">{unit}</span>}
   35            </>
   36          )}
   37        </span>
   38      </div>
   39    );
   40  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { ReactNode } from "react"; | Statement / continuation | Contributes import type { ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Icon, type IconName } from "./Icon"; | Statement / continuation | Contributes import { Icon, type IconName } from "./Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | interface TelemetryValueProps { | Type, namespace or function declaration | Introduces interface TelemetryValueProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | /** null/undefined renders as an N/A pill, never as a fake value. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | value: ReactNode \| null \| undefined; | Statement / continuation | Contributes value: ReactNode \| null \| undefined; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | icon?: IconName; | Statement / continuation | Contributes icon?: IconName; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | unit?: string; | Statement / continuation | Contributes unit?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | hint?: string; | Statement / continuation | Contributes hint?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | stale?: boolean; | Statement / continuation | Contributes stale?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | mono?: boolean; | Statement / continuation | Contributes mono?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | /** One icon/label/value row in a key-value list. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | export function TelemetryValue({ label, value, icon, unit, hint, stale, mono = false }: TelemetryValueProps) { | Type, namespace or function declaration | Introduces export function TelemetryValue({ label, value, icon, unit, hint, stale, mono = false }: TelemetryValueProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 | const missing = value === null \|\| value === undefined \|\| value === ""; | Assignment / declaration | Sets or initializes state with const missing = value === null \|\| value === undefined \|\| value === "";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | &lt;div className={`tv ${stale ? "tv--stale" : ""}`} title={hint}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className={`tv ${stale ? "tv--stale" : ""}`} title={hint}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | {icon && ( | Statement / continuation | Contributes {icon && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | &lt;span className="tv__icon"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tv__icon"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | &lt;Icon name={icon} size={17} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name={icon} size={17} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | &lt;span className="tv__label"&gt;{label}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tv__label"&gt;{label}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | &lt;span className={`tv__value ${mono ? "mono" : ""}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={`tv__value ${mono ? "mono" : ""}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | {missing ? ( | Statement / continuation | Contributes {missing ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | &lt;span className="badge badge--solid badge--sm tone-neutral" title={hint ?? "Not published yet"}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="badge badge--solid badge--sm tone-neutral" title={hint ?? "Not published yet"}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | N/A | Statement / continuation | Contributes N/A to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 32 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | {value} | Statement / continuation | Contributes {value} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | {unit && &lt;span className="tv__unit"&gt;{unit}&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {unit && &lt;span className="tv__unit"&gt;{unit}&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-33687fb906a5d4"></a>

#### 10.473 Booster_T2/dashboard/frontend/src/components/WindowStream.tsx

- Package and format — · tsx · browser / Node.js build. 19 lines.
- Role WindowStream — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { useEffect, useState } from "react";
    2  import { simulationStreamUrl, type SimulationView } from "@/services/apiClient";
    3  
    4  export function WindowStream({ view, label }: { view: SimulationView; label: string }) {
    5    const [attempt, setAttempt] = useState(0);
    6    const [failed, setFailed] = useState(false);
    7    useEffect(() => {
    8      if (!failed) return;
    9      const timer = setTimeout(() => {
   10        setAttempt((value) => value + 1);
   11        setFailed(false);
   12      }, 1000);
   13      return () => clearTimeout(timer);
   14    }, [failed]);
   15  
   16    return failed ? <div className="simulation__empty">Reconnecting…</div> : (
   17      <img src={`${simulationStreamUrl(view)}?attempt=${attempt}`} alt={label} onError={() => setFailed(true)} />
   18    );
   19  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { useEffect, useState } from "react"; | Statement / continuation | Contributes import { useEffect, useState } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { simulationStreamUrl, type SimulationView } from "@/services/apiClient"; | Statement / continuation | Contributes import { simulationStreamUrl, type SimulationView } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | export function WindowStream({ view, label }: { view: SimulationView; label: string }) { | Type, namespace or function declaration | Introduces export function WindowStream({ view, label }: { view: SimulationView; label: string }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | const [attempt, setAttempt] = useState(0); | Assignment / declaration | Sets or initializes state with const [attempt, setAttempt] = useState(0);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 6 | const [failed, setFailed] = useState(false); | Assignment / declaration | Sets or initializes state with const [failed, setFailed] = useState(false);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 7 | useEffect(() =&gt; { | Call, signature or argument list | Uses useEffect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useEffect |
| 8 | if (!failed) return; | Branch, loop or handler | Controls the following block with if (!failed) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | const timer = setTimeout(() =&gt; { | Assignment / declaration | Sets or initializes state with const timer = setTimeout(() =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | setAttempt((value) =&gt; value + 1); | Call, signature or argument list | Uses setAttempt in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setAttempt |
| 11 | setFailed(false); | Call, signature or argument list | Uses setFailed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setFailed |
| 12 | }, 1000); | Statement / continuation | Contributes }, 1000); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | return () =&gt; clearTimeout(timer); | Control transfer | Executes return () =&gt; clearTimeout(timer); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | }, [failed]); | Statement / continuation | Contributes }, [failed]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | return failed ? &lt;div className="simulation__empty"&gt;Reconnecting…&lt;/div&gt; : ( | Control transfer | Executes return failed ? &lt;div className="simulation__empty"&gt;Reconnecting…&lt;/div&gt; : ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 | &lt;img src={`${simulationStreamUrl(view)}?attempt=${attempt}`} alt={label} onError={() =&gt; setFailed(true)} /&gt; | Assignment / declaration | Sets or initializes state with &lt;img src={`${simulationStreamUrl(view)}?attempt=${attempt}`} alt={label} onError={() =&gt; setFailed(true)} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-dbed3adeeb7311"></a>

#### 10.474 Booster_T2/dashboard/frontend/src/components/ai/AiPanels.tsx

- Package and format — · tsx · browser / Node.js build. 317 lines.
- Role AiPanels — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { useRef, useState, type ReactNode } from "react";
    2  import { Icon } from "@/components/Icon";
    3  import { Panel } from "@/components/Panel";
    4  import { StatusBadge } from "@/components/StatusBadge";
    5  import { StatusDot } from "@/components/StatusDot";
    6  import type { RobotAiView } from "@/hooks/useRobotAi";
    7  import { api } from "@/services/apiClient";
    8  import { cancelTask, proposeTask, runTask, type TaskMode, type TaskResultView, type TaskTarget } from "@/services/robotTasks";
    9  import { useRobotStore } from "@/stores/robotStore";
   10  import type { AiState } from "@/types/ai";
   11  import { COMMAND_STEP_KINDS, TERMINAL_TASK_STATES, type AiContext, type PlanStep, type StepKind, type Task, type TaskList, type TaskStatus } from "@/types/aiTasks";
   12  import { EMPTY } from "@/utils/format";
   13  import type { Tone } from "@/utils/status";
   14  
   15  const STATUS_TONE: Record<TaskStatus, Tone> = {
   16    PROPOSED: "neutral",
   17    VALIDATED: "info",
   18    READY: "ok",
   19    RUNNING: "info",
   20    WAITING: "warn",
   21    COMPLETED: "ok",
   22    FAILED: "error",
   23    REJECTED: "error",
   24    CANCELLED: "neutral",
   25  };
   26  const STEP_TONE: Record<PlanStep["status"], Tone> = {
   27    PENDING: "neutral",
   28    VALID: "info",
   29    BLOCKED: "error",
   30    RUNNING: "info",
   31    DONE: "ok",
   32    FAILED: "error",
   33    SKIPPED: "neutral",
   34    CANCELLED: "neutral",
   35  };
   36  const KIND_LABEL: Record<StepKind, string> = {
   37    inspect_state: "Inspect",
   38    motion: "Motion",
   39    manipulation: "Manipulation",
   40    navigate: "Navigate",
   41    wait: "Wait",
   42    report: "Report",
   43  };
   44  const MODE_LABEL: Record<TaskMode, string> = { dry_run: "Dry run", simulate: "Simulate" };
   45  const clock = (ms: number) => new Date(ms).toLocaleTimeString(undefined, { hour12: false });
   46  const isCommand = (k: StepKind) => COMMAND_STEP_KINDS.includes(k);
   47  
   48  function Rows({ rows }: { rows: [string, ReactNode][] }) {
   49    return (
   50      <dl className="mrows">
   51        {rows.map(([k, v]) => (
   52          <div key={k}>
   53            <dt>{k}</dt>
   54            <dd>{v}</dd>
   55          </div>
   56        ))}
   57      </dl>
   58    );
   59  }
   60  
   61  /** What the AI layer may read about the active robot: common state and catalog actions only. */
   62  export function AiContextPanel({ context }: { context: AiContext }) {
   63    const count = (d: string) => context.actions.filter((a) => a.domain === d && a.modes.length && !a.protected).length;
   64    const caps = Object.entries(context.capabilities).filter(([, s]) => s !== "unsupported");
   65    return (
   66      <Panel title="Robot Context" className="ai-context" meta={<StatusBadge state={context.health.state} label={context.health.state} size="sm" />}>
   67        <Rows
   68          rows={[
   69            ["Robot", context.name],
   70            ["Capabilities", caps.map(([k, s]) => (s === "supported" ? k : `${k} (${s.replace("_", " ")})`)).join(", ") || EMPTY],
   71            ["Requestable actions", `motion ${count("motion")} · manipulation ${count("manipulation")} · navigation ${count("navigation")}`],
   72            ["Protected actions", String(context.actions.filter((a) => a.protected).length)],
   73            ["Software commands", context.software_commands_allowed ? "allowed" : `refused: ${context.software_commands_reason ?? EMPTY}`],
   74            ["Simulation", context.simulation_available ? "available" : "unavailable"],
   75            ["Physical execution", context.physical_execution_allowed ? "allowed" : "disabled by policy (the AI cannot enable it)"],
   76          ]}
   77        />
   78        <ul className="safety__issues aictx__sections">
   79          {context.sections.map((s) => (
   80            <li key={s.key}>
   81              <StatusDot state={null} tone={s.available ? "ok" : "neutral"} label={s.state} title={s.detail} />
   82              <span>
   83                {s.key}: {s.detail || s.state}
   84              </span>
   85            </li>
   86          ))}
   87        </ul>
   88      </Panel>
   89    );
   90  }
   91  
   92  /** Which planner exists (no LLM) and what the robot's own AI service shows. */
   93  export function AiAvailabilityPanel({ tasks, conversation }: { tasks: TaskList | null; conversation: RobotAiView["conversation"] }) {
   94    const robotAi = conversation.snapshot ? `${conversation.snapshot.subtitle_topic}: ${conversation.snapshot.messages} message(s), read-only` : (conversation.missing ?? "Reading…");
   95    return (
   96      <Panel title="AI Availability" className="ai-avail">
   97        <Rows
   98          rows={[
   99            ["Task planner", tasks ? tasks.planner : EMPTY],
  100            ["Language / vision model", "none integrated"],
  101            ["Robot AI service", robotAi],
  102            ["Authority", "proposes only; commands run through the robot's own guarded paths"],
  103          ]}
  104        />
  105        {tasks && <p className="muted aiavail__note">{tasks.planner_detail}</p>}
  106      </Panel>
  107    );
  108  }
  109  
  110  /** One robot's task commands; results for a robot no longer shown are dropped (see robotTasks). */
  111  function useTaskTarget(robotId: string) {
  112    const active = useRobotStore((s) => s.active?.id ?? null);
  113    const current = useRef(active);
  114    current.current = active;
  115    return (): TaskTarget | null =>
  116      active && active === robotId ? { client: api.ai(robotId as Parameters<typeof api.ai>[0]), isCurrent: () => current.current === robotId } : null;
  117  }
  118  
  119  /** Operator intent → a proposed plan for this robot (nothing runs until Run). */
  120  export function TaskInputPanel({ context, onTask }: { context: AiContext; onTask: (t: Task | null, error: string | null) => void }) {
  121    const target = useTaskTarget(context.robot_id);
  122    const [intent, setIntent] = useState("");
  123    const [mode, setMode] = useState<TaskMode>("dry_run");
  124    const [pending, setPending] = useState(false);
  125    const view: TaskResultView = { result: (t) => onTask(t, null), error: (e) => e && onTask(null, e), pending: setPending };
  126    const submit = () => {
  127      const t = target();
  128      if (t && intent.trim()) void proposeTask(t, view, intent.trim(), mode);
  129    };
  130    return (
  131      <Panel title="Task Intent" className="ai-input" bodyClassName="aiplan">
  132        <form
  133          className="aiplan__input"
  134          onSubmit={(e) => {
  135            e.preventDefault();
  136            submit();
  137          }}
  138        >
  139          <input className="aiplan__text" value={intent} onChange={(e) => setIntent(e.target.value)} placeholder="e.g. check status and wave" aria-label="Task intent" maxLength={300} />
  140          <button type="submit" className="mbtn mbtn--accent" disabled={pending || !intent.trim()}>
  141            Propose plan
  142          </button>
  143        </form>
  144        <div className="segs" role="group" aria-label="Task mode">
  145          {(["dry_run", "simulate"] as const).map((m) => (
  146            <button key={m} type="button" className={`seg ${mode === m ? "seg--on" : ""}`} aria-pressed={mode === m} onClick={() => setMode(m)}>
  147              {MODE_LABEL[m]}
  148            </button>
  149          ))}
  150        </div>
  151        <p className="muted aiempty">Physical: unavailable (disabled by policy; the AI layer cannot enable it).</p>
  152      </Panel>
  153    );
  154  }
  155  
  156  function StepRow({ step, mode }: { step: PlanStep; mode: Task["mode"] }) {
  157    const command = isCommand(step.kind);
  158    return (
  159      <li className={`aistep ${command ? "aistep--command" : "aistep--info"}`}>
  160        <span className="aistep__n mono">{step.index + 1}</span>
  161        <div className="aistep__body">
  162          <div className="aistep__head">
  163            <span className={`aistep__kind ${command ? "aistep__kind--command" : ""}`}>{command ? `${KIND_LABEL[step.kind]} · ${mode === "simulate" ? "software simulation" : "dry run"}` : `${KIND_LABEL[step.kind]} · informational`}</span>
  164            <StatusDot state={null} tone={STEP_TONE[step.status]} label={step.status} title={step.reason ?? undefined} />
  165          </div>
  166          <span>
  167            {step.description || step.action_id || step.target || EMPTY}
  168            {step.action_id && <span className="mono muted"> ({step.action_id})</span>}
  169          </span>
  170          {(step.detail || step.reason) && (
  171            <span className="muted aistep__detail">
  172              {step.reason ? `${step.reason}: ` : ""}
  173              {step.detail}
  174            </span>
  175          )}
  176          {step.request_id && <span className="mono muted aistep__detail">request {step.request_id}</span>}
  177        </div>
  178      </li>
  179    );
  180  }
  181  
  182  /** The plan and its validation: each step resolved against the robot's own catalogs and policies. */
  183  export function PlanPanel({ task }: { task: Task | null }) {
  184    return (
  185      <Panel title="Generated Plan" className="ai-plan">
  186        {!task ? (
  187          <p className="muted aiempty">No task selected. Propose a plan or pick one from the history.</p>
  188        ) : task.steps.length === 0 ? (
  189          <p className="muted aiempty">No steps: {task.detail}</p>
  190        ) : (
  191          <ol className="aisteps">
  192            {task.steps.map((s) => (
  193              <StepRow key={s.index} step={s} mode={task.mode} />
  194            ))}
  195          </ol>
  196        )}
  197      </Panel>
  198    );
  199  }
  200  
  201  /** Status of the selected task and the only controls: run / continue and cancel, for its own robot. */
  202  export function TaskStatusPanel({ task, onTask, error }: { task: Task | null; onTask: (t: Task | null, error: string | null) => void; error: string | null }) {
  203    const target = useTaskTarget(task?.robot_id ?? "");
  204    const [pending, setPending] = useState(false);
  205    const view: TaskResultView = { result: (t) => onTask(t, null), error: (e) => e && onTask(null, e), pending: setPending };
  206    const runnable = task !== null && (["READY", "VALIDATED", "WAITING", "RUNNING"] as TaskStatus[]).includes(task.status);
  207    const cancellable = task !== null && !TERMINAL_TASK_STATES.includes(task.status);
  208    return (
  209      <Panel title="Task Status" className="ai-status" meta={task && <StatusBadge state={task.status} tone={STATUS_TONE[task.status]} label={task.status} size="sm" />}>
  210        {task ? (
  211          <>
  212            <Rows
  213              rows={[
  214                ["Intent", task.intent],
  215                ["Mode", MODE_LABEL[task.mode as TaskMode] ?? task.mode],
  216                ["Current step", task.current_step === null ? EMPTY : String(task.current_step + 1)],
  217                ["Reason", task.reason ?? EMPTY],
  218                ["Task id", <span key="i" className="mono">{task.task_id}</span>],
  219              ]}
  220            />
  221            {task.detail && <p className="muted aiempty">{task.detail}</p>}
  222            <div className="aitask__actions">
  223              {runnable && (
  224                <button type="button" className="mbtn mbtn--accent" disabled={pending} onClick={() => { const t = target(); if (t) void runTask(t, view, task.task_id); }}>
  225                  {task.status === "WAITING" || task.status === "RUNNING" ? "Continue" : "Run"}
  226                </button>
  227              )}
  228              {cancellable && (
  229                <button type="button" className="mbtn" disabled={pending} onClick={() => { const t = target(); if (t) void cancelTask(t, view, task.task_id); }}>
  230                  Cancel task
  231                </button>
  232              )}
  233            </div>
  234          </>
  235        ) : (
  236          <p className="muted aiempty">No task selected.</p>
  237        )}
  238        {error && (
  239          <p className="inline-error tone-error" role="alert">
  240            {error}
  241          </p>
  242        )}
  243      </Panel>
  244    );
  245  }
  246  
  247  /** Reasons from the context and the selected task (normalized). */
  248  export function AiIssuesPanel({ context, task }: { context: AiContext; task: Task | null }) {
  249    const items = [
  250      ...context.issues,
  251      ...(context.software_commands_allowed ? [] : [`Software commands refused: ${context.software_commands_reason ?? EMPTY}`]),
  252      ...(task?.steps.filter((s) => s.reason).map((s) => `Step ${s.index + 1}: ${s.reason} (${s.detail})`) ?? []),
  253    ];
  254    return (
  255      <Panel title="Issues" className="ai-issues">
  256        <ul className="safety__issues">
  257          {items.length ? items.map((m, i) => <li key={i}>{m}</li>) : <li className="muted">No issues reported.</li>}
  258        </ul>
  259      </Panel>
  260    );
  261  }
  262  
  263  /** This robot's recent tasks (newest first); select one to see its plan. */
  264  export function TaskHistoryPanel({ tasks, selected, onSelect }: { tasks: TaskList | null; selected: string | null; onSelect: (id: string) => void }) {
  265    const list = tasks?.tasks ?? [];
  266    return (
  267      <Panel title="Recent Tasks" className="ai-history">
  268        {list.length === 0 ? (
  269          <p className="muted aiempty">No tasks for this robot yet.</p>
  270        ) : (
  271          <ul className="aihistory">
  272            {list.map((t) => (
  273              <li key={t.task_id}>
  274                <button type="button" className={`aihistory__item ${selected === t.task_id ? "aihistory__item--on" : ""}`} onClick={() => onSelect(t.task_id)}>
  275                  <span className="mono muted">{clock(t.created_at)}</span>
  276                  <span className="aihistory__intent">{t.intent}</span>
  277                  <StatusDot state={null} tone={STATUS_TONE[t.status]} label={t.status} />
  278                </button>
  279              </li>
  280            ))}
  281          </ul>
  282        )}
  283      </Panel>
  284    );
  285  }
  286  
  287  /** The robot's own AI conversation (read-only), when its integration publishes one. */
  288  export function ConversationPanel({ conversation }: { conversation: RobotAiView["conversation"] }) {
  289    const state: AiState | null = conversation.snapshot;
  290    const entries = state?.entries ?? [];
  291    return (
  292      <Panel title="Robot AI Conversation" className="ai-chat">
  293        {!state ? (
  294          <p className="muted aichat__empty">{conversation.missing ?? "Reading…"}</p>
  295        ) : entries.length === 0 ? (
  296          <p className="muted aichat__empty">No conversation yet. Entries appear when the robot&apos;s AI chat publishes {state.subtitle_topic}.</p>
  297        ) : (
  298          <ol className="aichat">
  299            {[...entries].reverse().map((e) => (
  300              <li key={e.seq} className={e.from_robot ? "aichat__robot" : "aichat__user"}>
  301                <Icon name={e.from_robot ? "robot" : "posture"} size={18} />
  302                <div>
  303                  <div className="aichat__head">
  304                    <strong>{e.from_robot ? "Robot" : "User"}</strong>
  305                    <span className="mono muted">{clock(e.last_wall_ms)}</span>
  306                  </div>
  307                  <p>
  308                    “{e.text}”{!e.definite && <span className="muted"> …</span>}
  309                  </p>
  310                </div>
  311              </li>
  312            ))}
  313          </ol>
  314        )}
  315      </Panel>
  316    );
  317  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { useRef, useState, type ReactNode } from "react"; | Statement / continuation | Contributes import { useRef, useState, type ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Icon } from "@/components/Icon"; | Statement / continuation | Contributes import { Icon } from "@/components/Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { Panel } from "@/components/Panel"; | Statement / continuation | Contributes import { Panel } from "@/components/Panel"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { StatusBadge } from "@/components/StatusBadge"; | Statement / continuation | Contributes import { StatusBadge } from "@/components/StatusBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import { StatusDot } from "@/components/StatusDot"; | Statement / continuation | Contributes import { StatusDot } from "@/components/StatusDot"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import type { RobotAiView } from "@/hooks/useRobotAi"; | Statement / continuation | Contributes import type { RobotAiView } from "@/hooks/useRobotAi"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { api } from "@/services/apiClient"; | Statement / continuation | Contributes import { api } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { cancelTask, proposeTask, runTask, type TaskMode, type TaskResultView, type TaskTarget } from "@/services/robotTasks"; | Statement / continuation | Contributes import { cancelTask, proposeTask, runTask, type TaskMode, type TaskResultView, type TaskTarget } from "@/services/robotTasks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import type { AiState } from "@/types/ai"; | Statement / continuation | Contributes import type { AiState } from "@/types/ai"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import { COMMAND_STEP_KINDS, TERMINAL_TASK_STATES, type AiContext, type PlanStep, type StepKind, type Task, type TaskList, type TaskStatus } from "@/types/aiTasks"; | Statement / continuation | Contributes import { COMMAND_STEP_KINDS, TERMINAL_TASK_STATES, type AiContext, type PlanStep, type StepKind, type Task, type TaskList, type TaskStatus } from "@/… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import { EMPTY } from "@/utils/format"; | Statement / continuation | Contributes import { EMPTY } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | import type { Tone } from "@/utils/status"; | Statement / continuation | Contributes import type { Tone } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | const STATUS_TONE: Record&lt;TaskStatus, Tone&gt; = { | Assignment / declaration | Sets or initializes state with const STATUS_TONE: Record&lt;TaskStatus, Tone&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | PROPOSED: "neutral", | Statement / continuation | Contributes PROPOSED: "neutral", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | VALIDATED: "info", | Statement / continuation | Contributes VALIDATED: "info", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | READY: "ok", | Statement / continuation | Contributes READY: "ok", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | RUNNING: "info", | Statement / continuation | Contributes RUNNING: "info", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | WAITING: "warn", | Statement / continuation | Contributes WAITING: "warn", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | COMPLETED: "ok", | Statement / continuation | Contributes COMPLETED: "ok", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | FAILED: "error", | Statement / continuation | Contributes FAILED: "error", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | REJECTED: "error", | Statement / continuation | Contributes REJECTED: "error", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | CANCELLED: "neutral", | Statement / continuation | Contributes CANCELLED: "neutral", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | const STEP_TONE: Record&lt;PlanStep["status"], Tone&gt; = { | Assignment / declaration | Sets or initializes state with const STEP_TONE: Record&lt;PlanStep["status"], Tone&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | PENDING: "neutral", | Statement / continuation | Contributes PENDING: "neutral", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | VALID: "info", | Statement / continuation | Contributes VALID: "info", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | BLOCKED: "error", | Statement / continuation | Contributes BLOCKED: "error", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | RUNNING: "info", | Statement / continuation | Contributes RUNNING: "info", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | DONE: "ok", | Statement / continuation | Contributes DONE: "ok", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | FAILED: "error", | Statement / continuation | Contributes FAILED: "error", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | SKIPPED: "neutral", | Statement / continuation | Contributes SKIPPED: "neutral", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | CANCELLED: "neutral", | Statement / continuation | Contributes CANCELLED: "neutral", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | const KIND_LABEL: Record&lt;StepKind, string&gt; = { | Assignment / declaration | Sets or initializes state with const KIND_LABEL: Record&lt;StepKind, string&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | inspect_state: "Inspect", | Statement / continuation | Contributes inspect_state: "Inspect", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | motion: "Motion", | Statement / continuation | Contributes motion: "Motion", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | manipulation: "Manipulation", | Statement / continuation | Contributes manipulation: "Manipulation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | navigate: "Navigate", | Statement / continuation | Contributes navigate: "Navigate", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | wait: "Wait", | Statement / continuation | Contributes wait: "Wait", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | report: "Report", | Statement / continuation | Contributes report: "Report", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | const MODE_LABEL: Record&lt;TaskMode, string&gt; = { dry_run: "Dry run", simulate: "Simulate" }; | Assignment / declaration | Sets or initializes state with const MODE_LABEL: Record&lt;TaskMode, string&gt; = { dry_run: "Dry run", simulate: "Simulate" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | const clock = (ms: number) =&gt; new Date(ms).toLocaleTimeString(undefined, { hour12: false }); | Assignment / declaration | Sets or initializes state with const clock = (ms: number) =&gt; new Date(ms).toLocaleTimeString(undefined, { hour12: false });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | const isCommand = (k: StepKind) =&gt; COMMAND_STEP_KINDS.includes(k); | Assignment / declaration | Sets or initializes state with const isCommand = (k: StepKind) =&gt; COMMAND_STEP_KINDS.includes(k);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | function Rows({ rows }: { rows: [string, ReactNode][] }) { | Call, signature or argument list | Uses Rows in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Rows |
| 49 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | &lt;dl className="mrows"&gt; | Assignment / declaration | Sets or initializes state with &lt;dl className="mrows"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | {rows.map(([k, v]) =&gt; ( | Call, signature or argument list | Uses rows.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rows.map |
| 52 | &lt;div key={k}&gt; | Assignment / declaration | Sets or initializes state with &lt;div key={k}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | &lt;dt&gt;{k}&lt;/dt&gt; | JSX or markup | Contributes &lt;dt&gt;{k}&lt;/dt&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;dd&gt;{v}&lt;/dd&gt; | JSX or markup | Contributes &lt;dd&gt;{v}&lt;/dd&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;/dl&gt; | JSX or markup | Contributes &lt;/dl&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | /** What the AI layer may read about the active robot: common state and catalog actions only. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | export function AiContextPanel({ context }: { context: AiContext }) { | Type, namespace or function declaration | Introduces export function AiContextPanel({ context }: { context: AiContext }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 63 | const count = (d: string) =&gt; context.actions.filter((a) =&gt; a.domain === d && a.modes.length && !a.protected).length; | Assignment / declaration | Sets or initializes state with const count = (d: string) =&gt; context.actions.filter((a) =&gt; a.domain === d && a.modes.length && !a.protected).length;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | const caps = Object.entries(context.capabilities).filter(([, s]) =&gt; s !== "unsupported"); | Assignment / declaration | Sets or initializes state with const caps = Object.entries(context.capabilities).filter(([, s]) =&gt; s !== "unsupported");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | &lt;Panel title="Robot Context" className="ai-context" meta={&lt;StatusBadge state={context.health.state} label={context.health.state} size="sm" /&gt;}&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Robot Context" className="ai-context" meta={&lt;StatusBadge state={context.health.state} label={context.health.state} size="sm" /&gt;}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | &lt;Rows | JSX or markup | Contributes &lt;Rows to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | rows={[ | Assignment / declaration | Sets or initializes state with rows={[. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | ["Robot", context.name], | Statement / continuation | Contributes ["Robot", context.name], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | ["Capabilities", caps.map(([k, s]) =&gt; (s === "supported" ? k : `${k} (${s.replace("_", " ")})`)).join(", ") \|\| EMPTY], | Call, signature or argument list | Uses caps.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | caps.map |
| 71 | ["Requestable actions", `motion ${count("motion")} · manipulation ${count("manipulation")} · navigation ${count("navigation")}`], | Call, signature or argument list | Uses count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | count |
| 72 | ["Protected actions", String(context.actions.filter((a) =&gt; a.protected).length)], | Call, signature or argument list | Uses String in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | String |
| 73 | ["Software commands", context.software_commands_allowed ? "allowed" : `refused: ${context.software_commands_reason ?? EMPTY}`], | Statement / continuation | Contributes ["Software commands", context.software_commands_allowed ? "allowed" : `refused: ${context.software_commands_reason ?? EMPTY}`], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | ["Simulation", context.simulation_available ? "available" : "unavailable"], | Statement / continuation | Contributes ["Simulation", context.simulation_available ? "available" : "unavailable"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | ["Physical execution", context.physical_execution_allowed ? "allowed" : "disabled by policy (the AI cannot enable it)"], | Call, signature or argument list | Uses policy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | policy |
| 76 | ]} | Statement / continuation | Contributes ]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | &lt;ul className="safety__issues aictx__sections"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="safety__issues aictx__sections"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | {context.sections.map((s) =&gt; ( | Call, signature or argument list | Uses context.sections.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | context.sections.map |
| 80 | &lt;li key={s.key}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={s.key}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | &lt;StatusDot state={null} tone={s.available ? "ok" : "neutral"} label={s.state} title={s.detail} /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={null} tone={s.available ? "ok" : "neutral"} label={s.state} title={s.detail} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | &lt;span&gt; | JSX or markup | Contributes &lt;span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | {s.key}: {s.detail \|\| s.state} | Statement / continuation | Contributes {s.key}: {s.detail \|\| s.state} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | /** Which planner exists (no LLM) and what the robot's own AI service shows. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | export function AiAvailabilityPanel({ tasks, conversation }: { tasks: TaskList \| null; conversation: RobotAiView["conversation"] }) { | Type, namespace or function declaration | Introduces export function AiAvailabilityPanel({ tasks, conversation }: { tasks: TaskList \| null; conversation: RobotAiView["conversation"] }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 94 | const robotAi = conversation.snapshot ? `${conversation.snapshot.subtitle_topic}: ${conversation.snapshot.messages} message(s), read-only` : (conversation.missing ?? "Reading…"); | Assignment / declaration | Sets or initializes state with const robotAi = conversation.snapshot ? `${conversation.snapshot.subtitle_topic}: ${conversation.snapshot.messages} message(s), read-only` : (co…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | &lt;Panel title="AI Availability" className="ai-avail"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="AI Availability" className="ai-avail"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | &lt;Rows | JSX or markup | Contributes &lt;Rows to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | rows={[ | Assignment / declaration | Sets or initializes state with rows={[. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | ["Task planner", tasks ? tasks.planner : EMPTY], | Statement / continuation | Contributes ["Task planner", tasks ? tasks.planner : EMPTY], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | ["Language / vision model", "none integrated"], | Statement / continuation | Contributes ["Language / vision model", "none integrated"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | ["Robot AI service", robotAi], | Statement / continuation | Contributes ["Robot AI service", robotAi], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | ["Authority", "proposes only; commands run through the robot's own guarded paths"], | Statement / continuation | Contributes ["Authority", "proposes only; commands run through the robot's own guarded paths"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | ]} | Statement / continuation | Contributes ]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | {tasks && &lt;p className="muted aiavail__note"&gt;{tasks.planner_detail}&lt;/p&gt;} | Assignment / declaration | Sets or initializes state with {tasks && &lt;p className="muted aiavail__note"&gt;{tasks.planner_detail}&lt;/p&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | /** One robot's task commands; results for a robot no longer shown are dropped (see robotTasks). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | function useTaskTarget(robotId: string) { | Call, signature or argument list | Uses useTaskTarget in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useTaskTarget |
| 112 | const active = useRobotStore((s) =&gt; s.active?.id ?? null); | Assignment / declaration | Sets or initializes state with const active = useRobotStore((s) =&gt; s.active?.id ?? null);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 113 | const current = useRef(active); | Assignment / declaration | Sets or initializes state with const current = useRef(active);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 114 | current.current = active; | Assignment / declaration | Sets or initializes state with current.current = active;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | return (): TaskTarget \| null =&gt; | Control transfer | Executes return (): TaskTarget \| null =&gt; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 116 | active && active === robotId ? { client: api.ai(robotId as Parameters&lt;typeof api.ai&gt;[0]), isCurrent: () =&gt; current.current === robotId } : null; | Call, signature or argument list | Uses api.ai in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.ai |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | /** Operator intent → a proposed plan for this robot (nothing runs until Run). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | export function TaskInputPanel({ context, onTask }: { context: AiContext; onTask: (t: Task \| null, error: string \| null) =&gt; void }) { | Type, namespace or function declaration | Introduces export function TaskInputPanel({ context, onTask }: { context: AiContext; onTask: (t: Task \| null, error: string \| null) =&gt; void }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 121 | const target = useTaskTarget(context.robot_id); | Assignment / declaration | Sets or initializes state with const target = useTaskTarget(context.robot_id);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | const [intent, setIntent] = useState(""); | Assignment / declaration | Sets or initializes state with const [intent, setIntent] = useState("");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | const [mode, setMode] = useState&lt;TaskMode&gt;("dry_run"); | Assignment / declaration | Sets or initializes state with const [mode, setMode] = useState&lt;TaskMode&gt;("dry_run");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | const [pending, setPending] = useState(false); | Assignment / declaration | Sets or initializes state with const [pending, setPending] = useState(false);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | const view: TaskResultView = { result: (t) =&gt; onTask(t, null), error: (e) =&gt; e && onTask(null, e), pending: setPending }; | Assignment / declaration | Sets or initializes state with const view: TaskResultView = { result: (t) =&gt; onTask(t, null), error: (e) =&gt; e && onTask(null, e), pending: setPending };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 | const submit = () =&gt; { | Assignment / declaration | Sets or initializes state with const submit = () =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 127 | const t = target(); | Assignment / declaration | Sets or initializes state with const t = target();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 | if (t && intent.trim()) void proposeTask(t, view, intent.trim(), mode); | Branch, loop or handler | Controls the following block with if (t && intent.trim()) void proposeTask(t, view, intent.trim(), mode);. | Can change which calls and state updates execute. | Enclosing implementation |
| 129 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 131 | &lt;Panel title="Task Intent" className="ai-input" bodyClassName="aiplan"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Task Intent" className="ai-input" bodyClassName="aiplan"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 132 | &lt;form | JSX or markup | Contributes &lt;form to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | className="aiplan__input" | Assignment / declaration | Sets or initializes state with className="aiplan__input". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | onSubmit={(e) =&gt; { | Assignment / declaration | Sets or initializes state with onSubmit={(e) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 135 | e.preventDefault(); | Call, signature or argument list | Uses e.preventDefault in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | e.preventDefault |
| 136 | submit(); | Call, signature or argument list | Uses submit in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | submit |
| 137 | }} | Statement / continuation | Contributes }} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | &lt;input className="aiplan__text" value={intent} onChange={(e) =&gt; setIntent(e.target.value)} placeholder="e.g. check status and wave" aria-label="Task intent" maxLength={300} /&gt; | Assignment / declaration | Sets or initializes state with &lt;input className="aiplan__text" value={intent} onChange={(e) =&gt; setIntent(e.target.value)} placeholder="e.g. check status and wave" aria-label="…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 140 | &lt;button type="submit" className="mbtn mbtn--accent" disabled={pending \|\| !intent.trim()}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="submit" className="mbtn mbtn--accent" disabled={pending \|\| !intent.trim()}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 141 | Propose plan | Statement / continuation | Contributes Propose plan to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;/form&gt; | JSX or markup | Contributes &lt;/form&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;div className="segs" role="group" aria-label="Task mode"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="segs" role="group" aria-label="Task mode"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 145 | {(["dry_run", "simulate"] as const).map((m) =&gt; ( | Call, signature or argument list | Uses .map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .map |
| 146 | &lt;button key={m} type="button" className={`seg ${mode === m ? "seg--on" : ""}`} aria-pressed={mode === m} onClick={() =&gt; setMode(m)}&gt; | Assignment / declaration | Sets or initializes state with &lt;button key={m} type="button" className={`seg ${mode === m ? "seg--on" : ""}`} aria-pressed={mode === m} onClick={() =&gt; setMode(m)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | {MODE_LABEL[m]} | Statement / continuation | Contributes {MODE_LABEL[m]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;p className="muted aiempty"&gt;Physical: unavailable (disabled by policy; the AI layer cannot enable it).&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted aiempty"&gt;Physical: unavailable (disabled by policy; the AI layer cannot enable it).&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 152 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | function StepRow({ step, mode }: { step: PlanStep; mode: Task["mode"] }) { | Call, signature or argument list | Uses StepRow in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | StepRow |
| 157 | const command = isCommand(step.kind); | Assignment / declaration | Sets or initializes state with const command = isCommand(step.kind);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 158 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 159 | &lt;li className={`aistep ${command ? "aistep--command" : "aistep--info"}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;li className={`aistep ${command ? "aistep--command" : "aistep--info"}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 160 | &lt;span className="aistep__n mono"&gt;{step.index + 1}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="aistep__n mono"&gt;{step.index + 1}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 161 | &lt;div className="aistep__body"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="aistep__body"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 162 | &lt;div className="aistep__head"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="aistep__head"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 163 | &lt;span className={`aistep__kind ${command ? "aistep__kind--command" : ""}`}&gt;{command ? `${KIND_LABEL[step.kind]} · ${mode === "simulate" ? "software simulation" : "dry run"}` : `${KIND_LABEL[step.kind]} · informational`}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={`aistep__kind ${command ? "aistep__kind--command" : ""}`}&gt;{command ? `${KIND_LABEL[step.kind]} · ${mode === "simulate" ? "softw…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | &lt;StatusDot state={null} tone={STEP_TONE[step.status]} label={step.status} title={step.reason ?? undefined} /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={null} tone={STEP_TONE[step.status]} label={step.status} title={step.reason ?? undefined} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 165 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;span&gt; | JSX or markup | Contributes &lt;span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | {step.description \|\| step.action_id \|\| step.target \|\| EMPTY} | Statement / continuation | Contributes {step.description \|\| step.action_id \|\| step.target \|\| EMPTY} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | {step.action_id && &lt;span className="mono muted"&gt; ({step.action_id})&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {step.action_id && &lt;span className="mono muted"&gt; ({step.action_id})&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 169 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | {(step.detail \|\| step.reason) && ( | Statement / continuation | Contributes {(step.detail \|\| step.reason) && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | &lt;span className="muted aistep__detail"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="muted aistep__detail"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 172 | {step.reason ? `${step.reason}: ` : ""} | Statement / continuation | Contributes {step.reason ? `${step.reason}: ` : ""} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | {step.detail} | Statement / continuation | Contributes {step.detail} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | {step.request_id && &lt;span className="mono muted aistep__detail"&gt;request {step.request_id}&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {step.request_id && &lt;span className="mono muted aistep__detail"&gt;request {step.request_id}&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 177 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | /** The plan and its validation: each step resolved against the robot's own catalogs and policies. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | export function PlanPanel({ task }: { task: Task \| null }) { | Type, namespace or function declaration | Introduces export function PlanPanel({ task }: { task: Task \| null }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 184 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 185 | &lt;Panel title="Generated Plan" className="ai-plan"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Generated Plan" className="ai-plan"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 186 | {!task ? ( | Statement / continuation | Contributes {!task ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | &lt;p className="muted aiempty"&gt;No task selected. Propose a plan or pick one from the history.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted aiempty"&gt;No task selected. Propose a plan or pick one from the history.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 188 | ) : task.steps.length === 0 ? ( | Statement / continuation | Contributes ) : task.steps.length === 0 ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | &lt;p className="muted aiempty"&gt;No steps: {task.detail}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted aiempty"&gt;No steps: {task.detail}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 190 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 191 | &lt;ol className="aisteps"&gt; | Assignment / declaration | Sets or initializes state with &lt;ol className="aisteps"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 192 | {task.steps.map((s) =&gt; ( | Call, signature or argument list | Uses task.steps.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | task.steps.map |
| 193 | &lt;StepRow key={s.index} step={s} mode={task.mode} /&gt; | Assignment / declaration | Sets or initializes state with &lt;StepRow key={s.index} step={s} mode={task.mode} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 194 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | &lt;/ol&gt; | JSX or markup | Contributes &lt;/ol&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | /** Status of the selected task and the only controls: run / continue and cancel, for its own robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 202 | export function TaskStatusPanel({ task, onTask, error }: { task: Task \| null; onTask: (t: Task \| null, error: string \| null) =&gt; void; error: string \| null }) { | Type, namespace or function declaration | Introduces export function TaskStatusPanel({ task, onTask, error }: { task: Task \| null; onTask: (t: Task \| null, error: string \| null) =&gt; void; error: str…. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 203 | const target = useTaskTarget(task?.robot_id ?? ""); | Assignment / declaration | Sets or initializes state with const target = useTaskTarget(task?.robot_id ?? "");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 204 | const [pending, setPending] = useState(false); | Assignment / declaration | Sets or initializes state with const [pending, setPending] = useState(false);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 205 | const view: TaskResultView = { result: (t) =&gt; onTask(t, null), error: (e) =&gt; e && onTask(null, e), pending: setPending }; | Assignment / declaration | Sets or initializes state with const view: TaskResultView = { result: (t) =&gt; onTask(t, null), error: (e) =&gt; e && onTask(null, e), pending: setPending };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 206 | const runnable = task !== null && (["READY", "VALIDATED", "WAITING", "RUNNING"] as TaskStatus[]).includes(task.status); | Assignment / declaration | Sets or initializes state with const runnable = task !== null && (["READY", "VALIDATED", "WAITING", "RUNNING"] as TaskStatus[]).includes(task.status);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 | const cancellable = task !== null && !TERMINAL_TASK_STATES.includes(task.status); | Assignment / declaration | Sets or initializes state with const cancellable = task !== null && !TERMINAL_TASK_STATES.includes(task.status);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 208 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 209 | &lt;Panel title="Task Status" className="ai-status" meta={task && &lt;StatusBadge state={task.status} tone={STATUS_TONE[task.status]} label={task.status} size="sm" /&gt;}&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Task Status" className="ai-status" meta={task && &lt;StatusBadge state={task.status} tone={STATUS_TONE[task.status]} label={task.stat…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 210 | {task ? ( | Statement / continuation | Contributes {task ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 | &lt;Rows | JSX or markup | Contributes &lt;Rows to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 | rows={[ | Assignment / declaration | Sets or initializes state with rows={[. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 214 | ["Intent", task.intent], | Statement / continuation | Contributes ["Intent", task.intent], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | ["Mode", MODE_LABEL[task.mode as TaskMode] ?? task.mode], | Statement / continuation | Contributes ["Mode", MODE_LABEL[task.mode as TaskMode] ?? task.mode], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | ["Current step", task.current_step === null ? EMPTY : String(task.current_step + 1)], | Call, signature or argument list | Uses String in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | String |
| 217 | ["Reason", task.reason ?? EMPTY], | Statement / continuation | Contributes ["Reason", task.reason ?? EMPTY], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | ["Task id", &lt;span key="i" className="mono"&gt;{task.task_id}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Task id", &lt;span key="i" className="mono"&gt;{task.task_id}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 219 | ]} | Statement / continuation | Contributes ]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | {task.detail && &lt;p className="muted aiempty"&gt;{task.detail}&lt;/p&gt;} | Assignment / declaration | Sets or initializes state with {task.detail && &lt;p className="muted aiempty"&gt;{task.detail}&lt;/p&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 222 | &lt;div className="aitask__actions"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="aitask__actions"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 223 | {runnable && ( | Statement / continuation | Contributes {runnable && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | &lt;button type="button" className="mbtn mbtn--accent" disabled={pending} onClick={() =&gt; { const t = target(); if (t) void runTask(t, view, task.task_id); }}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="mbtn mbtn--accent" disabled={pending} onClick={() =&gt; { const t = target(); if (t) void runTask(t, view, task.ta…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 225 | {task.status === "WAITING" \|\| task.status === "RUNNING" ? "Continue" : "Run"} | Statement / continuation | Contributes {task.status === "WAITING" \|\| task.status === "RUNNING" ? "Continue" : "Run"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 227 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | {cancellable && ( | Statement / continuation | Contributes {cancellable && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | &lt;button type="button" className="mbtn" disabled={pending} onClick={() =&gt; { const t = target(); if (t) void cancelTask(t, view, task.task_id); }}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="mbtn" disabled={pending} onClick={() =&gt; { const t = target(); if (t) void cancelTask(t, view, task.task_id); }}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 230 | Cancel task | Statement / continuation | Contributes Cancel task to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 236 | &lt;p className="muted aiempty"&gt;No task selected.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted aiempty"&gt;No task selected.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 237 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | {error && ( | Statement / continuation | Contributes {error && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | &lt;p className="inline-error tone-error" role="alert"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="inline-error tone-error" role="alert"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 240 | {error} | Statement / continuation | Contributes {error} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | /** Reasons from the context and the selected task (normalized). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | export function AiIssuesPanel({ context, task }: { context: AiContext; task: Task \| null }) { | Type, namespace or function declaration | Introduces export function AiIssuesPanel({ context, task }: { context: AiContext; task: Task \| null }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 249 | const items = [ | Assignment / declaration | Sets or initializes state with const items = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 250 | ...context.issues, | Statement / continuation | Contributes ...context.issues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | ...(context.software_commands_allowed ? [] : [`Software commands refused: ${context.software_commands_reason ?? EMPTY}`]), | Call, signature or argument list | Uses ... in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ... |
| 252 | ...(task?.steps.filter((s) =&gt; s.reason).map((s) =&gt; `Step ${s.index + 1}: ${s.reason} (${s.detail})`) ?? []), | Call, signature or argument list | Uses ... in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ... |
| 253 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 255 | &lt;Panel title="Issues" className="ai-issues"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Issues" className="ai-issues"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 256 | &lt;ul className="safety__issues"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="safety__issues"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 257 | {items.length ? items.map((m, i) =&gt; &lt;li key={i}&gt;{m}&lt;/li&gt;) : &lt;li className="muted"&gt;No issues reported.&lt;/li&gt;} | Assignment / declaration | Sets or initializes state with {items.length ? items.map((m, i) =&gt; &lt;li key={i}&gt;{m}&lt;/li&gt;) : &lt;li className="muted"&gt;No issues reported.&lt;/li&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 258 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 259 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 260 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | /** This robot's recent tasks (newest first); select one to see its plan. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 264 | export function TaskHistoryPanel({ tasks, selected, onSelect }: { tasks: TaskList \| null; selected: string \| null; onSelect: (id: string) =&gt; void }) { | Type, namespace or function declaration | Introduces export function TaskHistoryPanel({ tasks, selected, onSelect }: { tasks: TaskList \| null; selected: string \| null; onSelect: (id: string) =&gt; voi…. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 265 | const list = tasks?.tasks ?? []; | Assignment / declaration | Sets or initializes state with const list = tasks?.tasks ?? [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 266 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 267 | &lt;Panel title="Recent Tasks" className="ai-history"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Recent Tasks" className="ai-history"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 268 | {list.length === 0 ? ( | Statement / continuation | Contributes {list.length === 0 ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | &lt;p className="muted aiempty"&gt;No tasks for this robot yet.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted aiempty"&gt;No tasks for this robot yet.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 270 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 271 | &lt;ul className="aihistory"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="aihistory"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 272 | {list.map((t) =&gt; ( | Call, signature or argument list | Uses list.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | list.map |
| 273 | &lt;li key={t.task_id}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={t.task_id}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 274 | &lt;button type="button" className={`aihistory__item ${selected === t.task_id ? "aihistory__item--on" : ""}`} onClick={() =&gt; onSelect(t.task_id)}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className={`aihistory__item ${selected === t.task_id ? "aihistory__item--on" : ""}`} onClick={() =&gt; onSelect(t.task_id)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 275 | &lt;span className="mono muted"&gt;{clock(t.created_at)}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mono muted"&gt;{clock(t.created_at)}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 276 | &lt;span className="aihistory__intent"&gt;{t.intent}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="aihistory__intent"&gt;{t.intent}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 277 | &lt;StatusDot state={null} tone={STATUS_TONE[t.status]} label={t.status} /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={null} tone={STATUS_TONE[t.status]} label={t.status} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 278 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 279 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 280 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 282 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 284 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | /** The robot's own AI conversation (read-only), when its integration publishes one. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 288 | export function ConversationPanel({ conversation }: { conversation: RobotAiView["conversation"] }) { | Type, namespace or function declaration | Introduces export function ConversationPanel({ conversation }: { conversation: RobotAiView["conversation"] }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 289 | const state: AiState \| null = conversation.snapshot; | Assignment / declaration | Sets or initializes state with const state: AiState \| null = conversation.snapshot;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 290 | const entries = state?.entries ?? []; | Assignment / declaration | Sets or initializes state with const entries = state?.entries ?? [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 291 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 292 | &lt;Panel title="Robot AI Conversation" className="ai-chat"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Robot AI Conversation" className="ai-chat"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 293 | {!state ? ( | Statement / continuation | Contributes {!state ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | &lt;p className="muted aichat__empty"&gt;{conversation.missing ?? "Reading…"}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted aichat__empty"&gt;{conversation.missing ?? "Reading…"}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 295 | ) : entries.length === 0 ? ( | Statement / continuation | Contributes ) : entries.length === 0 ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | &lt;p className="muted aichat__empty"&gt;No conversation yet. Entries appear when the robot&apos;s AI chat publishes {state.subtitle_topic}.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted aichat__empty"&gt;No conversation yet. Entries appear when the robot&apos;s AI chat publishes {state.subtitle_topic}.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 297 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 298 | &lt;ol className="aichat"&gt; | Assignment / declaration | Sets or initializes state with &lt;ol className="aichat"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 299 | {[...entries].reverse().map((e) =&gt; ( | Call, signature or argument list | Uses .reverse in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .reverse |
| 300 | &lt;li key={e.seq} className={e.from_robot ? "aichat__robot" : "aichat__user"}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={e.seq} className={e.from_robot ? "aichat__robot" : "aichat__user"}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 301 | &lt;Icon name={e.from_robot ? "robot" : "posture"} size={18} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name={e.from_robot ? "robot" : "posture"} size={18} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 302 | &lt;div&gt; | JSX or markup | Contributes &lt;div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 303 | &lt;div className="aichat__head"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="aichat__head"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 304 | &lt;strong&gt;{e.from_robot ? "Robot" : "User"}&lt;/strong&gt; | JSX or markup | Contributes &lt;strong&gt;{e.from_robot ? "Robot" : "User"}&lt;/strong&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 305 | &lt;span className="mono muted"&gt;{clock(e.last_wall_ms)}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mono muted"&gt;{clock(e.last_wall_ms)}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 306 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 307 | &lt;p&gt; | JSX or markup | Contributes &lt;p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 308 | “{e.text}”{!e.definite && &lt;span className="muted"&gt; …&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with “{e.text}”{!e.definite && &lt;span className="muted"&gt; …&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 309 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 310 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 311 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 312 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | &lt;/ol&gt; | JSX or markup | Contributes &lt;/ol&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 314 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 316 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-eb3aac06eda340"></a>

#### 10.475 Booster_T2/dashboard/frontend/src/components/faces/PersonCard.tsx

- Package and format — · tsx · browser / Node.js build. 112 lines.
- Role PersonCard — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { useEffect, useState, type FormEvent } from "react";
    2  import type { FacesView } from "@/hooks/useFaces";
    3  import type { KnownPerson } from "@/types/faces";
    4  import { formatAge } from "@/utils/format";
    5  
    6  /** Face samples shown per person (the newest are kept in view). */
    7  const SHOWN_SAMPLES = 8;
    8  
    9  /**
   10   * One known person: their face samples, an editable name, merge into another
   11   * person, delete. A sample that is someone else can be deleted on its own.
   12   */
   13  export function PersonCard({ person, others, faces, now }: { person: KnownPerson; others: KnownPerson[]; faces: FacesView; now: number }) {
   14    const [name, setName] = useState(person.name);
   15    const [into, setInto] = useState("");
   16    const [confirming, setConfirming] = useState(false);
   17    // A rename elsewhere (or the save itself) replaces the text; typing is never overwritten by a re-read.
   18    useEffect(() => setName(person.name), [person.name]);
   19  
   20    const busy = faces.busy !== null;
   21    const trimmed = name.trim().replace(/\s+/g, " ");
   22    const changed = trimmed !== "" && trimmed !== person.name;
   23    const cover = person.samples[0];
   24  
   25    const save = (e: FormEvent) => {
   26      e.preventDefault();
   27      if (changed) void faces.rename(person.id, trimmed);
   28    };
   29  
   30    return (
   31      <article className={`fperson ${person.auto ? "fperson--auto" : ""}`} aria-label={person.name}>
   32        <div className="fperson__top">
   33          <div className="fperson__cover">{cover ? <img src={cover.url} alt={`${person.name} face`} /> : null}</div>
   34          <div className="fperson__who">
   35            <form className="fperson__name" onSubmit={save}>
   36              <input
   37                value={name}
   38                maxLength={40}
   39                aria-label={`Name of ${person.name}`}
   40                onChange={(e) => setName(e.target.value)}
   41                onKeyDown={(e) => e.key === "Escape" && setName(person.name)}
   42              />
   43              <button type="submit" className="btn btn--primary" disabled={!changed || busy}>
   44                {faces.busy === `rename:${person.id}` ? "Saving…" : "Save"}
   45              </button>
   46            </form>
   47            {person.auto && <span className="fbadge">Unnamed</span>}
   48            <p className="fperson__meta">
   49              {`${person.samples.length} face samples · seen ${person.seen_count}×`}
   50              {person.last_seen !== null && ` · last seen ${formatAge(now - person.last_seen)} ago`}
   51            </p>
   52          </div>
   53        </div>
   54  
   55        <ul className="fperson__samples" aria-label={`Face samples of ${person.name}`}>
   56          {person.samples.slice(-SHOWN_SAMPLES).map((s) => (
   57            <li key={s.id} title={s.source === "photo" ? "Imported photo" : "Saved from the camera"}>
   58              <img src={s.url} alt="" loading="lazy" />
   59              <button
   60                type="button"
   61                className="fperson__sample-delete"
   62                aria-label={`Delete face sample ${s.id} of ${person.name}`}
   63                title="Not this person: delete this sample"
   64                disabled={busy}
   65                onClick={() => void faces.deleteSample(s.id)}
   66              >
   67                ×
   68              </button>
   69            </li>
   70          ))}
   71          {person.samples.length > SHOWN_SAMPLES && <li className="fperson__more">{`+${person.samples.length - SHOWN_SAMPLES}`}</li>}
   72        </ul>
   73  
   74        <div className="fperson__actions">
   75          {confirming ? (
   76            <>
   77              <span className="fperson__confirm">{`Delete ${person.name} and ${person.samples.length} samples?`}</span>
   78              <button type="button" className="btn btn--danger" disabled={busy} onClick={() => void faces.deletePerson(person.id)}>
   79                Delete
   80              </button>
   81              <button type="button" className="btn" onClick={() => setConfirming(false)}>
   82                Cancel
   83              </button>
   84            </>
   85          ) : (
   86            <>
   87              <select value={into} aria-label={`Merge ${person.name} into`} disabled={busy || others.length === 0} onChange={(e) => setInto(e.target.value)}>
   88                <option value="">Same person as…</option>
   89                {others.map((o) => (
   90                  <option key={o.id} value={o.id}>
   91                    {o.name}
   92                  </option>
   93                ))}
   94              </select>
   95              <button
   96                type="button"
   97                className="btn"
   98                disabled={busy || into === ""}
   99                title="Move every sample of this person to the chosen person"
  100                onClick={() => void faces.merge(person.id, Number(into)).then((ok) => ok && setInto(""))}
  101              >
  102                Merge
  103              </button>
  104              <button type="button" className="btn fperson__delete" disabled={busy} onClick={() => setConfirming(true)}>
  105                Delete
  106              </button>
  107            </>
  108          )}
  109        </div>
  110      </article>
  111    );
  112  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { useEffect, useState, type FormEvent } from "react"; | Statement / continuation | Contributes import { useEffect, useState, type FormEvent } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import type { FacesView } from "@/hooks/useFaces"; | Statement / continuation | Contributes import type { FacesView } from "@/hooks/useFaces"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import type { KnownPerson } from "@/types/faces"; | Statement / continuation | Contributes import type { KnownPerson } from "@/types/faces"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { formatAge } from "@/utils/format"; | Statement / continuation | Contributes import { formatAge } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | /** Face samples shown per person (the newest are kept in view). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | const SHOWN_SAMPLES = 8; | Assignment / declaration | Sets or initializes state with const SHOWN_SAMPLES = 8;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | * One known person: their face samples, an editable name, merge into another | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * person, delete. A sample that is someone else can be deleted on its own. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | export function PersonCard({ person, others, faces, now }: { person: KnownPerson; others: KnownPerson[]; faces: FacesView; now: number }) { | Type, namespace or function declaration | Introduces export function PersonCard({ person, others, faces, now }: { person: KnownPerson; others: KnownPerson[]; faces: FacesView; now: number }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | const [name, setName] = useState(person.name); | Assignment / declaration | Sets or initializes state with const [name, setName] = useState(person.name);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | const [into, setInto] = useState(""); | Assignment / declaration | Sets or initializes state with const [into, setInto] = useState("");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | const [confirming, setConfirming] = useState(false); | Assignment / declaration | Sets or initializes state with const [confirming, setConfirming] = useState(false);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | // A rename elsewhere (or the save itself) replaces the text; typing is never overwritten by a re-read. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | useEffect(() =&gt; setName(person.name), [person.name]); | Call, signature or argument list | Uses useEffect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useEffect |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | const busy = faces.busy !== null; | Assignment / declaration | Sets or initializes state with const busy = faces.busy !== null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | const trimmed = name.trim().replace(/\\s+/g, " "); | Assignment / declaration | Sets or initializes state with const trimmed = name.trim().replace(/\\s+/g, " ");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | const changed = trimmed !== "" && trimmed !== person.name; | Assignment / declaration | Sets or initializes state with const changed = trimmed !== "" && trimmed !== person.name;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | const cover = person.samples[0]; | Assignment / declaration | Sets or initializes state with const cover = person.samples[0];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | const save = (e: FormEvent) =&gt; { | Assignment / declaration | Sets or initializes state with const save = (e: FormEvent) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | e.preventDefault(); | Call, signature or argument list | Uses e.preventDefault in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | e.preventDefault |
| 27 | if (changed) void faces.rename(person.id, trimmed); | Branch, loop or handler | Controls the following block with if (changed) void faces.rename(person.id, trimmed);. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | &lt;article className={`fperson ${person.auto ? "fperson--auto" : ""}`} aria-label={person.name}&gt; | Assignment / declaration | Sets or initializes state with &lt;article className={`fperson ${person.auto ? "fperson--auto" : ""}`} aria-label={person.name}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | &lt;div className="fperson__top"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="fperson__top"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;div className="fperson__cover"&gt;{cover ? &lt;img src={cover.url} alt={`${person.name} face`} /&gt; : null}&lt;/div&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="fperson__cover"&gt;{cover ? &lt;img src={cover.url} alt={`${person.name} face`} /&gt; : null}&lt;/div&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;div className="fperson__who"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="fperson__who"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;form className="fperson__name" onSubmit={save}&gt; | Assignment / declaration | Sets or initializes state with &lt;form className="fperson__name" onSubmit={save}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;input | JSX or markup | Contributes &lt;input to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | value={name} | Assignment / declaration | Sets or initializes state with value={name}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | maxLength={40} | Assignment / declaration | Sets or initializes state with maxLength={40}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | aria-label={`Name of ${person.name}`} | Assignment / declaration | Sets or initializes state with aria-label={`Name of ${person.name}`}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | onChange={(e) =&gt; setName(e.target.value)} | Assignment / declaration | Sets or initializes state with onChange={(e) =&gt; setName(e.target.value)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | onKeyDown={(e) =&gt; e.key === "Escape" && setName(person.name)} | Assignment / declaration | Sets or initializes state with onKeyDown={(e) =&gt; e.key === "Escape" && setName(person.name)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | &lt;button type="submit" className="btn btn--primary" disabled={!changed \|\| busy}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="submit" className="btn btn--primary" disabled={!changed \|\| busy}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | {faces.busy === `rename:${person.id}` ? "Saving…" : "Save"} | Statement / continuation | Contributes {faces.busy === `rename:${person.id}` ? "Saving…" : "Save"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;/form&gt; | JSX or markup | Contributes &lt;/form&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | {person.auto && &lt;span className="fbadge"&gt;Unnamed&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {person.auto && &lt;span className="fbadge"&gt;Unnamed&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;p className="fperson__meta"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="fperson__meta"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | {`${person.samples.length} face samples · seen ${person.seen_count}×`} | Statement / continuation | Contributes {`${person.samples.length} face samples · seen ${person.seen_count}×`} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | {person.last_seen !== null && ` · last seen ${formatAge(now - person.last_seen)} ago`} | Call, signature or argument list | Uses formatAge in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatAge |
| 51 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | &lt;ul className="fperson__samples" aria-label={`Face samples of ${person.name}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="fperson__samples" aria-label={`Face samples of ${person.name}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | {person.samples.slice(-SHOWN_SAMPLES).map((s) =&gt; ( | Call, signature or argument list | Uses person.samples.slice in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | person.samples.slice |
| 57 | &lt;li key={s.id} title={s.source === "photo" ? "Imported photo" : "Saved from the camera"}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={s.id} title={s.source === "photo" ? "Imported photo" : "Saved from the camera"}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | &lt;img src={s.url} alt="" loading="lazy" /&gt; | Assignment / declaration | Sets or initializes state with &lt;img src={s.url} alt="" loading="lazy" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | type="button" | Assignment / declaration | Sets or initializes state with type="button". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | className="fperson__sample-delete" | Assignment / declaration | Sets or initializes state with className="fperson__sample-delete". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | aria-label={`Delete face sample ${s.id} of ${person.name}`} | Assignment / declaration | Sets or initializes state with aria-label={`Delete face sample ${s.id} of ${person.name}`}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | title="Not this person: delete this sample" | Assignment / declaration | Sets or initializes state with title="Not this person: delete this sample". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | disabled={busy} | Assignment / declaration | Sets or initializes state with disabled={busy}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | onClick={() =&gt; void faces.deleteSample(s.id)} | Assignment / declaration | Sets or initializes state with onClick={() =&gt; void faces.deleteSample(s.id)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | × | Statement / continuation | Contributes × to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | {person.samples.length &gt; SHOWN_SAMPLES && &lt;li className="fperson__more"&gt;{`+${person.samples.length - SHOWN_SAMPLES}`}&lt;/li&gt;} | Assignment / declaration | Sets or initializes state with {person.samples.length &gt; SHOWN_SAMPLES && &lt;li className="fperson__more"&gt;{`+${person.samples.length - SHOWN_SAMPLES}`}&lt;/li&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | &lt;div className="fperson__actions"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="fperson__actions"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 | {confirming ? ( | Statement / continuation | Contributes {confirming ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;span className="fperson__confirm"&gt;{`Delete ${person.name} and ${person.samples.length} samples?`}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="fperson__confirm"&gt;{`Delete ${person.name} and ${person.samples.length} samples?`}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | &lt;button type="button" className="btn btn--danger" disabled={busy} onClick={() =&gt; void faces.deletePerson(person.id)}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--danger" disabled={busy} onClick={() =&gt; void faces.deletePerson(person.id)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | Delete | Statement / continuation | Contributes Delete to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;button type="button" className="btn" onClick={() =&gt; setConfirming(false)}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn" onClick={() =&gt; setConfirming(false)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | Cancel | Statement / continuation | Contributes Cancel to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 86 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;select value={into} aria-label={`Merge ${person.name} into`} disabled={busy \|\| others.length === 0} onChange={(e) =&gt; setInto(e.target.value)}&gt; | Assignment / declaration | Sets or initializes state with &lt;select value={into} aria-label={`Merge ${person.name} into`} disabled={busy \|\| others.length === 0} onChange={(e) =&gt; setInto(e.target.value)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | &lt;option value=""&gt;Same person as…&lt;/option&gt; | Assignment / declaration | Sets or initializes state with &lt;option value=""&gt;Same person as…&lt;/option&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | {others.map((o) =&gt; ( | Call, signature or argument list | Uses others.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | others.map |
| 90 | &lt;option key={o.id} value={o.id}&gt; | Assignment / declaration | Sets or initializes state with &lt;option key={o.id} value={o.id}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | {o.name} | Statement / continuation | Contributes {o.name} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | &lt;/option&gt; | JSX or markup | Contributes &lt;/option&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | &lt;/select&gt; | JSX or markup | Contributes &lt;/select&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | type="button" | Assignment / declaration | Sets or initializes state with type="button". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | className="btn" | Assignment / declaration | Sets or initializes state with className="btn". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | disabled={busy \|\| into === ""} | Assignment / declaration | Sets or initializes state with disabled={busy \|\| into === ""}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | title="Move every sample of this person to the chosen person" | Assignment / declaration | Sets or initializes state with title="Move every sample of this person to the chosen person". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | onClick={() =&gt; void faces.merge(person.id, Number(into)).then((ok) =&gt; ok && setInto(""))} | Assignment / declaration | Sets or initializes state with onClick={() =&gt; void faces.merge(person.id, Number(into)).then((ok) =&gt; ok && setInto(""))}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | Merge | Statement / continuation | Contributes Merge to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;button type="button" className="btn fperson__delete" disabled={busy} onClick={() =&gt; setConfirming(true)}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn fperson__delete" disabled={busy} onClick={() =&gt; setConfirming(true)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | Delete | Statement / continuation | Contributes Delete to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;/article&gt; | JSX or markup | Contributes &lt;/article&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-17fbfb358df9a8"></a>

#### 10.476 Booster_T2/dashboard/frontend/src/components/logs/LogPanels.tsx

- Package and format — · tsx · browser / Node.js build. 229 lines.
- Role LogPanels — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { ReactNode } from "react";
    2  import { Panel } from "@/components/Panel";
    3  import { StatusBadge } from "@/components/StatusBadge";
    4  import { correlate, refreshLogs, setFilters } from "@/services/logsQuery";
    5  import { NO_FILTERS, useLogsStore, type LogFilters } from "@/stores/logsStore";
    6  import { useRobotStore } from "@/stores/robotStore";
    7  import type { LogCategory, LogEntry, NativeAudit, Severity } from "@/types/api";
    8  import { EMPTY } from "@/utils/format";
    9  import type { Tone } from "@/utils/status";
   10  
   11  const SEVERITIES: Severity[] = ["DEBUG", "INFO", "WARN", "ERROR", "CRITICAL"];
   12  const TONE: Record<Severity, Tone> = { DEBUG: "neutral", INFO: "info", WARN: "warn", ERROR: "error", CRITICAL: "error" };
   13  const CATEGORIES: LogCategory[] = [
   14    "backend", "runtime", "connection", "health", "teleop", "motion", "manipulation", "sensor", "safety",
   15    "perception", "navigation", "ai", "replay", "configuration", "audit",
   16  ];
   17  const time = (ms: number) => new Date(ms).toLocaleTimeString(undefined, { hour12: false });
   18  
   19  function TextFilter({ label, field, value }: { label: string; field: keyof LogFilters; value: string }) {
   20    return (
   21      <label className="logs__filter">
   22        <span>{label}</span>
   23        <input value={value} onChange={(e) => setFilters({ [field]: e.target.value } as Partial<LogFilters>)} aria-label={label} maxLength={96} />
   24      </label>
   25    );
   26  }
   27  
   28  /** Robot (all / each robot / global), level, category, subsystem, text and correlation ids. */
   29  export function LogFiltersPanel({ filters, paused }: { filters: LogFilters; paused: boolean }) {
   30    const robots = useRobotStore((s) => s.robots);
   31    return (
   32      <Panel
   33        title="Filters"
   34        className="lg-filters"
   35        meta={
   36          <>
   37            <button type="button" className="btn btn--sm" onClick={() => useLogsStore.setState({ paused: !paused })}>
   38              {paused ? "Resume" : "Pause"}
   39            </button>
   40            <button type="button" className="btn btn--sm" onClick={() => setFilters(NO_FILTERS)}>
   41              Clear filters
   42            </button>
   43          </>
   44        }
   45        bodyClassName="logs__filters"
   46      >
   47        <label className="logs__filter">
   48          <span>Robot</span>
   49          <select value={filters.robot} onChange={(e) => setFilters({ robot: e.target.value })} aria-label="Robot">
   50            <option value="">All</option>
   51            {robots.map((r) => (
   52              <option key={r.id} value={r.id}>
   53                {r.name}
   54              </option>
   55            ))}
   56            <option value="global">Global / backend</option>
   57          </select>
   58        </label>
   59        <label className="logs__filter">
   60          <span>Level</span>
   61          <select value={filters.minSeverity} onChange={(e) => setFilters({ minSeverity: e.target.value as Severity })} aria-label="Minimum level">
   62            {SEVERITIES.map((s) => (
   63              <option key={s} value={s}>
   64                {s}+
   65              </option>
   66            ))}
   67          </select>
   68        </label>
   69        <label className="logs__filter">
   70          <span>Category</span>
   71          <select value={filters.category} onChange={(e) => setFilters({ category: e.target.value as LogFilters["category"] })} aria-label="Category">
   72            <option value="">All</option>
   73            {CATEGORIES.map((c) => (
   74              <option key={c} value={c}>
   75                {c}
   76              </option>
   77            ))}
   78          </select>
   79        </label>
   80        <TextFilter label="Subsystem" field="subsystem" value={filters.subsystem} />
   81        <TextFilter label="Search" field="search" value={filters.search} />
   82        <TextFilter label="Request id" field="requestId" value={filters.requestId} />
   83        <TextFilter label="Task id" field="taskId" value={filters.taskId} />
   84        <TextFilter label="Session id" field="sessionId" value={filters.sessionId} />
   85      </Panel>
   86    );
   87  }
   88  
   89  /** Counts per level of the entries shown. */
   90  export function SeveritySummary({ entries }: { entries: LogEntry[] }) {
   91    return (
   92      <div className="logs__summary" aria-label="Severity summary">
   93        {SEVERITIES.map((s) => (
   94          <span key={s} className={`logs__count tone-${TONE[s]}`}>
   95            {s} <strong className="mono">{entries.filter((e) => e.severity === s).length}</strong>
   96          </span>
   97        ))}
   98      </div>
   99    );
  100  }
  101  
  102  const robotLabel = (e: LogEntry) => e.robot_id ?? "global";
  103  
  104  /** Newest first; messages are plain text (React escapes them; no markup is rendered). */
  105  export function LogTablePanel({ entries, selectedSeq, error }: { entries: LogEntry[]; selectedSeq: number | null; error: string | null }) {
  106    const rows = [...entries].reverse();
  107    return (
  108      <Panel title="Log" className="lg-table" meta={<button type="button" className="btn btn--sm" onClick={() => void refreshLogs()}>Refresh</button>}>
  109        <SeveritySummary entries={entries} />
  110        {error && <p className="inline-error tone-error">{error}</p>}
  111        {rows.length === 0 ? (
  112          <p className="muted logs__empty">No log entries match these filters.</p>
  113        ) : (
  114          <div className="table-wrap logs__wrap">
  115            <table className="data-table data-table--dense logs__table">
  116              <thead>
  117                <tr>
  118                  <th>Time</th>
  119                  <th>Level</th>
  120                  <th>Robot</th>
  121                  <th>Category</th>
  122                  <th>Subsystem</th>
  123                  <th>Message</th>
  124                </tr>
  125              </thead>
  126              <tbody>
  127                {rows.map((e) => (
  128                  <tr key={e.seq} className={selectedSeq === e.seq ? "logs__row--on" : undefined} onClick={() => useLogsStore.setState({ selectedSeq: e.seq })}>
  129                    <td className="mono">{time(e.timestamp)}</td>
  130                    <td className={`tone-${TONE[e.severity]}`}>{e.severity}</td>
  131                    <td className="mono">{robotLabel(e)}</td>
  132                    <td>{e.category ?? EMPTY}</td>
  133                    <td className="mono">{e.subsystem}</td>
  134                    <td className="logs__msg">{e.message}</td>
  135                  </tr>
  136                ))}
  137              </tbody>
  138            </table>
  139          </div>
  140        )}
  141      </Panel>
  142    );
  143  }
  144  
  145  function Rows({ rows }: { rows: [string, ReactNode][] }) {
  146    return (
  147      <dl className="mrows">
  148        {rows.map(([k, v]) => (
  149          <div key={k}>
  150            <dt>{k}</dt>
  151            <dd>{v}</dd>
  152          </div>
  153        ))}
  154      </dl>
  155    );
  156  }
  157  
  158  function Correlation({ kind, id }: { kind: "requestId" | "taskId" | "sessionId"; id: string | null | undefined }) {
  159    if (!id) return <>{EMPTY}</>;
  160    return (
  161      <button type="button" className="logs__link mono" onClick={() => correlate(kind, id)} title="Show every entry with this id">
  162        {id}
  163      </button>
  164    );
  165  }
  166  
  167  /** The selected entry: every field, details as text, and its correlation ids. */
  168  export function LogDetailPanel({ entry }: { entry: LogEntry | null }) {
  169    return (
  170      <Panel title="Entry Details" className="lg-detail">
  171        {!entry ? (
  172          <p className="muted logs__empty">Select an entry.</p>
  173        ) : (
  174          <>
  175            <Rows
  176              rows={[
  177                ["Sequence", <span key="q" className="mono">{entry.seq}</span>],
  178                ["Time", new Date(entry.timestamp).toISOString()],
  179                ["Level", <StatusBadge key="l" state={entry.severity} tone={TONE[entry.severity]} label={entry.severity} size="sm" />],
  180                ["Robot", entry.robot_id ?? "global (no robot)"],
  181                ["Category", entry.category ?? EMPTY],
  182                ["Code", entry.code ?? EMPTY],
  183                ["Execution mode", entry.execution_mode ?? EMPTY],
  184                ["Source", entry.source ?? "dashboard"],
  185                ["Request id", <Correlation key="r" kind="requestId" id={entry.request_id} />],
  186                ["Task id", <Correlation key="t" kind="taskId" id={entry.task_id} />],
  187                ["Session id", <Correlation key="s" kind="sessionId" id={entry.session_id} />],
  188              ]}
  189            />
  190            <p className="logs__message">{entry.message}</p>
  191            {entry.details && Object.keys(entry.details).length > 0 && <pre className="logs__details mono">{JSON.stringify(entry.details, null, 2)}</pre>}
  192          </>
  193        )}
  194      </Panel>
  195    );
  196  }
  197  
  198  /** The selected robot's own project audit (read-only), when it has one. */
  199  export function NativeAuditPanel({ audit, error, robot }: { audit: NativeAudit | null; error: string | null; robot: string }) {
  200    return (
  201      <Panel title="Robot Native Audit" className="lg-audit">
  202        {!robot || robot === "global" ? (
  203          <p className="muted logs__empty">Select a robot to see its own audit records (read-only).</p>
  204        ) : error ? (
  205          <p className="inline-error tone-error">{error}</p>
  206        ) : !audit ? (
  207          <p className="muted logs__empty">Reading…</p>
  208        ) : (
  209          <>
  210            <p className="muted logs__empty">
  211              {audit.detail}
  212              {audit.location && <span className="mono"> ({audit.location})</span>}
  213            </p>
  214            {audit.entries.length > 0 && (
  215              <ul className="logs__audit">
  216                {[...audit.entries].reverse().map((e) => (
  217                  <li key={e.seq}>
  218                    <span className="mono">{time(e.timestamp)}</span>
  219                    <span className={`tone-${TONE[e.severity]}`}>{e.severity}</span>
  220                    <span>{e.message}</span>
  221                  </li>
  222                ))}
  223              </ul>
  224            )}
  225          </>
  226        )}
  227      </Panel>
  228    );
  229  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { ReactNode } from "react"; | Statement / continuation | Contributes import type { ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Panel } from "@/components/Panel"; | Statement / continuation | Contributes import { Panel } from "@/components/Panel"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { StatusBadge } from "@/components/StatusBadge"; | Statement / continuation | Contributes import { StatusBadge } from "@/components/StatusBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { correlate, refreshLogs, setFilters } from "@/services/logsQuery"; | Statement / continuation | Contributes import { correlate, refreshLogs, setFilters } from "@/services/logsQuery"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import { NO_FILTERS, useLogsStore, type LogFilters } from "@/stores/logsStore"; | Statement / continuation | Contributes import { NO_FILTERS, useLogsStore, type LogFilters } from "@/stores/logsStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { LogCategory, LogEntry, NativeAudit, Severity } from "@/types/api"; | Statement / continuation | Contributes import type { LogCategory, LogEntry, NativeAudit, Severity } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { EMPTY } from "@/utils/format"; | Statement / continuation | Contributes import { EMPTY } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { Tone } from "@/utils/status"; | Statement / continuation | Contributes import type { Tone } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | const SEVERITIES: Severity[] = ["DEBUG", "INFO", "WARN", "ERROR", "CRITICAL"]; | Assignment / declaration | Sets or initializes state with const SEVERITIES: Severity[] = ["DEBUG", "INFO", "WARN", "ERROR", "CRITICAL"];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | const TONE: Record&lt;Severity, Tone&gt; = { DEBUG: "neutral", INFO: "info", WARN: "warn", ERROR: "error", CRITICAL: "error" }; | Assignment / declaration | Sets or initializes state with const TONE: Record&lt;Severity, Tone&gt; = { DEBUG: "neutral", INFO: "info", WARN: "warn", ERROR: "error", CRITICAL: "error" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | const CATEGORIES: LogCategory[] = [ | Assignment / declaration | Sets or initializes state with const CATEGORIES: LogCategory[] = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | "backend", "runtime", "connection", "health", "teleop", "motion", "manipulation", "sensor", "safety", | Statement / continuation | Contributes "backend", "runtime", "connection", "health", "teleop", "motion", "manipulation", "sensor", "safety", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | "perception", "navigation", "ai", "replay", "configuration", "audit", | Statement / continuation | Contributes "perception", "navigation", "ai", "replay", "configuration", "audit", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | const time = (ms: number) =&gt; new Date(ms).toLocaleTimeString(undefined, { hour12: false }); | Assignment / declaration | Sets or initializes state with const time = (ms: number) =&gt; new Date(ms).toLocaleTimeString(undefined, { hour12: false });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | function TextFilter({ label, field, value }: { label: string; field: keyof LogFilters; value: string }) { | Call, signature or argument list | Uses TextFilter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TextFilter |
| 20 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | &lt;label className="logs__filter"&gt; | Assignment / declaration | Sets or initializes state with &lt;label className="logs__filter"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | &lt;span&gt;{label}&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;{label}&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;input value={value} onChange={(e) =&gt; setFilters({ [field]: e.target.value } as Partial&lt;LogFilters&gt;)} aria-label={label} maxLength={96} /&gt; | Assignment / declaration | Sets or initializes state with &lt;input value={value} onChange={(e) =&gt; setFilters({ [field]: e.target.value } as Partial&lt;LogFilters&gt;)} aria-label={label} maxLength={96} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | /** Robot (all / each robot / global), level, category, subsystem, text and correlation ids. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | export function LogFiltersPanel({ filters, paused }: { filters: LogFilters; paused: boolean }) { | Type, namespace or function declaration | Introduces export function LogFiltersPanel({ filters, paused }: { filters: LogFilters; paused: boolean }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 30 | const robots = useRobotStore((s) =&gt; s.robots); | Assignment / declaration | Sets or initializes state with const robots = useRobotStore((s) =&gt; s.robots);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | &lt;Panel | JSX or markup | Contributes &lt;Panel to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | title="Filters" | Assignment / declaration | Sets or initializes state with title="Filters". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | className="lg-filters" | Assignment / declaration | Sets or initializes state with className="lg-filters". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | meta={ | Assignment / declaration | Sets or initializes state with meta={. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;button type="button" className="btn btn--sm" onClick={() =&gt; useLogsStore.setState({ paused: !paused })}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--sm" onClick={() =&gt; useLogsStore.setState({ paused: !paused })}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | {paused ? "Resume" : "Pause"} | Statement / continuation | Contributes {paused ? "Resume" : "Pause"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;button type="button" className="btn btn--sm" onClick={() =&gt; setFilters(NO_FILTERS)}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--sm" onClick={() =&gt; setFilters(NO_FILTERS)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | Clear filters | Statement / continuation | Contributes Clear filters to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | bodyClassName="logs__filters" | Assignment / declaration | Sets or initializes state with bodyClassName="logs__filters". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | &lt;label className="logs__filter"&gt; | Assignment / declaration | Sets or initializes state with &lt;label className="logs__filter"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;span&gt;Robot&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;Robot&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;select value={filters.robot} onChange={(e) =&gt; setFilters({ robot: e.target.value })} aria-label="Robot"&gt; | Assignment / declaration | Sets or initializes state with &lt;select value={filters.robot} onChange={(e) =&gt; setFilters({ robot: e.target.value })} aria-label="Robot"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | &lt;option value=""&gt;All&lt;/option&gt; | Assignment / declaration | Sets or initializes state with &lt;option value=""&gt;All&lt;/option&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | {robots.map((r) =&gt; ( | Call, signature or argument list | Uses robots.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robots.map |
| 52 | &lt;option key={r.id} value={r.id}&gt; | Assignment / declaration | Sets or initializes state with &lt;option key={r.id} value={r.id}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | {r.name} | Statement / continuation | Contributes {r.name} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | &lt;/option&gt; | JSX or markup | Contributes &lt;/option&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | &lt;option value="global"&gt;Global / backend&lt;/option&gt; | Assignment / declaration | Sets or initializes state with &lt;option value="global"&gt;Global / backend&lt;/option&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | &lt;/select&gt; | JSX or markup | Contributes &lt;/select&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;label className="logs__filter"&gt; | Assignment / declaration | Sets or initializes state with &lt;label className="logs__filter"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | &lt;span&gt;Level&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;Level&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;select value={filters.minSeverity} onChange={(e) =&gt; setFilters({ minSeverity: e.target.value as Severity })} aria-label="Minimum level"&gt; | Assignment / declaration | Sets or initializes state with &lt;select value={filters.minSeverity} onChange={(e) =&gt; setFilters({ minSeverity: e.target.value as Severity })} aria-label="Minimum level"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | {SEVERITIES.map((s) =&gt; ( | Call, signature or argument list | Uses SEVERITIES.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SEVERITIES.map |
| 63 | &lt;option key={s} value={s}&gt; | Assignment / declaration | Sets or initializes state with &lt;option key={s} value={s}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | {s}+ | Statement / continuation | Contributes {s}+ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;/option&gt; | JSX or markup | Contributes &lt;/option&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | &lt;/select&gt; | JSX or markup | Contributes &lt;/select&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;label className="logs__filter"&gt; | Assignment / declaration | Sets or initializes state with &lt;label className="logs__filter"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | &lt;span&gt;Category&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;Category&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;select value={filters.category} onChange={(e) =&gt; setFilters({ category: e.target.value as LogFilters["category"] })} aria-label="Category"&gt; | Assignment / declaration | Sets or initializes state with &lt;select value={filters.category} onChange={(e) =&gt; setFilters({ category: e.target.value as LogFilters["category"] })} aria-label="Category"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | &lt;option value=""&gt;All&lt;/option&gt; | Assignment / declaration | Sets or initializes state with &lt;option value=""&gt;All&lt;/option&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | {CATEGORIES.map((c) =&gt; ( | Call, signature or argument list | Uses CATEGORIES.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CATEGORIES.map |
| 74 | &lt;option key={c} value={c}&gt; | Assignment / declaration | Sets or initializes state with &lt;option key={c} value={c}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 | {c} | Statement / continuation | Contributes {c} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | &lt;/option&gt; | JSX or markup | Contributes &lt;/option&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | &lt;/select&gt; | JSX or markup | Contributes &lt;/select&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;TextFilter label="Subsystem" field="subsystem" value={filters.subsystem} /&gt; | Assignment / declaration | Sets or initializes state with &lt;TextFilter label="Subsystem" field="subsystem" value={filters.subsystem} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | &lt;TextFilter label="Search" field="search" value={filters.search} /&gt; | Assignment / declaration | Sets or initializes state with &lt;TextFilter label="Search" field="search" value={filters.search} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | &lt;TextFilter label="Request id" field="requestId" value={filters.requestId} /&gt; | Assignment / declaration | Sets or initializes state with &lt;TextFilter label="Request id" field="requestId" value={filters.requestId} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | &lt;TextFilter label="Task id" field="taskId" value={filters.taskId} /&gt; | Assignment / declaration | Sets or initializes state with &lt;TextFilter label="Task id" field="taskId" value={filters.taskId} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 | &lt;TextFilter label="Session id" field="sessionId" value={filters.sessionId} /&gt; | Assignment / declaration | Sets or initializes state with &lt;TextFilter label="Session id" field="sessionId" value={filters.sessionId} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | /** Counts per level of the entries shown. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | export function SeveritySummary({ entries }: { entries: LogEntry[] }) { | Type, namespace or function declaration | Introduces export function SeveritySummary({ entries }: { entries: LogEntry[] }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 91 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 92 | &lt;div className="logs__summary" aria-label="Severity summary"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="logs__summary" aria-label="Severity summary"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 | {SEVERITIES.map((s) =&gt; ( | Call, signature or argument list | Uses SEVERITIES.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SEVERITIES.map |
| 94 | &lt;span key={s} className={`logs__count tone-${TONE[s]}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;span key={s} className={`logs__count tone-${TONE[s]}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | {s} &lt;strong className="mono"&gt;{entries.filter((e) =&gt; e.severity === s).length}&lt;/strong&gt; | Assignment / declaration | Sets or initializes state with {s} &lt;strong className="mono"&gt;{entries.filter((e) =&gt; e.severity === s).length}&lt;/strong&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | const robotLabel = (e: LogEntry) =&gt; e.robot_id ?? "global"; | Assignment / declaration | Sets or initializes state with const robotLabel = (e: LogEntry) =&gt; e.robot_id ?? "global";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | /** Newest first; messages are plain text (React escapes them; no markup is rendered). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | export function LogTablePanel({ entries, selectedSeq, error }: { entries: LogEntry[]; selectedSeq: number \| null; error: string \| null }) { | Type, namespace or function declaration | Introduces export function LogTablePanel({ entries, selectedSeq, error }: { entries: LogEntry[]; selectedSeq: number \| null; error: string \| null }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 106 | const rows = [...entries].reverse(); | Assignment / declaration | Sets or initializes state with const rows = [...entries].reverse();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 | &lt;Panel title="Log" className="lg-table" meta={&lt;button type="button" className="btn btn--sm" onClick={() =&gt; void refreshLogs()}&gt;Refresh&lt;/button&gt;}&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Log" className="lg-table" meta={&lt;button type="button" className="btn btn--sm" onClick={() =&gt; void refreshLogs()}&gt;Refresh&lt;/button&gt;}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | &lt;SeveritySummary entries={entries} /&gt; | Assignment / declaration | Sets or initializes state with &lt;SeveritySummary entries={entries} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 | {error && &lt;p className="inline-error tone-error"&gt;{error}&lt;/p&gt;} | Assignment / declaration | Sets or initializes state with {error && &lt;p className="inline-error tone-error"&gt;{error}&lt;/p&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 | {rows.length === 0 ? ( | Statement / continuation | Contributes {rows.length === 0 ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | &lt;p className="muted logs__empty"&gt;No log entries match these filters.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted logs__empty"&gt;No log entries match these filters.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 113 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 114 | &lt;div className="table-wrap logs__wrap"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="table-wrap logs__wrap"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | &lt;table className="data-table data-table--dense logs__table"&gt; | Assignment / declaration | Sets or initializes state with &lt;table className="data-table data-table--dense logs__table"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 | &lt;thead&gt; | JSX or markup | Contributes &lt;thead&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;tr&gt; | JSX or markup | Contributes &lt;tr&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;th&gt;Time&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Time&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;th&gt;Level&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Level&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;th&gt;Robot&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Robot&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;th&gt;Category&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Category&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;th&gt;Subsystem&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Subsystem&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;th&gt;Message&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Message&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;/tr&gt; | JSX or markup | Contributes &lt;/tr&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;/thead&gt; | JSX or markup | Contributes &lt;/thead&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;tbody&gt; | JSX or markup | Contributes &lt;tbody&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | {rows.map((e) =&gt; ( | Call, signature or argument list | Uses rows.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rows.map |
| 128 | &lt;tr key={e.seq} className={selectedSeq === e.seq ? "logs__row--on" : undefined} onClick={() =&gt; useLogsStore.setState({ selectedSeq: e.seq })}&gt; | Assignment / declaration | Sets or initializes state with &lt;tr key={e.seq} className={selectedSeq === e.seq ? "logs__row--on" : undefined} onClick={() =&gt; useLogsStore.setState({ selectedSeq: e.seq })}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 | &lt;td className="mono"&gt;{time(e.timestamp)}&lt;/td&gt; | Assignment / declaration | Sets or initializes state with &lt;td className="mono"&gt;{time(e.timestamp)}&lt;/td&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 130 | &lt;td className={`tone-${TONE[e.severity]}`}&gt;{e.severity}&lt;/td&gt; | Assignment / declaration | Sets or initializes state with &lt;td className={`tone-${TONE[e.severity]}`}&gt;{e.severity}&lt;/td&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 131 | &lt;td className="mono"&gt;{robotLabel(e)}&lt;/td&gt; | Assignment / declaration | Sets or initializes state with &lt;td className="mono"&gt;{robotLabel(e)}&lt;/td&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 132 | &lt;td&gt;{e.category ?? EMPTY}&lt;/td&gt; | JSX or markup | Contributes &lt;td&gt;{e.category ?? EMPTY}&lt;/td&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;td className="mono"&gt;{e.subsystem}&lt;/td&gt; | Assignment / declaration | Sets or initializes state with &lt;td className="mono"&gt;{e.subsystem}&lt;/td&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | &lt;td className="logs__msg"&gt;{e.message}&lt;/td&gt; | Assignment / declaration | Sets or initializes state with &lt;td className="logs__msg"&gt;{e.message}&lt;/td&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 135 | &lt;/tr&gt; | JSX or markup | Contributes &lt;/tr&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | &lt;/tbody&gt; | JSX or markup | Contributes &lt;/tbody&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;/table&gt; | JSX or markup | Contributes &lt;/table&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | function Rows({ rows }: { rows: [string, ReactNode][] }) { | Call, signature or argument list | Uses Rows in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Rows |
| 146 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 147 | &lt;dl className="mrows"&gt; | Assignment / declaration | Sets or initializes state with &lt;dl className="mrows"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 | {rows.map(([k, v]) =&gt; ( | Call, signature or argument list | Uses rows.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rows.map |
| 149 | &lt;div key={k}&gt; | Assignment / declaration | Sets or initializes state with &lt;div key={k}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 150 | &lt;dt&gt;{k}&lt;/dt&gt; | JSX or markup | Contributes &lt;dt&gt;{k}&lt;/dt&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;dd&gt;{v}&lt;/dd&gt; | JSX or markup | Contributes &lt;dd&gt;{v}&lt;/dd&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | &lt;/dl&gt; | JSX or markup | Contributes &lt;/dl&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | function Correlation({ kind, id }: { kind: "requestId" \| "taskId" \| "sessionId"; id: string \| null \| undefined }) { | Call, signature or argument list | Uses Correlation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Correlation |
| 159 | if (!id) return &lt;&gt;{EMPTY}&lt;/&gt;; | Branch, loop or handler | Controls the following block with if (!id) return &lt;&gt;{EMPTY}&lt;/&gt;;. | Can change which calls and state updates execute. | Enclosing implementation |
| 160 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 161 | &lt;button type="button" className="logs__link mono" onClick={() =&gt; correlate(kind, id)} title="Show every entry with this id"&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="logs__link mono" onClick={() =&gt; correlate(kind, id)} title="Show every entry with this id"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 162 | {id} | Statement / continuation | Contributes {id} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | /** The selected entry: every field, details as text, and its correlation ids. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 168 | export function LogDetailPanel({ entry }: { entry: LogEntry \| null }) { | Type, namespace or function declaration | Introduces export function LogDetailPanel({ entry }: { entry: LogEntry \| null }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 169 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 170 | &lt;Panel title="Entry Details" className="lg-detail"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Entry Details" className="lg-detail"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 | {!entry ? ( | Statement / continuation | Contributes {!entry ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | &lt;p className="muted logs__empty"&gt;Select an entry.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted logs__empty"&gt;Select an entry.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 173 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 174 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | &lt;Rows | JSX or markup | Contributes &lt;Rows to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 | rows={[ | Assignment / declaration | Sets or initializes state with rows={[. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 177 | ["Sequence", &lt;span key="q" className="mono"&gt;{entry.seq}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Sequence", &lt;span key="q" className="mono"&gt;{entry.seq}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 178 | ["Time", new Date(entry.timestamp).toISOString()], | Call, signature or argument list | Uses Date in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Date |
| 179 | ["Level", &lt;StatusBadge key="l" state={entry.severity} tone={TONE[entry.severity]} label={entry.severity} size="sm" /&gt;], | Assignment / declaration | Sets or initializes state with ["Level", &lt;StatusBadge key="l" state={entry.severity} tone={TONE[entry.severity]} label={entry.severity} size="sm" /&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 180 | ["Robot", entry.robot_id ?? "global (no robot)"], | Call, signature or argument list | Uses global in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | global |
| 181 | ["Category", entry.category ?? EMPTY], | Statement / continuation | Contributes ["Category", entry.category ?? EMPTY], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | ["Code", entry.code ?? EMPTY], | Statement / continuation | Contributes ["Code", entry.code ?? EMPTY], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | ["Execution mode", entry.execution_mode ?? EMPTY], | Statement / continuation | Contributes ["Execution mode", entry.execution_mode ?? EMPTY], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | ["Source", entry.source ?? "dashboard"], | Statement / continuation | Contributes ["Source", entry.source ?? "dashboard"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | ["Request id", &lt;Correlation key="r" kind="requestId" id={entry.request_id} /&gt;], | Assignment / declaration | Sets or initializes state with ["Request id", &lt;Correlation key="r" kind="requestId" id={entry.request_id} /&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 186 | ["Task id", &lt;Correlation key="t" kind="taskId" id={entry.task_id} /&gt;], | Assignment / declaration | Sets or initializes state with ["Task id", &lt;Correlation key="t" kind="taskId" id={entry.task_id} /&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 187 | ["Session id", &lt;Correlation key="s" kind="sessionId" id={entry.session_id} /&gt;], | Assignment / declaration | Sets or initializes state with ["Session id", &lt;Correlation key="s" kind="sessionId" id={entry.session_id} /&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 188 | ]} | Statement / continuation | Contributes ]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | &lt;p className="logs__message"&gt;{entry.message}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="logs__message"&gt;{entry.message}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 191 | {entry.details && Object.keys(entry.details).length &gt; 0 && &lt;pre className="logs__details mono"&gt;{JSON.stringify(entry.details, null, 2)}&lt;/pre&gt;} | Assignment / declaration | Sets or initializes state with {entry.details && Object.keys(entry.details).length &gt; 0 && &lt;pre className="logs__details mono"&gt;{JSON.stringify(entry.details, null, 2)}&lt;/pre&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 192 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | /** The selected robot's own project audit (read-only), when it has one. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | export function NativeAuditPanel({ audit, error, robot }: { audit: NativeAudit \| null; error: string \| null; robot: string }) { | Type, namespace or function declaration | Introduces export function NativeAuditPanel({ audit, error, robot }: { audit: NativeAudit \| null; error: string \| null; robot: string }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 200 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 201 | &lt;Panel title="Robot Native Audit" className="lg-audit"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Robot Native Audit" className="lg-audit"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 | {!robot \|\| robot === "global" ? ( | Statement / continuation | Contributes {!robot \|\| robot === "global" ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | &lt;p className="muted logs__empty"&gt;Select a robot to see its own audit records (read-only).&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted logs__empty"&gt;Select a robot to see its own audit records (read-only).&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 204 | ) : error ? ( | Statement / continuation | Contributes ) : error ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | &lt;p className="inline-error tone-error"&gt;{error}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="inline-error tone-error"&gt;{error}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 206 | ) : !audit ? ( | Statement / continuation | Contributes ) : !audit ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | &lt;p className="muted logs__empty"&gt;Reading…&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted logs__empty"&gt;Reading…&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 208 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 209 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 | &lt;p className="muted logs__empty"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted logs__empty"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 211 | {audit.detail} | Statement / continuation | Contributes {audit.detail} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | {audit.location && &lt;span className="mono"&gt; ({audit.location})&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {audit.location && &lt;span className="mono"&gt; ({audit.location})&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 213 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 214 | {audit.entries.length &gt; 0 && ( | Statement / continuation | Contributes {audit.entries.length &gt; 0 && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | &lt;ul className="logs__audit"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="logs__audit"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 216 | {[...audit.entries].reverse().map((e) =&gt; ( | Call, signature or argument list | Uses .reverse in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .reverse |
| 217 | &lt;li key={e.seq}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={e.seq}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 218 | &lt;span className="mono"&gt;{time(e.timestamp)}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mono"&gt;{time(e.timestamp)}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 219 | &lt;span className={`tone-${TONE[e.severity]}`}&gt;{e.severity}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={`tone-${TONE[e.severity]}`}&gt;{e.severity}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 220 | &lt;span&gt;{e.message}&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;{e.message}&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 226 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 228 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a907736fe52ed3"></a>

#### 10.477 Booster_T2/dashboard/frontend/src/components/manipulation/ManipPanels.tsx

- Package and format — · tsx · browser / Node.js build. 330 lines.
- Role ManipPanels — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { useRef, useState, type ReactNode } from "react";
    2  import { Panel } from "@/components/Panel";
    3  import { StatusBadge } from "@/components/StatusBadge";
    4  import { StatusDot } from "@/components/StatusDot";
    5  import type { RobotManipulationView } from "@/hooks/useRobotManipulation";
    6  import { api } from "@/services/apiClient";
    7  import { isManipulationMode, sendManipulation, type ManipulationMode, type ManipulationTarget } from "@/services/robotManipulation";
    8  import { newRequestId } from "@/services/robotMotions";
    9  import { useRobotStore } from "@/stores/robotStore";
   10  import type { ArmValues, Effector, HandValues, ManipulationAction, ManipulationSection, ManipulationSnapshot } from "@/types/manipulation";
   11  import type { MotionMode, MotionRequestRecord } from "@/types/motions";
   12  import { EMPTY, fixed } from "@/utils/format";
   13  import { motionStateView } from "@/utils/motionView";
   14  
   15  const CAPABILITY_TONE = { available: "ok", test_later: "info", integration_pending: "neutral", unavailable: "neutral", unsupported: "neutral" } as const;
   16  const CAPABILITY_LABEL = {
   17    available: "AVAILABLE",
   18    test_later: "TEST LATER",
   19    integration_pending: "INTEGRATION PENDING",
   20    unavailable: "UNAVAILABLE",
   21    unsupported: "UNSUPPORTED",
   22  } as const;
   23  const MODE_LABEL: Record<MotionMode, string> = { dry_run: "Dry run", simulate: "Simulate", physical: "Physical" };
   24  const MODE_NOTE: Record<MotionMode, string> = {
   25    dry_run: "Validated by the robot's path only: nothing is sent to the robot",
   26    simulate: "Run by the robot's action authority in simulation: nothing reaches the robot",
   27    physical: "Physical execution is disabled by policy",
   28  };
   29  const EFFECTOR_LABEL: Record<Effector, string> = { arm: "Arm", gripper: "Gripper", dexterous_hand: "Dexterous hand", hand: "Hand" };
   30  
   31  function Rows({ rows }: { rows: [string, ReactNode][] }) {
   32    return (
   33      <dl className="mrows">
   34        {rows.map(([k, v]) => (
   35          <div key={k}>
   36            <dt>{k}</dt>
   37            <dd>{v}</dd>
   38          </div>
   39        ))}
   40      </dl>
   41    );
   42  }
   43  
   44  function SectionDot({ view, section }: { view: RobotManipulationView; section: ManipulationSection<unknown> }) {
   45    const h = view.health(section);
   46    return <StatusDot state={null} tone={h.tone} label={h.label} title={h.detail} />;
   47  }
   48  
   49  /** Whether the dashboard can request this robot's manipulation, and why (never inferred from it having arms). */
   50  export function ManipulationAvailabilityPanel({ snapshot }: { snapshot: ManipulationSnapshot }) {
   51    return (
   52      <Panel
   53        title="Manipulation Availability"
   54        className="mp-avail"
   55        meta={
   56          <>
   57            <StatusBadge state={snapshot.capability} tone={CAPABILITY_TONE[snapshot.capability]} label={CAPABILITY_LABEL[snapshot.capability]} size="sm" />
   58            {snapshot.origin === "MOCK" && <StatusBadge state="MOCK" label="MOCK DATA" size="sm" />}
   59          </>
   60        }
   61      >
   62        <p className="muted mavail__reason">{snapshot.reason}</p>
   63        <Rows
   64          rows={[
   65            ["Requests", snapshot.commands.supported ? `offered: ${snapshot.commands.modes.map((m) => MODE_LABEL[m]).join(", ")}` : "not offered"],
   66            ["Actions", snapshot.actions.length ? `${snapshot.actions.filter((a) => a.modes.length).length} of ${snapshot.actions.length} requestable` : "none"],
   67          ]}
   68        />
   69      </Panel>
   70    );
   71  }
   72  
   73  /** The request mode: only modes the robot's actions offer; physical stays with the Stage 22 policy. */
   74  export function ExecutionModePanel({ snapshot, mode, onMode }: { snapshot: ManipulationSnapshot; mode: ManipulationMode | null; onMode: (m: ManipulationMode) => void }) {
   75    const offered = snapshot.commands.supported ? snapshot.commands.modes.filter(isManipulationMode) : [];
   76    return (
   77      <Panel title="Execution Mode" className="mp-mode">
   78        {offered.length ? (
   79          <div className="segs" role="group" aria-label="Request mode">
   80            {offered.map((m) => (
   81              <button key={m} type="button" className={`seg ${mode === m ? "seg--on" : ""}`} aria-pressed={mode === m} onClick={() => onMode(m)} title={MODE_NOTE[m]}>
   82                {MODE_LABEL[m]}
   83              </button>
   84            ))}
   85          </div>
   86        ) : (
   87          <p className="muted">No manipulation requests for this robot: {snapshot.commands.detail}</p>
   88        )}
   89        <p className="muted mmode__note">{mode ? MODE_NOTE[mode] : EMPTY}</p>
   90        <p className="muted mmode__note">Physical: not offered. {snapshot.execution?.physical_execution ? "" : MODE_NOTE.physical}.</p>
   91      </Panel>
   92    );
   93  }
   94  
   95  function ArmBlock({ section, view }: { section: ManipulationSection<ArmValues>; view: RobotManipulationView }) {
   96    const live = view.health(section);
   97    return (
   98      <div className="marm">
   99        <div className="marm__head">
  100          <h3>{section.label}</h3>
  101          <SectionDot view={view} section={section} />
  102        </div>
  103        {section.values ? (
  104          <dl className="mrows mrows--tight">
  105            {section.values.joints.map((j) => (
  106              <div key={j.name} title={j.name}>
  107                <dt>{j.name}</dt>
  108                <dd className="mono">{j.position !== null && live.state !== "NO_DATA" ? `${fixed(j.position)} rad` : EMPTY}</dd>
  109              </div>
  110            ))}
  111            {section.values.joints.length === 0 && <p className="muted mempty">No joints reported.</p>}
  112          </dl>
  113        ) : (
  114          <p className="muted mempty">{live.detail}</p>
  115        )}
  116      </div>
  117    );
  118  }
  119  
  120  function HandRow({ section, view }: { section: ManipulationSection<HandValues>; view: RobotManipulationView }) {
  121    const v = section.values;
  122    return (
  123      <li>
  124        <SectionDot view={view} section={section} />
  125        <span>
  126          {section.label}: {v ? `${EFFECTOR_LABEL[v.kind]}, closure ${v.closure === null ? EMPTY : fixed(v.closure)}${v.holding ? ", holding" : ""}` : view.health(section).detail}
  127        </span>
  128      </li>
  129    );
  130  }
  131  
  132  /** Arm and hand / gripper state as the robot reports it; any number of arms and joints, no values invented. */
  133  export function ArmHandPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {
  134    return (
  135      <Panel title="Arm & Hand State" className="mp-arms" bodyClassName="marms">
  136        {snapshot.arms.length ? (
  137          snapshot.arms.map((a) => <ArmBlock key={a.key} section={a} view={view} />)
  138        ) : (
  139          <p className="muted mempty">No arm state: {snapshot.arms_reason}</p>
  140        )}
  141        <ul className="safety__issues mhands">
  142          {snapshot.hands.length ? (
  143            snapshot.hands.map((h) => <HandRow key={h.key} section={h} view={view} />)
  144          ) : (
  145            <li className="muted">No hand / gripper state: {snapshot.hands_reason}</li>
  146          )}
  147          <li>
  148            <SectionDot view={view} section={snapshot.activity} />
  149            <span>
  150              {snapshot.activity.label}: {snapshot.activity.values ? snapshot.activity.values.action ?? "idle" : view.health(snapshot.activity).detail}
  151            </span>
  152          </li>
  153        </ul>
  154      </Panel>
  155    );
  156  }
  157  
  158  /**
  159   * The robot's own high-level manipulation actions (from its adapter). A
  160   * control exists only for an action the robot offers in the selected mode;
  161   * requests name the robot explicitly and a result for a robot that is no
  162   * longer shown is dropped.
  163   */
  164  export function ActionsPanel({
  165    snapshot,
  166    mode,
  167    onResult,
  168  }: {
  169    snapshot: ManipulationSnapshot;
  170    mode: ManipulationMode | null;
  171    onResult: (r: MotionRequestRecord | null, error: string | null) => void;
  172  }) {
  173    const robotId = useRobotStore((s) => s.active?.id ?? null);
  174    const current = useRef(robotId);
  175    current.current = robotId;
  176    const [pending, setPending] = useState<string | null>(null);
  177    const [closure, setClosure] = useState(0.5);
  178    const commandRobot = snapshot.robot_id;
  179  
  180    const target = (): ManipulationTarget | null =>
  181      robotId && robotId === commandRobot ? { client: api.manipulation(commandRobot), isCurrent: () => current.current === commandRobot } : null;
  182    const send = (a: ManipulationAction) => {
  183      const t = target();
  184      if (!t || !mode) return;
  185      void sendManipulation(
  186        t,
  187        { result: (r) => onResult(r, null), error: (e) => e && onResult(null, e), pending: setPending },
  188        a.id,
  189        mode,
  190        a.param === "closure" ? closure : undefined,
  191        newRequestId(),
  192      );
  193    };
  194    const groups = (["gripper", "dexterous_hand", "hand", "arm"] as const)
  195      .map((e) => ({ effector: e, actions: snapshot.actions.filter((a) => a.effector === e) }))
  196      .filter((g) => g.actions.length);
  197    const canRequest = (a: ManipulationAction) => snapshot.commands.supported && mode !== null && a.modes.includes(mode);
  198  
  199    return (
  200      <Panel title="High-Level Actions" className="mp-actions" bodyClassName="mactions">
  201        {groups.length === 0 && <p className="muted mempty">No manipulation actions: {snapshot.actions_reason}</p>}
  202        {groups.map((g) => (
  203          <section key={g.effector} className="mactions__group">
  204            <h3 className="mform__label">{EFFECTOR_LABEL[g.effector]}</h3>
  205            <ul className="mactions__list">
  206              {g.actions.map((a) => (
  207                <li key={a.id} className="mactions__item">
  208                  <span className="mactions__label" title={a.description}>
  209                    {a.label}
  210                  </span>
  211                  {canRequest(a) ? (
  212                    <button type="button" className="mbtn mbtn--accent" disabled={pending !== null} onClick={() => send(a)} title={MODE_NOTE[mode!]}>
  213                      {pending === a.id ? "…" : MODE_LABEL[mode!]}
  214                    </button>
  215                  ) : (
  216                    <span className="muted mactions__why">{a.modes.length ? `not offered as ${mode ? MODE_LABEL[mode].toLowerCase() : EMPTY}` : a.mode_detail ?? a.availability_detail}</span>
  217                  )}
  218                </li>
  219              ))}
  220            </ul>
  221          </section>
  222        ))}
  223        {snapshot.actions.some((a) => a.param === "closure" && canRequest(a)) && (
  224          <label className="mslider">
  225            <span className="mform__label">Grasp closure (0 open, 1 closed)</span>
  226            <input type="range" min={0} max={1} step={0.05} value={closure} onChange={(e) => setClosure(Number(e.target.value))} aria-label="Grasp closure" />
  227            <span className="mslider__value mono">{closure.toFixed(2)}</span>
  228          </label>
  229        )}
  230      </Panel>
  231    );
  232  }
  233  
  234  /** Object targets from the robot's perception outputs (common model), or why there are none. */
  235  export function TargetPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {
  236    const t = snapshot.targets;
  237    return (
  238      <Panel title="Object Targets" className="mp-target" meta={<SectionDot view={view} section={t} />}>
  239        <p className="muted mtarget__dep">
  240          Perception: {snapshot.perception.available ? `${snapshot.perception.source ?? "perception"} (${snapshot.perception.state})` : snapshot.perception.reason || snapshot.perception.state}
  241        </p>
  242        {t.values ? (
  243          t.values.targets.length ? (
  244            <div className="table-wrap">
  245              <table className="data-table data-table--dense">
  246                <thead>
  247                  <tr>
  248                    <th>Target</th>
  249                    <th>Label</th>
  250                    <th>Confidence</th>
  251                    <th>Pose</th>
  252                  </tr>
  253                </thead>
  254                <tbody>
  255                  {t.values.targets.map((o) => (
  256                    <tr key={o.id}>
  257                      <td className="mono">{o.id}</td>
  258                      <td>{o.label}</td>
  259                      <td className="mono">{o.confidence === null ? EMPTY : `${Math.round(o.confidence * 100)} %`}</td>
  260                      <td className="mono">{o.pose ? `${fixed(o.pose.x)}, ${fixed(o.pose.y)} m (${o.pose.frame})` : EMPTY}</td>
  261                    </tr>
  262                  ))}
  263                </tbody>
  264              </table>
  265            </div>
  266          ) : (
  267            <p className="muted mempty">No objects detected.</p>
  268          )
  269        ) : (
  270          <p className="muted mempty">{view.health(t).detail}</p>
  271        )}
  272      </Panel>
  273    );
  274  }
  275  
  276  /** The robot's current / last manipulation request (its own record, never another robot's). */
  277  export function RequestPanel({ snapshot, local, error }: { snapshot: ManipulationSnapshot; local: MotionRequestRecord | null; error: string | null }) {
  278    const mine = local && local.robot_id === snapshot.robot_id ? local : null;
  279    const record = mine ?? snapshot.last_request;
  280    const v = record ? motionStateView(record.state) : null;
  281    return (
  282      <Panel title="Current / Last Request" className="mp-request">
  283        {record && v ? (
  284          <Rows
  285            rows={[
  286              ["Action", record.label],
  287              ["Result", <StatusBadge key="r" state={record.state} tone={v.tone} label={v.label} size="sm" title={record.message} />],
  288              ["Mode", <span key="m" className="mono">{record.mode}</span>],
  289              ["Handled by", record.backend],
  290              ["Reached hardware", record.physical ? "yes" : "no"],
  291              ["Request id", <span key="i" className="mono">{record.request_id ?? EMPTY}</span>],
  292            ]}
  293          />
  294        ) : (
  295          <p className="muted mempty">No manipulation request for this robot.</p>
  296        )}
  297        {error && (
  298          <p className="inline-error tone-error" role="alert">
  299            {error}
  300          </p>
  301        )}
  302      </Panel>
  303    );
  304  }
  305  
  306  /** What limits this robot's manipulation now, with the backend's reasons. */
  307  export function ManipulationIssuesPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {
  308    const sections = [...snapshot.arms, snapshot.targets].filter((s) => s.state === "STALE" || s.state === "ERROR" || s.state === "NO_DATA");
  309    return (
  310      <Panel title="Issues" className="mp-issues">
  311        <ul className="safety__issues">
  312          {snapshot.issues.map((i) => (
  313            <li key={i.code}>
  314              <StatusDot state={null} tone={i.severity === "error" ? "error" : i.severity === "warning" ? "warn" : "neutral"} label={i.severity.toUpperCase()} />
  315              <span>{i.message}</span>
  316            </li>
  317          ))}
  318          {sections.map((s) => (
  319            <li key={s.key}>
  320              <SectionDot view={view} section={s} />
  321              <span>
  322                {s.label}: {view.health(s).detail}
  323              </span>
  324            </li>
  325          ))}
  326          {snapshot.issues.length + sections.length === 0 && <li className="muted">No issues reported.</li>}
  327        </ul>
  328      </Panel>
  329    );
  330  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { useRef, useState, type ReactNode } from "react"; | Statement / continuation | Contributes import { useRef, useState, type ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Panel } from "@/components/Panel"; | Statement / continuation | Contributes import { Panel } from "@/components/Panel"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { StatusBadge } from "@/components/StatusBadge"; | Statement / continuation | Contributes import { StatusBadge } from "@/components/StatusBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { StatusDot } from "@/components/StatusDot"; | Statement / continuation | Contributes import { StatusDot } from "@/components/StatusDot"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import type { RobotManipulationView } from "@/hooks/useRobotManipulation"; | Statement / continuation | Contributes import type { RobotManipulationView } from "@/hooks/useRobotManipulation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { api } from "@/services/apiClient"; | Statement / continuation | Contributes import { api } from "@/services/apiClient"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { isManipulationMode, sendManipulation, type ManipulationMode, type ManipulationTarget } from "@/services/robotManipulation"; | Statement / continuation | Contributes import { isManipulationMode, sendManipulation, type ManipulationMode, type ManipulationTarget } from "@/services/robotManipulation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { newRequestId } from "@/services/robotMotions"; | Statement / continuation | Contributes import { newRequestId } from "@/services/robotMotions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import type { ArmValues, Effector, HandValues, ManipulationAction, ManipulationSection, ManipulationSnapshot } from "@/types/manipulation"; | Statement / continuation | Contributes import type { ArmValues, Effector, HandValues, ManipulationAction, ManipulationSection, ManipulationSnapshot } from "@/types/manipulation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import type { MotionMode, MotionRequestRecord } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionMode, MotionRequestRecord } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import { EMPTY, fixed } from "@/utils/format"; | Statement / continuation | Contributes import { EMPTY, fixed } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | import { motionStateView } from "@/utils/motionView"; | Statement / continuation | Contributes import { motionStateView } from "@/utils/motionView"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | const CAPABILITY_TONE = { available: "ok", test_later: "info", integration_pending: "neutral", unavailable: "neutral", unsupported: "neutral" } as const; | Assignment / declaration | Sets or initializes state with const CAPABILITY_TONE = { available: "ok", test_later: "info", integration_pending: "neutral", unavailable: "neutral", unsupported: "neutral" } …. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | const CAPABILITY_LABEL = { | Assignment / declaration | Sets or initializes state with const CAPABILITY_LABEL = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | available: "AVAILABLE", | Statement / continuation | Contributes available: "AVAILABLE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | test_later: "TEST LATER", | Statement / continuation | Contributes test_later: "TEST LATER", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | integration_pending: "INTEGRATION PENDING", | Statement / continuation | Contributes integration_pending: "INTEGRATION PENDING", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | unavailable: "UNAVAILABLE", | Statement / continuation | Contributes unavailable: "UNAVAILABLE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | unsupported: "UNSUPPORTED", | Statement / continuation | Contributes unsupported: "UNSUPPORTED", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | } as const; | Statement / continuation | Contributes } as const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | const MODE_LABEL: Record&lt;MotionMode, string&gt; = { dry_run: "Dry run", simulate: "Simulate", physical: "Physical" }; | Assignment / declaration | Sets or initializes state with const MODE_LABEL: Record&lt;MotionMode, string&gt; = { dry_run: "Dry run", simulate: "Simulate", physical: "Physical" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | const MODE_NOTE: Record&lt;MotionMode, string&gt; = { | Assignment / declaration | Sets or initializes state with const MODE_NOTE: Record&lt;MotionMode, string&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | dry_run: "Validated by the robot's path only: nothing is sent to the robot", | Statement / continuation | Contributes dry_run: "Validated by the robot's path only: nothing is sent to the robot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | simulate: "Run by the robot's action authority in simulation: nothing reaches the robot", | Statement / continuation | Contributes simulate: "Run by the robot's action authority in simulation: nothing reaches the robot", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | physical: "Physical execution is disabled by policy", | Statement / continuation | Contributes physical: "Physical execution is disabled by policy", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | const EFFECTOR_LABEL: Record&lt;Effector, string&gt; = { arm: "Arm", gripper: "Gripper", dexterous_hand: "Dexterous hand", hand: "Hand" }; | Assignment / declaration | Sets or initializes state with const EFFECTOR_LABEL: Record&lt;Effector, string&gt; = { arm: "Arm", gripper: "Gripper", dexterous_hand: "Dexterous hand", hand: "Hand" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | function Rows({ rows }: { rows: [string, ReactNode][] }) { | Call, signature or argument list | Uses Rows in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Rows |
| 32 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | &lt;dl className="mrows"&gt; | Assignment / declaration | Sets or initializes state with &lt;dl className="mrows"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | {rows.map(([k, v]) =&gt; ( | Call, signature or argument list | Uses rows.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rows.map |
| 35 | &lt;div key={k}&gt; | Assignment / declaration | Sets or initializes state with &lt;div key={k}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;dt&gt;{k}&lt;/dt&gt; | JSX or markup | Contributes &lt;dt&gt;{k}&lt;/dt&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;dd&gt;{v}&lt;/dd&gt; | JSX or markup | Contributes &lt;dd&gt;{v}&lt;/dd&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | &lt;/dl&gt; | JSX or markup | Contributes &lt;/dl&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | function SectionDot({ view, section }: { view: RobotManipulationView; section: ManipulationSection&lt;unknown&gt; }) { | Call, signature or argument list | Uses SectionDot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SectionDot |
| 45 | const h = view.health(section); | Assignment / declaration | Sets or initializes state with const h = view.health(section);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | return &lt;StatusDot state={null} tone={h.tone} label={h.label} title={h.detail} /&gt;; | Control transfer | Executes return &lt;StatusDot state={null} tone={h.tone} label={h.label} title={h.detail} /&gt;; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | /** Whether the dashboard can request this robot's manipulation, and why (never inferred from it having arms). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | export function ManipulationAvailabilityPanel({ snapshot }: { snapshot: ManipulationSnapshot }) { | Type, namespace or function declaration | Introduces export function ManipulationAvailabilityPanel({ snapshot }: { snapshot: ManipulationSnapshot }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 51 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | &lt;Panel | JSX or markup | Contributes &lt;Panel to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | title="Manipulation Availability" | Assignment / declaration | Sets or initializes state with title="Manipulation Availability". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | className="mp-avail" | Assignment / declaration | Sets or initializes state with className="mp-avail". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | meta={ | Assignment / declaration | Sets or initializes state with meta={. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;StatusBadge state={snapshot.capability} tone={CAPABILITY_TONE[snapshot.capability]} label={CAPABILITY_LABEL[snapshot.capability]} size="sm" /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusBadge state={snapshot.capability} tone={CAPABILITY_TONE[snapshot.capability]} label={CAPABILITY_LABEL[snapshot.capability]} size="sm" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | {snapshot.origin === "MOCK" && &lt;StatusBadge state="MOCK" label="MOCK DATA" size="sm" /&gt;} | Assignment / declaration | Sets or initializes state with {snapshot.origin === "MOCK" && &lt;StatusBadge state="MOCK" label="MOCK DATA" size="sm" /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;p className="muted mavail__reason"&gt;{snapshot.reason}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mavail__reason"&gt;{snapshot.reason}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;Rows | JSX or markup | Contributes &lt;Rows to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | rows={[ | Assignment / declaration | Sets or initializes state with rows={[. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | ["Requests", snapshot.commands.supported ? `offered: ${snapshot.commands.modes.map((m) =&gt; MODE_LABEL[m]).join(", ")}` : "not offered"], | Call, signature or argument list | Uses snapshot.commands.modes.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot.commands.modes.map |
| 66 | ["Actions", snapshot.actions.length ? `${snapshot.actions.filter((a) =&gt; a.modes.length).length} of ${snapshot.actions.length} requestable` : "none"], | Call, signature or argument list | Uses snapshot.actions.filter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot.actions.filter |
| 67 | ]} | Statement / continuation | Contributes ]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | /** The request mode: only modes the robot's actions offer; physical stays with the Stage 22 policy. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | export function ExecutionModePanel({ snapshot, mode, onMode }: { snapshot: ManipulationSnapshot; mode: ManipulationMode \| null; onMode: (m: ManipulationMode) =&gt; void }) { | Type, namespace or function declaration | Introduces export function ExecutionModePanel({ snapshot, mode, onMode }: { snapshot: ManipulationSnapshot; mode: ManipulationMode \| null; onMode: (m: Mani…. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 75 | const offered = snapshot.commands.supported ? snapshot.commands.modes.filter(isManipulationMode) : []; | Assignment / declaration | Sets or initializes state with const offered = snapshot.commands.supported ? snapshot.commands.modes.filter(isManipulationMode) : [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 77 | &lt;Panel title="Execution Mode" className="mp-mode"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Execution Mode" className="mp-mode"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | {offered.length ? ( | Statement / continuation | Contributes {offered.length ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | &lt;div className="segs" role="group" aria-label="Request mode"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="segs" role="group" aria-label="Request mode"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | {offered.map((m) =&gt; ( | Call, signature or argument list | Uses offered.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | offered.map |
| 81 | &lt;button key={m} type="button" className={`seg ${mode === m ? "seg--on" : ""}`} aria-pressed={mode === m} onClick={() =&gt; onMode(m)} title={MODE_NOTE[m]}&gt; | Assignment / declaration | Sets or initializes state with &lt;button key={m} type="button" className={`seg ${mode === m ? "seg--on" : ""}`} aria-pressed={mode === m} onClick={() =&gt; onMode(m)} title={MODE_N…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | {MODE_LABEL[m]} | Statement / continuation | Contributes {MODE_LABEL[m]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 87 | &lt;p className="muted"&gt;No manipulation requests for this robot: {snapshot.commands.detail}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted"&gt;No manipulation requests for this robot: {snapshot.commands.detail}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | &lt;p className="muted mmode__note"&gt;{mode ? MODE_NOTE[mode] : EMPTY}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mmode__note"&gt;{mode ? MODE_NOTE[mode] : EMPTY}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | &lt;p className="muted mmode__note"&gt;Physical: not offered. {snapshot.execution?.physical_execution ? "" : MODE_NOTE.physical}.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mmode__note"&gt;Physical: not offered. {snapshot.execution?.physical_execution ? "" : MODE_NOTE.physical}.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | function ArmBlock({ section, view }: { section: ManipulationSection&lt;ArmValues&gt;; view: RobotManipulationView }) { | Call, signature or argument list | Uses ArmBlock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ArmBlock |
| 96 | const live = view.health(section); | Assignment / declaration | Sets or initializes state with const live = view.health(section);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | &lt;div className="marm"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="marm"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | &lt;div className="marm__head"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="marm__head"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | &lt;h3&gt;{section.label}&lt;/h3&gt; | JSX or markup | Contributes &lt;h3&gt;{section.label}&lt;/h3&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;SectionDot view={view} section={section} /&gt; | Assignment / declaration | Sets or initializes state with &lt;SectionDot view={view} section={section} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | {section.values ? ( | Statement / continuation | Contributes {section.values ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | &lt;dl className="mrows mrows--tight"&gt; | Assignment / declaration | Sets or initializes state with &lt;dl className="mrows mrows--tight"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | {section.values.joints.map((j) =&gt; ( | Call, signature or argument list | Uses section.values.joints.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | section.values.joints.map |
| 106 | &lt;div key={j.name} title={j.name}&gt; | Assignment / declaration | Sets or initializes state with &lt;div key={j.name} title={j.name}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 | &lt;dt&gt;{j.name}&lt;/dt&gt; | JSX or markup | Contributes &lt;dt&gt;{j.name}&lt;/dt&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;dd className="mono"&gt;{j.position !== null && live.state !== "NO_DATA" ? `${fixed(j.position)} rad` : EMPTY}&lt;/dd&gt; | Assignment / declaration | Sets or initializes state with &lt;dd className="mono"&gt;{j.position !== null && live.state !== "NO_DATA" ? `${fixed(j.position)} rad` : EMPTY}&lt;/dd&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | {section.values.joints.length === 0 && &lt;p className="muted mempty"&gt;No joints reported.&lt;/p&gt;} | Assignment / declaration | Sets or initializes state with {section.values.joints.length === 0 && &lt;p className="muted mempty"&gt;No joints reported.&lt;/p&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | &lt;/dl&gt; | JSX or markup | Contributes &lt;/dl&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 114 | &lt;p className="muted mempty"&gt;{live.detail}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mempty"&gt;{live.detail}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | function HandRow({ section, view }: { section: ManipulationSection&lt;HandValues&gt;; view: RobotManipulationView }) { | Call, signature or argument list | Uses HandRow in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandRow |
| 121 | const v = section.values; | Assignment / declaration | Sets or initializes state with const v = section.values;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 123 | &lt;li&gt; | JSX or markup | Contributes &lt;li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;SectionDot view={view} section={section} /&gt; | Assignment / declaration | Sets or initializes state with &lt;SectionDot view={view} section={section} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | &lt;span&gt; | JSX or markup | Contributes &lt;span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | {section.label}: {v ? `${EFFECTOR_LABEL[v.kind]}, closure ${v.closure === null ? EMPTY : fixed(v.closure)}${v.holding ? ", holding" : ""}` : view.health(section).detail} | Call, signature or argument list | Uses fixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | fixed |
| 127 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | /** Arm and hand / gripper state as the robot reports it; any number of arms and joints, no values invented. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | export function ArmHandPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) { | Type, namespace or function declaration | Introduces export function ArmHandPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 134 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 135 | &lt;Panel title="Arm & Hand State" className="mp-arms" bodyClassName="marms"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Arm & Hand State" className="mp-arms" bodyClassName="marms"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | {snapshot.arms.length ? ( | Statement / continuation | Contributes {snapshot.arms.length ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | snapshot.arms.map((a) =&gt; &lt;ArmBlock key={a.key} section={a} view={view} /&gt;) | Assignment / declaration | Sets or initializes state with snapshot.arms.map((a) =&gt; &lt;ArmBlock key={a.key} section={a} view={view} /&gt;). | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 138 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 139 | &lt;p className="muted mempty"&gt;No arm state: {snapshot.arms_reason}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mempty"&gt;No arm state: {snapshot.arms_reason}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 140 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;ul className="safety__issues mhands"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="safety__issues mhands"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 142 | {snapshot.hands.length ? ( | Statement / continuation | Contributes {snapshot.hands.length ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | snapshot.hands.map((h) =&gt; &lt;HandRow key={h.key} section={h} view={view} /&gt;) | Assignment / declaration | Sets or initializes state with snapshot.hands.map((h) =&gt; &lt;HandRow key={h.key} section={h} view={view} /&gt;). | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 144 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 145 | &lt;li className="muted"&gt;No hand / gripper state: {snapshot.hands_reason}&lt;/li&gt; | Assignment / declaration | Sets or initializes state with &lt;li className="muted"&gt;No hand / gripper state: {snapshot.hands_reason}&lt;/li&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | &lt;li&gt; | JSX or markup | Contributes &lt;li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;SectionDot view={view} section={snapshot.activity} /&gt; | Assignment / declaration | Sets or initializes state with &lt;SectionDot view={view} section={snapshot.activity} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 | &lt;span&gt; | JSX or markup | Contributes &lt;span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 | {snapshot.activity.label}: {snapshot.activity.values ? snapshot.activity.values.action ?? "idle" : view.health(snapshot.activity).detail} | Call, signature or argument list | Uses view.health in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.health |
| 151 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | * The robot's own high-level manipulation actions (from its adapter). A | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 160 | * control exists only for an action the robot offers in the selected mode; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | * requests name the robot explicitly and a result for a robot that is no | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 162 | * longer shown is dropped. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 163 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 164 | export function ActionsPanel({ | Type, namespace or function declaration | Introduces export function ActionsPanel({. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 165 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | mode, | Statement / continuation | Contributes mode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | onResult, | Statement / continuation | Contributes onResult, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | }: { | Statement / continuation | Contributes }: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | snapshot: ManipulationSnapshot; | Statement / continuation | Contributes snapshot: ManipulationSnapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | mode: ManipulationMode \| null; | Statement / continuation | Contributes mode: ManipulationMode \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | onResult: (r: MotionRequestRecord \| null, error: string \| null) =&gt; void; | Call, signature or argument list | Uses onResult: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onResult: |
| 172 | }) { | Statement / continuation | Contributes }) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | const robotId = useRobotStore((s) =&gt; s.active?.id ?? null); | Assignment / declaration | Sets or initializes state with const robotId = useRobotStore((s) =&gt; s.active?.id ?? null);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 174 | const current = useRef(robotId); | Assignment / declaration | Sets or initializes state with const current = useRef(robotId);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 175 | current.current = robotId; | Assignment / declaration | Sets or initializes state with current.current = robotId;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 176 | const [pending, setPending] = useState&lt;string \| null&gt;(null); | Assignment / declaration | Sets or initializes state with const [pending, setPending] = useState&lt;string \| null&gt;(null);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 177 | const [closure, setClosure] = useState(0.5); | Assignment / declaration | Sets or initializes state with const [closure, setClosure] = useState(0.5);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 178 | const commandRobot = snapshot.robot_id; | Assignment / declaration | Sets or initializes state with const commandRobot = snapshot.robot_id;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | const target = (): ManipulationTarget \| null =&gt; | Assignment / declaration | Sets or initializes state with const target = (): ManipulationTarget \| null =&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 181 | robotId && robotId === commandRobot ? { client: api.manipulation(commandRobot), isCurrent: () =&gt; current.current === commandRobot } : null; | Call, signature or argument list | Uses api.manipulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | api.manipulation |
| 182 | const send = (a: ManipulationAction) =&gt; { | Assignment / declaration | Sets or initializes state with const send = (a: ManipulationAction) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 183 | const t = target(); | Assignment / declaration | Sets or initializes state with const t = target();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 184 | if (!t \|\| !mode) return; | Branch, loop or handler | Controls the following block with if (!t \|\| !mode) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 185 | void sendManipulation( | Call, signature or argument list | Uses sendManipulation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sendManipulation |
| 186 | t, | Statement / continuation | Contributes t, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | { result: (r) =&gt; onResult(r, null), error: (e) =&gt; e && onResult(null, e), pending: setPending }, | Call, signature or argument list | Uses result: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result: |
| 188 | a.id, | Statement / continuation | Contributes a.id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | mode, | Statement / continuation | Contributes mode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | a.param === "closure" ? closure : undefined, | Statement / continuation | Contributes a.param === "closure" ? closure : undefined, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | newRequestId(), | Call, signature or argument list | Uses newRequestId in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | newRequestId |
| 192 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | const groups = (["gripper", "dexterous_hand", "hand", "arm"] as const) | Assignment / declaration | Sets or initializes state with const groups = (["gripper", "dexterous_hand", "hand", "arm"] as const). | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 195 | .map((e) =&gt; ({ effector: e, actions: snapshot.actions.filter((a) =&gt; a.effector === e) })) | Call, signature or argument list | Uses .map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .map |
| 196 | .filter((g) =&gt; g.actions.length); | Call, signature or argument list | Uses .filter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .filter |
| 197 | const canRequest = (a: ManipulationAction) =&gt; snapshot.commands.supported && mode !== null && a.modes.includes(mode); | Assignment / declaration | Sets or initializes state with const canRequest = (a: ManipulationAction) =&gt; snapshot.commands.supported && mode !== null && a.modes.includes(mode);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 200 | &lt;Panel title="High-Level Actions" className="mp-actions" bodyClassName="mactions"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="High-Level Actions" className="mp-actions" bodyClassName="mactions"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 201 | {groups.length === 0 && &lt;p className="muted mempty"&gt;No manipulation actions: {snapshot.actions_reason}&lt;/p&gt;} | Assignment / declaration | Sets or initializes state with {groups.length === 0 && &lt;p className="muted mempty"&gt;No manipulation actions: {snapshot.actions_reason}&lt;/p&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 | {groups.map((g) =&gt; ( | Call, signature or argument list | Uses groups.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | groups.map |
| 203 | &lt;section key={g.effector} className="mactions__group"&gt; | Assignment / declaration | Sets or initializes state with &lt;section key={g.effector} className="mactions__group"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 204 | &lt;h3 className="mform__label"&gt;{EFFECTOR_LABEL[g.effector]}&lt;/h3&gt; | Assignment / declaration | Sets or initializes state with &lt;h3 className="mform__label"&gt;{EFFECTOR_LABEL[g.effector]}&lt;/h3&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 205 | &lt;ul className="mactions__list"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="mactions__list"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 206 | {g.actions.map((a) =&gt; ( | Call, signature or argument list | Uses g.actions.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | g.actions.map |
| 207 | &lt;li key={a.id} className="mactions__item"&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={a.id} className="mactions__item"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 208 | &lt;span className="mactions__label" title={a.description}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mactions__label" title={a.description}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 209 | {a.label} | Statement / continuation | Contributes {a.label} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 211 | {canRequest(a) ? ( | Call, signature or argument list | Uses canRequest in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | canRequest |
| 212 | &lt;button type="button" className="mbtn mbtn--accent" disabled={pending !== null} onClick={() =&gt; send(a)} title={MODE_NOTE[mode!]}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="mbtn mbtn--accent" disabled={pending !== null} onClick={() =&gt; send(a)} title={MODE_NOTE[mode!]}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 213 | {pending === a.id ? "…" : MODE_LABEL[mode!]} | Statement / continuation | Contributes {pending === a.id ? "…" : MODE_LABEL[mode!]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 215 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 216 | &lt;span className="muted mactions__why"&gt;{a.modes.length ? `not offered as ${mode ? MODE_LABEL[mode].toLowerCase() : EMPTY}` : a.mode_detail ?? a.availability_detail}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="muted mactions__why"&gt;{a.modes.length ? `not offered as ${mode ? MODE_LABEL[mode].toLowerCase() : EMPTY}` : a.mode_detail ?? a.a…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 217 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 219 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 | &lt;/section&gt; | JSX or markup | Contributes &lt;/section&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | {snapshot.actions.some((a) =&gt; a.param === "closure" && canRequest(a)) && ( | Call, signature or argument list | Uses snapshot.actions.some in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot.actions.some |
| 224 | &lt;label className="mslider"&gt; | Assignment / declaration | Sets or initializes state with &lt;label className="mslider"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 225 | &lt;span className="mform__label"&gt;Grasp closure (0 open, 1 closed)&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mform__label"&gt;Grasp closure (0 open, 1 closed)&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 226 | &lt;input type="range" min={0} max={1} step={0.05} value={closure} onChange={(e) =&gt; setClosure(Number(e.target.value))} aria-label="Grasp closure" /&gt; | Assignment / declaration | Sets or initializes state with &lt;input type="range" min={0} max={1} step={0.05} value={closure} onChange={(e) =&gt; setClosure(Number(e.target.value))} aria-label="Grasp closure" …. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 227 | &lt;span className="mslider__value mono"&gt;{closure.toFixed(2)}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mslider__value mono"&gt;{closure.toFixed(2)}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 228 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | /** Object targets from the robot's perception outputs (common model), or why there are none. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 | export function TargetPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) { | Type, namespace or function declaration | Introduces export function TargetPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 236 | const t = snapshot.targets; | Assignment / declaration | Sets or initializes state with const t = snapshot.targets;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 237 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 238 | &lt;Panel title="Object Targets" className="mp-target" meta={&lt;SectionDot view={view} section={t} /&gt;}&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Object Targets" className="mp-target" meta={&lt;SectionDot view={view} section={t} /&gt;}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 239 | &lt;p className="muted mtarget__dep"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mtarget__dep"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 240 | Perception: {snapshot.perception.available ? `${snapshot.perception.source ?? "perception"} (${snapshot.perception.state})` : snapshot.perception.reason \|\| snapshot.perception.state} | Statement / continuation | Contributes Perception: {snapshot.perception.available ? `${snapshot.perception.source ?? "perception"} (${snapshot.perception.state})` : snapshot.perception.rea… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 | {t.values ? ( | Statement / continuation | Contributes {t.values ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | t.values.targets.length ? ( | Statement / continuation | Contributes t.values.targets.length ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | &lt;div className="table-wrap"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="table-wrap"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 245 | &lt;table className="data-table data-table--dense"&gt; | Assignment / declaration | Sets or initializes state with &lt;table className="data-table data-table--dense"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 246 | &lt;thead&gt; | JSX or markup | Contributes &lt;thead&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 247 | &lt;tr&gt; | JSX or markup | Contributes &lt;tr&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 248 | &lt;th&gt;Target&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Target&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 249 | &lt;th&gt;Label&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Label&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 250 | &lt;th&gt;Confidence&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Confidence&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 251 | &lt;th&gt;Pose&lt;/th&gt; | JSX or markup | Contributes &lt;th&gt;Pose&lt;/th&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 | &lt;/tr&gt; | JSX or markup | Contributes &lt;/tr&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 | &lt;/thead&gt; | JSX or markup | Contributes &lt;/thead&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 254 | &lt;tbody&gt; | JSX or markup | Contributes &lt;tbody&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 255 | {t.values.targets.map((o) =&gt; ( | Call, signature or argument list | Uses t.values.targets.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | t.values.targets.map |
| 256 | &lt;tr key={o.id}&gt; | Assignment / declaration | Sets or initializes state with &lt;tr key={o.id}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 257 | &lt;td className="mono"&gt;{o.id}&lt;/td&gt; | Assignment / declaration | Sets or initializes state with &lt;td className="mono"&gt;{o.id}&lt;/td&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 258 | &lt;td&gt;{o.label}&lt;/td&gt; | JSX or markup | Contributes &lt;td&gt;{o.label}&lt;/td&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 259 | &lt;td className="mono"&gt;{o.confidence === null ? EMPTY : `${Math.round(o.confidence * 100)} %`}&lt;/td&gt; | Assignment / declaration | Sets or initializes state with &lt;td className="mono"&gt;{o.confidence === null ? EMPTY : `${Math.round(o.confidence * 100)} %`}&lt;/td&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 260 | &lt;td className="mono"&gt;{o.pose ? `${fixed(o.pose.x)}, ${fixed(o.pose.y)} m (${o.pose.frame})` : EMPTY}&lt;/td&gt; | Assignment / declaration | Sets or initializes state with &lt;td className="mono"&gt;{o.pose ? `${fixed(o.pose.x)}, ${fixed(o.pose.y)} m (${o.pose.frame})` : EMPTY}&lt;/td&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 261 | &lt;/tr&gt; | JSX or markup | Contributes &lt;/tr&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 262 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | &lt;/tbody&gt; | JSX or markup | Contributes &lt;/tbody&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 264 | &lt;/table&gt; | JSX or markup | Contributes &lt;/table&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 265 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 266 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 267 | &lt;p className="muted mempty"&gt;No objects detected.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mempty"&gt;No objects detected.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 268 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 270 | &lt;p className="muted mempty"&gt;{view.health(t).detail}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mempty"&gt;{view.health(t).detail}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 271 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 273 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | /** The robot's current / last manipulation request (its own record, never another robot's). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 | export function RequestPanel({ snapshot, local, error }: { snapshot: ManipulationSnapshot; local: MotionRequestRecord \| null; error: string \| null }) { | Type, namespace or function declaration | Introduces export function RequestPanel({ snapshot, local, error }: { snapshot: ManipulationSnapshot; local: MotionRequestRecord \| null; error: string \| nu…. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 278 | const mine = local && local.robot_id === snapshot.robot_id ? local : null; | Assignment / declaration | Sets or initializes state with const mine = local && local.robot_id === snapshot.robot_id ? local : null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 279 | const record = mine ?? snapshot.last_request; | Assignment / declaration | Sets or initializes state with const record = mine ?? snapshot.last_request;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 280 | const v = record ? motionStateView(record.state) : null; | Assignment / declaration | Sets or initializes state with const v = record ? motionStateView(record.state) : null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 281 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 282 | &lt;Panel title="Current / Last Request" className="mp-request"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Current / Last Request" className="mp-request"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 283 | {record && v ? ( | Statement / continuation | Contributes {record && v ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | &lt;Rows | JSX or markup | Contributes &lt;Rows to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 285 | rows={[ | Assignment / declaration | Sets or initializes state with rows={[. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 286 | ["Action", record.label], | Statement / continuation | Contributes ["Action", record.label], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | ["Result", &lt;StatusBadge key="r" state={record.state} tone={v.tone} label={v.label} size="sm" title={record.message} /&gt;], | Assignment / declaration | Sets or initializes state with ["Result", &lt;StatusBadge key="r" state={record.state} tone={v.tone} label={v.label} size="sm" title={record.message} /&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 288 | ["Mode", &lt;span key="m" className="mono"&gt;{record.mode}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Mode", &lt;span key="m" className="mono"&gt;{record.mode}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 289 | ["Handled by", record.backend], | Statement / continuation | Contributes ["Handled by", record.backend], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | ["Reached hardware", record.physical ? "yes" : "no"], | Statement / continuation | Contributes ["Reached hardware", record.physical ? "yes" : "no"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | ["Request id", &lt;span key="i" className="mono"&gt;{record.request_id ?? EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Request id", &lt;span key="i" className="mono"&gt;{record.request_id ?? EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 292 | ]} | Statement / continuation | Contributes ]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 295 | &lt;p className="muted mempty"&gt;No manipulation request for this robot.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted mempty"&gt;No manipulation request for this robot.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 296 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | {error && ( | Statement / continuation | Contributes {error && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | &lt;p className="inline-error tone-error" role="alert"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="inline-error tone-error" role="alert"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 299 | {error} | Statement / continuation | Contributes {error} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 301 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 303 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | /** What limits this robot's manipulation now, with the backend's reasons. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 307 | export function ManipulationIssuesPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) { | Type, namespace or function declaration | Introduces export function ManipulationIssuesPanel({ snapshot, view }: { snapshot: ManipulationSnapshot; view: RobotManipulationView }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 308 | const sections = [...snapshot.arms, snapshot.targets].filter((s) =&gt; s.state === "STALE" \|\| s.state === "ERROR" \|\| s.state === "NO_DATA"); | Assignment / declaration | Sets or initializes state with const sections = [...snapshot.arms, snapshot.targets].filter((s) =&gt; s.state === "STALE" \|\| s.state === "ERROR" \|\| s.state === "NO_DATA");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 309 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 310 | &lt;Panel title="Issues" className="mp-issues"&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Issues" className="mp-issues"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 311 | &lt;ul className="safety__issues"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="safety__issues"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 312 | {snapshot.issues.map((i) =&gt; ( | Call, signature or argument list | Uses snapshot.issues.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot.issues.map |
| 313 | &lt;li key={i.code}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={i.code}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 314 | &lt;StatusDot state={null} tone={i.severity === "error" ? "error" : i.severity === "warning" ? "warn" : "neutral"} label={i.severity.toUpperCase()} /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={null} tone={i.severity === "error" ? "error" : i.severity === "warning" ? "warn" : "neutral"} label={i.severity.toUpperCase()}…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 315 | &lt;span&gt;{i.message}&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;{i.message}&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 316 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 317 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | {sections.map((s) =&gt; ( | Call, signature or argument list | Uses sections.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sections.map |
| 319 | &lt;li key={s.key}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={s.key}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 320 | &lt;SectionDot view={view} section={s} /&gt; | Assignment / declaration | Sets or initializes state with &lt;SectionDot view={view} section={s} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 321 | &lt;span&gt; | JSX or markup | Contributes &lt;span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 322 | {s.label}: {view.health(s).detail} | Call, signature or argument list | Uses view.health in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.health |
| 323 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 324 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 325 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | {snapshot.issues.length + sections.length === 0 && &lt;li className="muted"&gt;No issues reported.&lt;/li&gt;} | Assignment / declaration | Sets or initializes state with {snapshot.issues.length + sections.length === 0 && &lt;li className="muted"&gt;No issues reported.&lt;/li&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 327 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 328 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 329 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-11a60609e9342b"></a>

#### 10.478 Booster_T2/dashboard/frontend/src/components/motions/ActionCard.tsx

- Package and format — · tsx · browser / Node.js build. 76 lines.
- Role ActionCard — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { Icon } from "@/components/Icon";
    2  import type { MotionAction } from "@/types/motions";
    3  import { poseFor } from "@/utils/motionPoses";
    4  import { actionNotes } from "@/utils/motionView";
    5  
    6  interface ActionCardProps {
    7    action: MotionAction;
    8    /** Robot whose catalog lists the action (catalog robot_id). */
    9    robotId: string;
   10    pending: boolean;
   11    /** Why the backend does not accept motion requests now (Stage 10/11 health), or null. */
   12    commandBlock: string | null;
   13    /** The motion currently active on this robot, if any (one at a time). */
   14    busyWith?: string | null;
   15    /** The backend's answer to this card's last request (state or refusal), shown on the card. */
   16    result?: { text: string; tone: "ok" | "warn" | "error" } | null;
   17    onExecute: () => void;
   18  }
   19  
   20  /**
   21   * Why "Execute" is not offered for this action, or null when it is. Execute
   22   * is a physical request: only actions the robot's catalog approves for
   23   * execution get it; unconfigured and unsupported actions say why. The backend's physical policy still decides.
   24   */
   25  export function executeBlockReason(action: MotionAction, commandBlock: string | null, busyWith: string | null | undefined): string | null {
   26    // Actions with a parameter (custom grasp closure) are requested from the Manipulation page.
   27    if (action.param) return "Needs a closure value: use Custom Grasp on the Manipulation page";
   28    if (action.availability !== "DRY_RUN") return action.availability_detail;
   29    if (!action.modes?.includes("physical") && !action.modes?.includes("simulate")) return action.mode_detail ?? "Execution is not offered for this action";
   30    if (commandBlock) return commandBlock;
   31    if (busyWith) return `${busyWith} is running: one motion at a time`;
   32    return null;
   33  }
   34  
   35  /**
   36   * One action from the robot's own motion catalog: its render, its name and
   37   * Execute. A disabled button says why; the backend's answer to the last
   38   * request of this action is shown under it.
   39   */
   40  export function ActionCard({ action, robotId, pending, commandBlock, busyWith = null, result = null, onExecute }: ActionCardProps) {
   41    const blocked = executeBlockReason(action, commandBlock, busyWith);
   42    const pose = poseFor(action, robotId);
   43    const notes = actionNotes(action);
   44    return (
   45      <article className={`acard ${blocked ? "acard--off" : ""}`} title={[action.description, notes].filter(Boolean).join("\n")}>
   46        <div className="acard__thumb" aria-hidden>
   47          {pose && <img src={pose.src} alt="" className={pose.mirrored ? "acard__img--mirror" : undefined} loading="lazy" />}
   48        </div>
   49        <h4 className="acard__name">
   50          {action.label}
   51          {action.hazard && (
   52            <span className="acard__hazard tone-warn" role="img" aria-label={`Hazard: ${action.hazard}`} title={`Hazard: ${action.hazard}`}>
   53              {" "}
   54              ⚠
   55            </span>
   56          )}
   57        </h4>
   58        <button
   59          type="button"
   60          className="acard__btn"
   61          disabled={blocked !== null || pending}
   62          onClick={onExecute}
   63          aria-label={`Execute ${action.label}`}
   64          title={blocked ?? "Request execution on the robot; the backend's physical execution policy decides"}
   65        >
   66          <Icon name="replay" size={12} />
   67          {pending ? "Requesting…" : "Execute"}
   68        </button>
   69        {blocked ? (
   70          <p className="acard__why">{blocked}</p>
   71        ) : (
   72          result && <p className={`acard__result tone-${result.tone}`}>{result.text}</p>
   73        )}
   74      </article>
   75    );
   76  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { Icon } from "@/components/Icon"; | Statement / continuation | Contributes import { Icon } from "@/components/Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import type { MotionAction } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionAction } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { poseFor } from "@/utils/motionPoses"; | Statement / continuation | Contributes import { poseFor } from "@/utils/motionPoses"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { actionNotes } from "@/utils/motionView"; | Statement / continuation | Contributes import { actionNotes } from "@/utils/motionView"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | interface ActionCardProps { | Type, namespace or function declaration | Introduces interface ActionCardProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | action: MotionAction; | Statement / continuation | Contributes action: MotionAction; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | /** Robot whose catalog lists the action (catalog robot_id). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | robotId: string; | Statement / continuation | Contributes robotId: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | pending: boolean; | Statement / continuation | Contributes pending: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | /** Why the backend does not accept motion requests now (Stage 10/11 health), or null. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | commandBlock: string \| null; | Statement / continuation | Contributes commandBlock: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | /** The motion currently active on this robot, if any (one at a time). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | busyWith?: string \| null; | Statement / continuation | Contributes busyWith?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | /** The backend's answer to this card's last request (state or refusal), shown on the card. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | result?: { text: string; tone: "ok" \| "warn" \| "error" } \| null; | Statement / continuation | Contributes result?: { text: string; tone: "ok" \| "warn" \| "error" } \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | onExecute: () =&gt; void; | Call, signature or argument list | Uses onExecute: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onExecute: |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * Why "Execute" is not offered for this action, or null when it is. Execute | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * is a physical request: only actions the robot's catalog approves for | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * execution get it; unconfigured and unsupported actions say why. The backend's physical policy still decides. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | export function executeBlockReason(action: MotionAction, commandBlock: string \| null, busyWith: string \| null \| undefined): string \| null { | Type, namespace or function declaration | Introduces export function executeBlockReason(action: MotionAction, commandBlock: string \| null, busyWith: string \| null \| undefined): string \| null {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 26 | // Actions with a parameter (custom grasp closure) are requested from the Manipulation page. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | if (action.param) return "Needs a closure value: use Custom Grasp on the Manipulation page"; | Branch, loop or handler | Controls the following block with if (action.param) return "Needs a closure value: use Custom Grasp on the Manipulation page";. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | if (action.availability !== "DRY_RUN") return action.availability_detail; | Branch, loop or handler | Controls the following block with if (action.availability !== "DRY_RUN") return action.availability_detail;. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | if (!action.modes?.includes("physical") && !action.modes?.includes("simulate")) return action.mode_detail ?? "Execution is not offered for this action"; | Branch, loop or handler | Controls the following block with if (!action.modes?.includes("physical") && !action.modes?.includes("simulate")) return action.mode_detail ?? "Execution is not offered for …. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | if (commandBlock) return commandBlock; | Branch, loop or handler | Controls the following block with if (commandBlock) return commandBlock;. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | if (busyWith) return `${busyWith} is running: one motion at a time`; | Branch, loop or handler | Controls the following block with if (busyWith) return `${busyWith} is running: one motion at a time`;. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | return null; | Control transfer | Executes return null; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * One action from the robot's own motion catalog: its render, its name and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | * Execute. A disabled button says why; the backend's answer to the last | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | * request of this action is shown under it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | export function ActionCard({ action, robotId, pending, commandBlock, busyWith = null, result = null, onExecute }: ActionCardProps) { | Type, namespace or function declaration | Introduces export function ActionCard({ action, robotId, pending, commandBlock, busyWith = null, result = null, onExecute }: ActionCardProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 41 | const blocked = executeBlockReason(action, commandBlock, busyWith); | Assignment / declaration | Sets or initializes state with const blocked = executeBlockReason(action, commandBlock, busyWith);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | const pose = poseFor(action, robotId); | Assignment / declaration | Sets or initializes state with const pose = poseFor(action, robotId);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | const notes = actionNotes(action); | Assignment / declaration | Sets or initializes state with const notes = actionNotes(action);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | &lt;article className={`acard ${blocked ? "acard--off" : ""}`} title={[action.description, notes].filter(Boolean).join("\\n")}&gt; | Assignment / declaration | Sets or initializes state with &lt;article className={`acard ${blocked ? "acard--off" : ""}`} title={[action.description, notes].filter(Boolean).join("\\n")}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;div className="acard__thumb" aria-hidden&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="acard__thumb" aria-hidden&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | {pose && &lt;img src={pose.src} alt="" className={pose.mirrored ? "acard__img--mirror" : undefined} loading="lazy" /&gt;} | Assignment / declaration | Sets or initializes state with {pose && &lt;img src={pose.src} alt="" className={pose.mirrored ? "acard__img--mirror" : undefined} loading="lazy" /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;h4 className="acard__name"&gt; | Assignment / declaration | Sets or initializes state with &lt;h4 className="acard__name"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | {action.label} | Statement / continuation | Contributes {action.label} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | {action.hazard && ( | Statement / continuation | Contributes {action.hazard && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | &lt;span className="acard__hazard tone-warn" role="img" aria-label={`Hazard: ${action.hazard}`} title={`Hazard: ${action.hazard}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="acard__hazard tone-warn" role="img" aria-label={`Hazard: ${action.hazard}`} title={`Hazard: ${action.hazard}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | {" "} | Statement / continuation | Contributes {" "} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | ⚠ | Statement / continuation | Contributes ⚠ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;/h4&gt; | JSX or markup | Contributes &lt;/h4&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | type="button" | Assignment / declaration | Sets or initializes state with type="button". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | className="acard__btn" | Assignment / declaration | Sets or initializes state with className="acard__btn". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | disabled={blocked !== null \|\| pending} | Assignment / declaration | Sets or initializes state with disabled={blocked !== null \|\| pending}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | onClick={onExecute} | Assignment / declaration | Sets or initializes state with onClick={onExecute}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | aria-label={`Execute ${action.label}`} | Assignment / declaration | Sets or initializes state with aria-label={`Execute ${action.label}`}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | title={blocked ?? "Request execution on the robot; the backend's physical execution policy decides"} | Assignment / declaration | Sets or initializes state with title={blocked ?? "Request execution on the robot; the backend's physical execution policy decides"}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | &lt;Icon name="replay" size={12} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="replay" size={12} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | {pending ? "Requesting…" : "Execute"} | Statement / continuation | Contributes {pending ? "Requesting…" : "Execute"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | {blocked ? ( | Statement / continuation | Contributes {blocked ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | &lt;p className="acard__why"&gt;{blocked}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="acard__why"&gt;{blocked}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 72 | result && &lt;p className={`acard__result tone-${result.tone}`}&gt;{result.text}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with result && &lt;p className={`acard__result tone-${result.tone}`}&gt;{result.text}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | &lt;/article&gt; | JSX or markup | Contributes &lt;/article&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-82e4c8d7bc9f73"></a>

#### 10.479 Booster_T2/dashboard/frontend/src/components/motions/MotionSections.tsx

- Package and format — · tsx · browser / Node.js build. 346 lines.
- Role MotionSections — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { PointerEvent, ReactNode } from "react";
    2  import { EmptyState } from "@/components/EmptyState";
    3  import { Icon, type IconName } from "@/components/Icon";
    4  import type { HoldCode, KeyboardTeleop } from "@/hooks/useKeyboardTeleop";
    5  import type { Motions } from "@/hooks/useMotions";
    6  import type { MotionAction, MotionCatalog, MotionCategoryKey } from "@/types/motions";
    7  import { MOTION_AXIS } from "@/utils/keyboardTeleop";
    8  import { headPose, locomotionPose } from "@/utils/motionPoses";
    9  import { motionStateView } from "@/utils/motionView";
   10  import { ActionCard } from "./ActionCard";
   11  
   12  /** Categories the Manipulation page serves (arms, grippers, hands): not repeated here. */
   13  const MANIPULATION = new Set(["arms", "gripper", "dexterous_hand"]);
   14  /** Actions shown: those the robot supports now, and trajectory steps waiting for their artifact. */
   15  const SHOWN = new Set(["DRY_RUN", "NOT_CONFIGURED"]);
   16  
   17  export interface MotionSection {
   18    key: MotionCategoryKey;
   19    label: string;
   20    actions: MotionAction[];
   21  }
   22  
   23  /**
   24   * The page's sections: the catalog's own categories in catalog order, each
   25   * with the actions it reports as supported (or awaiting an artifact), minus
   26   * the manipulation categories. Nothing is added.
   27   */
   28  export function motionSections(catalog: MotionCatalog): MotionSection[] {
   29    return catalog.categories
   30      .filter((c) => !MANIPULATION.has(c.key))
   31      .map((c) => ({ key: c.key, label: c.label, actions: catalog.actions.filter((a) => a.category === c.key && SHOWN.has(a.availability)) }))
   32      .filter((s) => s.actions.length > 0);
   33  }
   34  
   35  /** Section titles for well-known category keys; any other category keeps the catalog's label. */
   36  function sectionTitle(section: MotionSection, model: string): string {
   37    switch (section.key) {
   38      case "posture":
   39        return "Posture / Robot Mode";
   40      case "builtin":
   41        return `Built-in Actions (${model} Supported)`;
   42      case "head":
   43        return "Head Control";
   44      case "trajectory":
   45        return `Custom Trained Trajectory (${model} Supported)`;
   46      default:
   47        return section.label;
   48    }
   49  }
   50  
   51  const SECTION_ICON: Record<string, { icon: IconName; tone: string }> = {
   52    posture: { icon: "posture", tone: "mock" },
   53    builtin: { icon: "star", tone: "ok" },
   54    head: { icon: "snapshot", tone: "info" },
   55    trajectory: { icon: "database", tone: "warn" },
   56  };
   57  
   58  export function SectionFrame({
   59    n,
   60    title,
   61    icon,
   62    tone,
   63    meta,
   64    className = "",
   65    children,
   66  }: {
   67    n: number;
   68    title: string;
   69    icon: IconName;
   70    tone: string;
   71    meta?: ReactNode;
   72    className?: string;
   73    children: ReactNode;
   74  }) {
   75    return (
   76      <section className={`msec ${className}`} aria-label={title}>
   77        <header className="msec__head">
   78          <span className={`msec__icon tone-${tone}`}>
   79            <Icon name={icon} size={18} />
   80          </span>
   81          <h2 className="msec__title">{`${n}. ${title}`}</h2>
   82          {meta && <span className="msec__meta">{meta}</span>}
   83        </header>
   84        {children}
   85      </section>
   86    );
   87  }
   88  
   89  /** One locomotion tile: hold to move (deadman + direction through the teleop path), release to stop. */
   90  const MOVES: { label: string; codes: HoldCode[]; icon: IconName }[] = [
   91    { label: "Forward", codes: ["KeyW"], icon: "arrow_up" },
   92    { label: "Backward", codes: ["KeyS"], icon: "arrow_down" },
   93    { label: "Strafe Left", codes: ["KeyA"], icon: "arrow_left" },
   94    { label: "Strafe Right", codes: ["KeyD"], icon: "arrow_right" },
   95    { label: "Turn Left", codes: ["KeyQ"], icon: "rotate_left" },
   96    { label: "Turn Right", codes: ["KeyE"], icon: "rotate_right" },
   97    { label: "Diagonal Forward Left", codes: ["KeyW", "KeyA"], icon: "arrow_up_left" },
   98    { label: "Diagonal Forward Right", codes: ["KeyW", "KeyD"], icon: "arrow_up_right" },
   99  ];
  100  
  101  /** The motion each key holds, and the velocity axis its limit is read from. */
  102  const HELD: Record<HoldCode, keyof KeyboardTeleop["state"]["motion"] | null> = {
  103    KeyW: "forward",
  104    KeyS: "backward",
  105    KeyA: "left",
  106    KeyD: "right",
  107    KeyQ: "rotateLeft",
  108    KeyE: "rotateRight",
  109    KeyZ: null,
  110  };
  111  
  112  /**
  113   * Locomotion through the robot's teleop path (the Teleop page's path, on
  114   * screen): a tile moves the robot only while it is held, at the selected
  115   * preset and within the limits; release sends a zero command, Stop sends
  116   * STOP. The robot's teleop path decides.
  117   */
  118  export function LocomotionSection({ n, teleop, robotId }: { n: number; teleop: KeyboardTeleop; robotId: string }) {
  119    const { state, blockReason, enabled, limits, hold, stop, presets } = teleop;
  120    const off = !enabled || (blockReason !== null && !state.stopLatched);
  121    const preset = presets.find((p) => p.id === state.preset);
  122    const limitOf = { vx: limits.vx_max, vy: limits.vy_max, vyaw: limits.vyaw_max };
  123    const standing = locomotionPose(robotId, false);
  124  
  125    const press = (codes: HoldCode[]) => ({
  126      onPointerDown: (e: PointerEvent<HTMLButtonElement>) => {
  127        e.currentTarget.setPointerCapture?.(e.pointerId);
  128        hold("KeyZ", true);
  129        for (const c of codes) hold(c, true);
  130      },
  131      onPointerUp: () => release(codes),
  132      onPointerCancel: () => release(codes),
  133      onLostPointerCapture: () => release(codes),
  134    });
  135    const release = (codes: HoldCode[]) => {
  136      for (const c of codes) hold(c, false);
  137      hold("KeyZ", false);
  138    };
  139  
  140    return (
  141      <SectionFrame
  142        n={n}
  143        title="Locomotion (Walking / Moving)"
  144        icon="locomotion"
  145        tone="active"
  146        className="msec--loco"
  147        meta={
  148          <span className={blockReason && !state.stopLatched ? "msec__warn" : undefined}>
  149            {blockReason && !state.stopLatched
  150              ? blockReason
  151              : `Hold to move · ${preset?.label ?? "Normal"} preset${preset?.velocity ? ` ${preset.velocity.vx.toFixed(2)} m/s` : ""}`}
  152          </span>
  153        }
  154      >
  155        <div className="msec__cards msec__cards--loco">
  156          {MOVES.map((m) => {
  157            const supported = m.codes.every((c) => {
  158              const motion = HELD[c];
  159              return !motion || limitOf[MOTION_AXIS[motion]] > 0;
  160            });
  161            const active = m.codes.every((c) => HELD[c] && state.motion[HELD[c]!]) && state.deadman;
  162                      return (
  163              <article key={m.label} className={`acard acard--loco ${active ? "acard--active" : ""} ${!supported ? "acard--off" : ""}`}>
  164                <div className="acard__thumb" aria-hidden>
  165                  {standing && <img src={standing} alt="" />}
  166                  <span className="acard__arrow">
  167                    <Icon name={m.icon} size={22} strokeWidth={2.4} />
  168                  </span>
  169                </div>
  170                <h4 className="acard__name">{m.label}</h4>
  171                <button
  172                  type="button"
  173                  className="acard__btn"
  174                  disabled={off || !supported}
  175                  aria-label={`Hold to move: ${m.label}`}
  176                  title={!supported ? "Not supported by this robot's limits" : (blockReason ?? "Hold to move; release to stop")}
  177                  {...press(m.codes)}
  178                >
  179                  <Icon name="replay" size={12} />
  180                  Hold to move
  181                </button>
  182              </article>
  183            );
  184          })}
  185          <article className={`acard acard--loco acard--stop ${state.stopLatched ? "acard--active" : ""}`}>
  186            <div className="acard__thumb" aria-hidden>
  187              {standing && <img src={standing} alt="" />}
  188              <span className="acard__arrow acard__arrow--stop">
  189                <Icon name="stop_square" size={18} strokeWidth={2.4} />
  190              </span>
  191            </div>
  192            <h4 className="acard__name">Stop</h4>
  193            <button type="button" className="acard__btn acard__btn--stop" disabled={!enabled} onClick={stop} title="STOP all motion (same as Space on the Teleop page)">
  194              <Icon name="stop_square" size={12} />
  195              Stop
  196            </button>
  197          </article>
  198        </div>
  199      </SectionFrame>
  200    );
  201  }
  202  
  203  /** What the backend answered to the last request, for the card it belongs to. */
  204  function cardResult(motions: Motions, actionId: string, requestedId: string | null) {
  205    if (requestedId !== actionId || motions.pending === actionId) return null;
  206    if (motions.requestError) return { text: `Refused: ${motions.requestError}`, tone: "error" as const };
  207    const last = motions.last;
  208    if (last?.action_id !== actionId) return null;
  209    const view = motionStateView(last.state);
  210    return { text: `${view.label}: ${last.message}`, tone: view.tone === "error" ? ("error" as const) : view.tone === "ok" ? ("ok" as const) : ("warn" as const) };
  211  }
  212  
  213  /** Head angle entry: drawn for the layout, disabled until the robot's motion path takes angles. */
  214  function HeadAngleBox({ robotId }: { robotId: string }) {
  215    const src = headPose(robotId);
  216    const why = "Not supported by the robot's motion path yet: use the head presets";
  217    return (
  218      <div className="mside" title={why}>
  219        <h3 className="mside__title">Head Angle (deg)</h3>
  220        <div className="mside__body">
  221          <div className="mside__fields">
  222            {["Pitch (Up/Down)", "Yaw (Left/Right)"].map((label) => (
  223              <label key={label} className="mside__field">
  224                <span>{label}</span>
  225                <input type="number" className="mside__input" value={0} disabled readOnly aria-label={label} />
  226                <button type="button" className="mside__step" disabled aria-label={`${label} down`}>
  227                  −
  228                </button>
  229                <button type="button" className="mside__step" disabled aria-label={`${label} up`}>
  230                  +
  231                </button>
  232              </label>
  233            ))}
  234          </div>
  235          <div className="mside__head">
  236            {src && <img src={src} alt="" />}
  237            <button type="button" className="acard__btn" disabled title={why}>
  238              <Icon name="replay" size={12} />
  239              Move
  240            </button>
  241          </div>
  242        </div>
  243        <p className="mside__note">{why}</p>
  244      </div>
  245    );
  246  }
  247  
  248  /** Trajectory management: drawn for the layout, disabled until the motion path takes a trajectory id. */
  249  function TrajectoryBox() {
  250    const why = "Not supported by the robot's motion path yet";
  251    return (
  252      <div className="mside" title={why}>
  253        <h3 className="mside__title">Trajectory Management</h3>
  254        <div className="mside__body mside__body--traj">
  255          <label className="mside__field">
  256            <span>Trajectory ID</span>
  257            <input type="number" className="mside__input" value={0} disabled readOnly aria-label="Trajectory ID" />
  258            <button type="button" className="mside__step" disabled aria-label="Trajectory ID down">
  259              −
  260            </button>
  261            <button type="button" className="mside__step" disabled aria-label="Trajectory ID up">
  262              +
  263            </button>
  264          </label>
  265          <div className="mside__status">
  266            <span>Status</span>
  267            <output className="mside__input">Unknown</output>
  268          </div>
  269        </div>
  270        <p className="mside__note">{why}</p>
  271      </div>
  272    );
  273  }
  274  
  275  /**
  276   * One catalog section: its actions as cards in one flat row (the catalog's
  277   * groups are not sub-sections), with the head-angle or trajectory box beside
  278   * the head and trajectory categories.
  279   */
  280  export function CatalogSection({
  281    n,
  282    section,
  283    catalog,
  284    motions,
  285    model,
  286    commandBlock,
  287    requestedId,
  288    onExecute,
  289  }: {
  290    n: number;
  291    section: MotionSection;
  292    catalog: MotionCatalog;
  293    motions: Motions;
  294    /** "T2": the robot model for section titles. */
  295    model: string;
  296    commandBlock: string | null;
  297    /** The action whose request result the cards show. */
  298    requestedId: string | null;
  299    onExecute: (actionId: string) => void;
  300  }) {
  301    const look = SECTION_ICON[section.key] ?? { icon: "motions" as IconName, tone: "info" };
  302    const busyWith = motions.status?.active ? motions.status.active.label : null;
  303    const side = section.key === "head" ? <HeadAngleBox robotId={catalog.robot_id} /> : section.key === "trajectory" ? <TrajectoryBox /> : null;
  304    return (
  305      <SectionFrame
  306        n={n}
  307        title={sectionTitle(section, model)}
  308        icon={look.icon}
  309        tone={look.tone}
  310        className={`msec--${section.key} ${side ? "msec--side" : ""}`}
  311      >
  312        <div className="msec__row">
  313          <div className="msec__cards" style={{ ["--cards" as string]: Math.max(section.actions.length, side ? section.actions.length : 6) }}>
  314            {section.actions.map((a) => (
  315              <ActionCard
  316                key={a.id}
  317                action={a}
  318                robotId={catalog.robot_id}
  319                pending={motions.pending === a.id}
  320                commandBlock={commandBlock}
  321                busyWith={busyWith}
  322                result={cardResult(motions, a.id, requestedId)}
  323                onExecute={() => onExecute(a.id)}
  324              />
  325            ))}
  326          </div>
  327          {side}
  328        </div>
  329      </SectionFrame>
  330    );
  331  }
  332  
  333  /** Catalog loading / error / empty states, in place of the sections. */
  334  export function CatalogState({ motions }: { motions: Motions }) {
  335    const { catalog, catalogError } = motions;
  336    if (!catalog) {
  337      return (
  338        <EmptyState
  339          tone={catalogError ? "error" : "neutral"}
  340          title={catalogError ? "Motion catalog unavailable" : "Loading motion catalog…"}
  341          description={catalogError ?? undefined}
  342        />
  343      );
  344    }
  345    return <EmptyState title="No motions in the catalog" description="The robot's motion catalog lists no supported actions." />;
  346  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { PointerEvent, ReactNode } from "react"; | Statement / continuation | Contributes import type { PointerEvent, ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { EmptyState } from "@/components/EmptyState"; | Statement / continuation | Contributes import { EmptyState } from "@/components/EmptyState"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { Icon, type IconName } from "@/components/Icon"; | Statement / continuation | Contributes import { Icon, type IconName } from "@/components/Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import type { HoldCode, KeyboardTeleop } from "@/hooks/useKeyboardTeleop"; | Statement / continuation | Contributes import type { HoldCode, KeyboardTeleop } from "@/hooks/useKeyboardTeleop"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import type { Motions } from "@/hooks/useMotions"; | Statement / continuation | Contributes import type { Motions } from "@/hooks/useMotions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import type { MotionAction, MotionCatalog, MotionCategoryKey } from "@/types/motions"; | Statement / continuation | Contributes import type { MotionAction, MotionCatalog, MotionCategoryKey } from "@/types/motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { MOTION_AXIS } from "@/utils/keyboardTeleop"; | Statement / continuation | Contributes import { MOTION_AXIS } from "@/utils/keyboardTeleop"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { headPose, locomotionPose } from "@/utils/motionPoses"; | Statement / continuation | Contributes import { headPose, locomotionPose } from "@/utils/motionPoses"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { motionStateView } from "@/utils/motionView"; | Statement / continuation | Contributes import { motionStateView } from "@/utils/motionView"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { ActionCard } from "./ActionCard"; | Statement / continuation | Contributes import { ActionCard } from "./ActionCard"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** Categories the Manipulation page serves (arms, grippers, hands): not repeated here. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | const MANIPULATION = new Set(["arms", "gripper", "dexterous_hand"]); | Assignment / declaration | Sets or initializes state with const MANIPULATION = new Set(["arms", "gripper", "dexterous_hand"]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | /** Actions shown: those the robot supports now, and trajectory steps waiting for their artifact. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | const SHOWN = new Set(["DRY_RUN", "NOT_CONFIGURED"]); | Assignment / declaration | Sets or initializes state with const SHOWN = new Set(["DRY_RUN", "NOT_CONFIGURED"]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | export interface MotionSection { | Statement / continuation | Contributes export interface MotionSection { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | key: MotionCategoryKey; | Statement / continuation | Contributes key: MotionCategoryKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | actions: MotionAction[]; | Statement / continuation | Contributes actions: MotionAction[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | * The page's sections: the catalog's own categories in catalog order, each | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | * with the actions it reports as supported (or awaiting an artifact), minus | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | * the manipulation categories. Nothing is added. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | export function motionSections(catalog: MotionCatalog): MotionSection[] { | Type, namespace or function declaration | Introduces export function motionSections(catalog: MotionCatalog): MotionSection[] {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 29 | return catalog.categories | Control transfer | Executes return catalog.categories to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | .filter((c) =&gt; !MANIPULATION.has(c.key)) | Call, signature or argument list | Uses .filter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .filter |
| 31 | .map((c) =&gt; ({ key: c.key, label: c.label, actions: catalog.actions.filter((a) =&gt; a.category === c.key && SHOWN.has(a.availability)) })) | Call, signature or argument list | Uses .map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .map |
| 32 | .filter((s) =&gt; s.actions.length &gt; 0); | Call, signature or argument list | Uses .filter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .filter |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | /** Section titles for well-known category keys; any other category keeps the catalog's label. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | function sectionTitle(section: MotionSection, model: string): string { | Call, signature or argument list | Uses sectionTitle in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sectionTitle |
| 37 | switch (section.key) { | Branch, loop or handler | Controls the following block with switch (section.key) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | case "posture": | Branch, loop or handler | Controls the following block with case "posture":. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | return "Posture / Robot Mode"; | Control transfer | Executes return "Posture / Robot Mode"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | case "builtin": | Branch, loop or handler | Controls the following block with case "builtin":. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | return `Built-in Actions (${model} Supported)`; | Control transfer | Executes return `Built-in Actions (${model} Supported)`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | case "head": | Branch, loop or handler | Controls the following block with case "head":. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | return "Head Control"; | Control transfer | Executes return "Head Control"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 | case "trajectory": | Branch, loop or handler | Controls the following block with case "trajectory":. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | return `Custom Trained Trajectory (${model} Supported)`; | Control transfer | Executes return `Custom Trained Trajectory (${model} Supported)`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | return section.label; | Control transfer | Executes return section.label; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | const SECTION_ICON: Record&lt;string, { icon: IconName; tone: string }&gt; = { | Assignment / declaration | Sets or initializes state with const SECTION_ICON: Record&lt;string, { icon: IconName; tone: string }&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | posture: { icon: "posture", tone: "mock" }, | Statement / continuation | Contributes posture: { icon: "posture", tone: "mock" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | builtin: { icon: "star", tone: "ok" }, | Statement / continuation | Contributes builtin: { icon: "star", tone: "ok" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | head: { icon: "snapshot", tone: "info" }, | Statement / continuation | Contributes head: { icon: "snapshot", tone: "info" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | trajectory: { icon: "database", tone: "warn" }, | Statement / continuation | Contributes trajectory: { icon: "database", tone: "warn" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | export function SectionFrame({ | Type, namespace or function declaration | Introduces export function SectionFrame({. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 59 | n, | Statement / continuation | Contributes n, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | title, | Statement / continuation | Contributes title, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | icon, | Statement / continuation | Contributes icon, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | tone, | Statement / continuation | Contributes tone, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | meta, | Statement / continuation | Contributes meta, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | className = "", | Assignment / declaration | Sets or initializes state with className = "",. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | children, | Statement / continuation | Contributes children, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | }: { | Statement / continuation | Contributes }: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | n: number; | Statement / continuation | Contributes n: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | title: string; | Statement / continuation | Contributes title: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | icon: IconName; | Statement / continuation | Contributes icon: IconName; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | tone: string; | Statement / continuation | Contributes tone: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | meta?: ReactNode; | Statement / continuation | Contributes meta?: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | className?: string; | Statement / continuation | Contributes className?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | children: ReactNode; | Statement / continuation | Contributes children: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | }) { | Statement / continuation | Contributes }) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 76 | &lt;section className={`msec ${className}`} aria-label={title}&gt; | Assignment / declaration | Sets or initializes state with &lt;section className={`msec ${className}`} aria-label={title}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | &lt;header className="msec__head"&gt; | Assignment / declaration | Sets or initializes state with &lt;header className="msec__head"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | &lt;span className={`msec__icon tone-${tone}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={`msec__icon tone-${tone}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | &lt;Icon name={icon} size={18} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name={icon} size={18} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;h2 className="msec__title"&gt;{`${n}. ${title}`}&lt;/h2&gt; | Assignment / declaration | Sets or initializes state with &lt;h2 className="msec__title"&gt;{`${n}. ${title}`}&lt;/h2&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | {meta && &lt;span className="msec__meta"&gt;{meta}&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {meta && &lt;span className="msec__meta"&gt;{meta}&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | &lt;/header&gt; | JSX or markup | Contributes &lt;/header&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | {children} | Statement / continuation | Contributes {children} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | &lt;/section&gt; | JSX or markup | Contributes &lt;/section&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | /** One locomotion tile: hold to move (deadman + direction through the teleop path), release to stop. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | const MOVES: { label: string; codes: HoldCode[]; icon: IconName }[] = [ | Assignment / declaration | Sets or initializes state with const MOVES: { label: string; codes: HoldCode[]; icon: IconName }[] = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | { label: "Forward", codes: ["KeyW"], icon: "arrow_up" }, | Statement / continuation | Contributes { label: "Forward", codes: ["KeyW"], icon: "arrow_up" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { label: "Backward", codes: ["KeyS"], icon: "arrow_down" }, | Statement / continuation | Contributes { label: "Backward", codes: ["KeyS"], icon: "arrow_down" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | { label: "Strafe Left", codes: ["KeyA"], icon: "arrow_left" }, | Statement / continuation | Contributes { label: "Strafe Left", codes: ["KeyA"], icon: "arrow_left" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | { label: "Strafe Right", codes: ["KeyD"], icon: "arrow_right" }, | Statement / continuation | Contributes { label: "Strafe Right", codes: ["KeyD"], icon: "arrow_right" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | { label: "Turn Left", codes: ["KeyQ"], icon: "rotate_left" }, | Statement / continuation | Contributes { label: "Turn Left", codes: ["KeyQ"], icon: "rotate_left" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | { label: "Turn Right", codes: ["KeyE"], icon: "rotate_right" }, | Statement / continuation | Contributes { label: "Turn Right", codes: ["KeyE"], icon: "rotate_right" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | { label: "Diagonal Forward Left", codes: ["KeyW", "KeyA"], icon: "arrow_up_left" }, | Statement / continuation | Contributes { label: "Diagonal Forward Left", codes: ["KeyW", "KeyA"], icon: "arrow_up_left" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | { label: "Diagonal Forward Right", codes: ["KeyW", "KeyD"], icon: "arrow_up_right" }, | Statement / continuation | Contributes { label: "Diagonal Forward Right", codes: ["KeyW", "KeyD"], icon: "arrow_up_right" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | /** The motion each key holds, and the velocity axis its limit is read from. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | const HELD: Record&lt;HoldCode, keyof KeyboardTeleop["state"]["motion"] \| null&gt; = { | Assignment / declaration | Sets or initializes state with const HELD: Record&lt;HoldCode, keyof KeyboardTeleop["state"]["motion"] \| null&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 103 | KeyW: "forward", | Statement / continuation | Contributes KeyW: "forward", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | KeyS: "backward", | Statement / continuation | Contributes KeyS: "backward", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | KeyA: "left", | Statement / continuation | Contributes KeyA: "left", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | KeyD: "right", | Statement / continuation | Contributes KeyD: "right", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | KeyQ: "rotateLeft", | Statement / continuation | Contributes KeyQ: "rotateLeft", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | KeyE: "rotateRight", | Statement / continuation | Contributes KeyE: "rotateRight", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | KeyZ: null, | Statement / continuation | Contributes KeyZ: null, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 113 | * Locomotion through the robot's teleop path (the Teleop page's path, on | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | * screen): a tile moves the robot only while it is held, at the selected | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | * preset and within the limits; release sends a zero command, Stop sends | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | * STOP. The robot's teleop path decides. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | export function LocomotionSection({ n, teleop, robotId }: { n: number; teleop: KeyboardTeleop; robotId: string }) { | Type, namespace or function declaration | Introduces export function LocomotionSection({ n, teleop, robotId }: { n: number; teleop: KeyboardTeleop; robotId: string }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 119 | const { state, blockReason, enabled, limits, hold, stop, presets } = teleop; | Assignment / declaration | Sets or initializes state with const { state, blockReason, enabled, limits, hold, stop, presets } = teleop;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | const off = !enabled \|\| (blockReason !== null && !state.stopLatched); | Assignment / declaration | Sets or initializes state with const off = !enabled \|\| (blockReason !== null && !state.stopLatched);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | const preset = presets.find((p) =&gt; p.id === state.preset); | Assignment / declaration | Sets or initializes state with const preset = presets.find((p) =&gt; p.id === state.preset);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | const limitOf = { vx: limits.vx_max, vy: limits.vy_max, vyaw: limits.vyaw_max }; | Assignment / declaration | Sets or initializes state with const limitOf = { vx: limits.vx_max, vy: limits.vy_max, vyaw: limits.vyaw_max };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | const standing = locomotionPose(robotId, false); | Assignment / declaration | Sets or initializes state with const standing = locomotionPose(robotId, false);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | const press = (codes: HoldCode[]) =&gt; ({ | Assignment / declaration | Sets or initializes state with const press = (codes: HoldCode[]) =&gt; ({. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 | onPointerDown: (e: PointerEvent&lt;HTMLButtonElement&gt;) =&gt; { | Call, signature or argument list | Uses onPointerDown: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onPointerDown: |
| 127 | e.currentTarget.setPointerCapture?.(e.pointerId); | Call, signature or argument list | Uses . in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | . |
| 128 | hold("KeyZ", true); | Call, signature or argument list | Uses hold in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | hold |
| 129 | for (const c of codes) hold(c, true); | Branch, loop or handler | Controls the following block with for (const c of codes) hold(c, true);. | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | onPointerUp: () =&gt; release(codes), | Call, signature or argument list | Uses onPointerUp: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onPointerUp: |
| 132 | onPointerCancel: () =&gt; release(codes), | Call, signature or argument list | Uses onPointerCancel: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onPointerCancel: |
| 133 | onLostPointerCapture: () =&gt; release(codes), | Call, signature or argument list | Uses onLostPointerCapture: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onLostPointerCapture: |
| 134 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | const release = (codes: HoldCode[]) =&gt; { | Assignment / declaration | Sets or initializes state with const release = (codes: HoldCode[]) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | for (const c of codes) hold(c, false); | Branch, loop or handler | Controls the following block with for (const c of codes) hold(c, false);. | Can change which calls and state updates execute. | Enclosing implementation |
| 137 | hold("KeyZ", false); | Call, signature or argument list | Uses hold in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | hold |
| 138 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 141 | &lt;SectionFrame | JSX or markup | Contributes &lt;SectionFrame to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | n={n} | Assignment / declaration | Sets or initializes state with n={n}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 143 | title="Locomotion (Walking / Moving)" | Assignment / declaration | Sets or initializes state with title="Locomotion (Walking / Moving)". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 144 | icon="locomotion" | Assignment / declaration | Sets or initializes state with icon="locomotion". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 145 | tone="active" | Assignment / declaration | Sets or initializes state with tone="active". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 | className="msec--loco" | Assignment / declaration | Sets or initializes state with className="msec--loco". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | meta={ | Assignment / declaration | Sets or initializes state with meta={. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 | &lt;span className={blockReason && !state.stopLatched ? "msec__warn" : undefined}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={blockReason && !state.stopLatched ? "msec__warn" : undefined}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 | {blockReason && !state.stopLatched | Statement / continuation | Contributes {blockReason && !state.stopLatched to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | ? blockReason | Statement / continuation | Contributes ? blockReason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | : `Hold to move · ${preset?.label ?? "Normal"} preset${preset?.velocity ? ` ${preset.velocity.vx.toFixed(2)} m/s` : ""}`} | Call, signature or argument list | Uses preset.velocity.vx.toFixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | preset.velocity.vx.toFixed |
| 152 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | &lt;div className="msec__cards msec__cards--loco"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="msec__cards msec__cards--loco"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 156 | {MOVES.map((m) =&gt; { | Call, signature or argument list | Uses MOVES.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MOVES.map |
| 157 | const supported = m.codes.every((c) =&gt; { | Assignment / declaration | Sets or initializes state with const supported = m.codes.every((c) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 158 | const motion = HELD[c]; | Assignment / declaration | Sets or initializes state with const motion = HELD[c];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 159 | return !motion \|\| limitOf[MOTION_AXIS[motion]] &gt; 0; | Control transfer | Executes return !motion \|\| limitOf[MOTION_AXIS[motion]] &gt; 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 160 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | const active = m.codes.every((c) =&gt; HELD[c] && state.motion[HELD[c]!]) && state.deadman; | Assignment / declaration | Sets or initializes state with const active = m.codes.every((c) =&gt; HELD[c] && state.motion[HELD[c]!]) && state.deadman;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 162 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 163 | &lt;article key={m.label} className={`acard acard--loco ${active ? "acard--active" : ""} ${!supported ? "acard--off" : ""}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;article key={m.label} className={`acard acard--loco ${active ? "acard--active" : ""} ${!supported ? "acard--off" : ""}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | &lt;div className="acard__thumb" aria-hidden&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="acard__thumb" aria-hidden&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 165 | {standing && &lt;img src={standing} alt="" /&gt;} | Assignment / declaration | Sets or initializes state with {standing && &lt;img src={standing} alt="" /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 166 | &lt;span className="acard__arrow"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="acard__arrow"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 167 | &lt;Icon name={m.icon} size={22} strokeWidth={2.4} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name={m.icon} size={22} strokeWidth={2.4} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 168 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;h4 className="acard__name"&gt;{m.label}&lt;/h4&gt; | Assignment / declaration | Sets or initializes state with &lt;h4 className="acard__name"&gt;{m.label}&lt;/h4&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 | type="button" | Assignment / declaration | Sets or initializes state with type="button". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 173 | className="acard__btn" | Assignment / declaration | Sets or initializes state with className="acard__btn". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 174 | disabled={off \|\| !supported} | Assignment / declaration | Sets or initializes state with disabled={off \|\| !supported}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 175 | aria-label={`Hold to move: ${m.label}`} | Assignment / declaration | Sets or initializes state with aria-label={`Hold to move: ${m.label}`}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 176 | title={!supported ? "Not supported by this robot's limits" : (blockReason ?? "Hold to move; release to stop")} | Assignment / declaration | Sets or initializes state with title={!supported ? "Not supported by this robot's limits" : (blockReason ?? "Hold to move; release to stop")}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 177 | {...press(m.codes)} | Call, signature or argument list | Uses ...press in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ...press |
| 178 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | &lt;Icon name="replay" size={12} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="replay" size={12} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 180 | Hold to move | Statement / continuation | Contributes Hold to move to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 | &lt;/article&gt; | JSX or markup | Contributes &lt;/article&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 183 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | })} | Statement / continuation | Contributes })} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | &lt;article className={`acard acard--loco acard--stop ${state.stopLatched ? "acard--active" : ""}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;article className={`acard acard--loco acard--stop ${state.stopLatched ? "acard--active" : ""}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 186 | &lt;div className="acard__thumb" aria-hidden&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="acard__thumb" aria-hidden&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 187 | {standing && &lt;img src={standing} alt="" /&gt;} | Assignment / declaration | Sets or initializes state with {standing && &lt;img src={standing} alt="" /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 188 | &lt;span className="acard__arrow acard__arrow--stop"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="acard__arrow acard__arrow--stop"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 189 | &lt;Icon name="stop_square" size={18} strokeWidth={2.4} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="stop_square" size={18} strokeWidth={2.4} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 190 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | &lt;h4 className="acard__name"&gt;Stop&lt;/h4&gt; | Assignment / declaration | Sets or initializes state with &lt;h4 className="acard__name"&gt;Stop&lt;/h4&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 193 | &lt;button type="button" className="acard__btn acard__btn--stop" disabled={!enabled} onClick={stop} title="STOP all motion (same as Space on the Teleop page)"&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="acard__btn acard__btn--stop" disabled={!enabled} onClick={stop} title="STOP all motion (same as Space on the Te…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 194 | &lt;Icon name="stop_square" size={12} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="stop_square" size={12} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 195 | Stop | Statement / continuation | Contributes Stop to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | &lt;/article&gt; | JSX or markup | Contributes &lt;/article&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 | &lt;/SectionFrame&gt; | JSX or markup | Contributes &lt;/SectionFrame&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | /** What the backend answered to the last request, for the card it belongs to. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 | function cardResult(motions: Motions, actionId: string, requestedId: string \| null) { | Call, signature or argument list | Uses cardResult in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cardResult |
| 205 | if (requestedId !== actionId \|\| motions.pending === actionId) return null; | Branch, loop or handler | Controls the following block with if (requestedId !== actionId \|\| motions.pending === actionId) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 206 | if (motions.requestError) return { text: `Refused: ${motions.requestError}`, tone: "error" as const }; | Branch, loop or handler | Controls the following block with if (motions.requestError) return { text: `Refused: ${motions.requestError}`, tone: "error" as const };. | Can change which calls and state updates execute. | Enclosing implementation |
| 207 | const last = motions.last; | Assignment / declaration | Sets or initializes state with const last = motions.last;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 208 | if (last?.action_id !== actionId) return null; | Branch, loop or handler | Controls the following block with if (last?.action_id !== actionId) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 209 | const view = motionStateView(last.state); | Assignment / declaration | Sets or initializes state with const view = motionStateView(last.state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 210 | return { text: `${view.label}: ${last.message}`, tone: view.tone === "error" ? ("error" as const) : view.tone === "ok" ? ("ok" as const) : ("warn" as const) }; | Control transfer | Executes return { text: `${view.label}: ${last.message}`, tone: view.tone === "error" ? ("error" as const) : view.tone === "ok" ? ("ok" as const) : ("war… to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | /** Head angle entry: drawn for the layout, disabled until the robot's motion path takes angles. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 214 | function HeadAngleBox({ robotId }: { robotId: string }) { | Call, signature or argument list | Uses HeadAngleBox in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadAngleBox |
| 215 | const src = headPose(robotId); | Assignment / declaration | Sets or initializes state with const src = headPose(robotId);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 216 | const why = "Not supported by the robot's motion path yet: use the head presets"; | Assignment / declaration | Sets or initializes state with const why = "Not supported by the robot's motion path yet: use the head presets";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 217 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 218 | &lt;div className="mside" title={why}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mside" title={why}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 219 | &lt;h3 className="mside__title"&gt;Head Angle (deg)&lt;/h3&gt; | Assignment / declaration | Sets or initializes state with &lt;h3 className="mside__title"&gt;Head Angle (deg)&lt;/h3&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 220 | &lt;div className="mside__body"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mside__body"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 221 | &lt;div className="mside__fields"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mside__fields"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 222 | {["Pitch (Up/Down)", "Yaw (Left/Right)"].map((label) =&gt; ( | Call, signature or argument list | Uses Pitch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Pitch |
| 223 | &lt;label key={label} className="mside__field"&gt; | Assignment / declaration | Sets or initializes state with &lt;label key={label} className="mside__field"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 224 | &lt;span&gt;{label}&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;{label}&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 225 | &lt;input type="number" className="mside__input" value={0} disabled readOnly aria-label={label} /&gt; | Assignment / declaration | Sets or initializes state with &lt;input type="number" className="mside__input" value={0} disabled readOnly aria-label={label} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 226 | &lt;button type="button" className="mside__step" disabled aria-label={`${label} down`}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="mside__step" disabled aria-label={`${label} down`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 227 | − | Statement / continuation | Contributes − to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 | &lt;button type="button" className="mside__step" disabled aria-label={`${label} up`}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="mside__step" disabled aria-label={`${label} up`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 230 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 | &lt;div className="mside__head"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mside__head"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 236 | {src && &lt;img src={src} alt="" /&gt;} | Assignment / declaration | Sets or initializes state with {src && &lt;img src={src} alt="" /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 237 | &lt;button type="button" className="acard__btn" disabled title={why}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="acard__btn" disabled title={why}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 238 | &lt;Icon name="replay" size={12} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="replay" size={12} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 239 | Move | Statement / continuation | Contributes Move to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 243 | &lt;p className="mside__note"&gt;{why}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="mside__note"&gt;{why}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 244 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | /** Trajectory management: drawn for the layout, disabled until the motion path takes a trajectory id. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | function TrajectoryBox() { | Call, signature or argument list | Uses TrajectoryBox in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TrajectoryBox |
| 250 | const why = "Not supported by the robot's motion path yet"; | Assignment / declaration | Sets or initializes state with const why = "Not supported by the robot's motion path yet";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 251 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 252 | &lt;div className="mside" title={why}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mside" title={why}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 253 | &lt;h3 className="mside__title"&gt;Trajectory Management&lt;/h3&gt; | Assignment / declaration | Sets or initializes state with &lt;h3 className="mside__title"&gt;Trajectory Management&lt;/h3&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 254 | &lt;div className="mside__body mside__body--traj"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mside__body mside__body--traj"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 255 | &lt;label className="mside__field"&gt; | Assignment / declaration | Sets or initializes state with &lt;label className="mside__field"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 256 | &lt;span&gt;Trajectory ID&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;Trajectory ID&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 257 | &lt;input type="number" className="mside__input" value={0} disabled readOnly aria-label="Trajectory ID" /&gt; | Assignment / declaration | Sets or initializes state with &lt;input type="number" className="mside__input" value={0} disabled readOnly aria-label="Trajectory ID" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 258 | &lt;button type="button" className="mside__step" disabled aria-label="Trajectory ID down"&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="mside__step" disabled aria-label="Trajectory ID down"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 259 | − | Statement / continuation | Contributes − to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 | &lt;button type="button" className="mside__step" disabled aria-label="Trajectory ID up"&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="mside__step" disabled aria-label="Trajectory ID up"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 262 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 264 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 265 | &lt;div className="mside__status"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mside__status"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 266 | &lt;span&gt;Status&lt;/span&gt; | JSX or markup | Contributes &lt;span&gt;Status&lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 267 | &lt;output className="mside__input"&gt;Unknown&lt;/output&gt; | Assignment / declaration | Sets or initializes state with &lt;output className="mside__input"&gt;Unknown&lt;/output&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 268 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 269 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 270 | &lt;p className="mside__note"&gt;{why}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="mside__note"&gt;{why}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 271 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 272 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 | * One catalog section: its actions as cards in one flat row (the catalog's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 | * groups are not sub-sections), with the head-angle or trajectory box beside | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 | * the head and trajectory categories. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 279 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 280 | export function CatalogSection({ | Type, namespace or function declaration | Introduces export function CatalogSection({. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 281 | n, | Statement / continuation | Contributes n, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | section, | Statement / continuation | Contributes section, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | catalog, | Statement / continuation | Contributes catalog, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | motions, | Statement / continuation | Contributes motions, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | model, | Statement / continuation | Contributes model, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | commandBlock, | Statement / continuation | Contributes commandBlock, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | requestedId, | Statement / continuation | Contributes requestedId, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | onExecute, | Statement / continuation | Contributes onExecute, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | }: { | Statement / continuation | Contributes }: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | n: number; | Statement / continuation | Contributes n: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | section: MotionSection; | Statement / continuation | Contributes section: MotionSection; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | catalog: MotionCatalog; | Statement / continuation | Contributes catalog: MotionCatalog; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | motions: Motions; | Statement / continuation | Contributes motions: Motions; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | /** "T2": the robot model for section titles. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 295 | model: string; | Statement / continuation | Contributes model: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | commandBlock: string \| null; | Statement / continuation | Contributes commandBlock: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | /** The action whose request result the cards show. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 298 | requestedId: string \| null; | Statement / continuation | Contributes requestedId: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | onExecute: (actionId: string) =&gt; void; | Call, signature or argument list | Uses onExecute: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onExecute: |
| 300 | }) { | Statement / continuation | Contributes }) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | const look = SECTION_ICON[section.key] ?? { icon: "motions" as IconName, tone: "info" }; | Assignment / declaration | Sets or initializes state with const look = SECTION_ICON[section.key] ?? { icon: "motions" as IconName, tone: "info" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 302 | const busyWith = motions.status?.active ? motions.status.active.label : null; | Assignment / declaration | Sets or initializes state with const busyWith = motions.status?.active ? motions.status.active.label : null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 303 | const side = section.key === "head" ? &lt;HeadAngleBox robotId={catalog.robot_id} /&gt; : section.key === "trajectory" ? &lt;TrajectoryBox /&gt; : null; | Assignment / declaration | Sets or initializes state with const side = section.key === "head" ? &lt;HeadAngleBox robotId={catalog.robot_id} /&gt; : section.key === "trajectory" ? &lt;TrajectoryBox /&gt; : null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 304 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 305 | &lt;SectionFrame | JSX or markup | Contributes &lt;SectionFrame to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 306 | n={n} | Assignment / declaration | Sets or initializes state with n={n}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 307 | title={sectionTitle(section, model)} | Assignment / declaration | Sets or initializes state with title={sectionTitle(section, model)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 308 | icon={look.icon} | Assignment / declaration | Sets or initializes state with icon={look.icon}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 309 | tone={look.tone} | Assignment / declaration | Sets or initializes state with tone={look.tone}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 310 | className={`msec--${section.key} ${side ? "msec--side" : ""}`} | Assignment / declaration | Sets or initializes state with className={`msec--${section.key} ${side ? "msec--side" : ""}`}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 311 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | &lt;div className="msec__row"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="msec__row"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 313 | &lt;div className="msec__cards" style={{ ["--cards" as string]: Math.max(section.actions.length, side ? section.actions.length : 6) }}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="msec__cards" style={{ ["--cards" as string]: Math.max(section.actions.length, side ? section.actions.length : 6) }}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 314 | {section.actions.map((a) =&gt; ( | Call, signature or argument list | Uses section.actions.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | section.actions.map |
| 315 | &lt;ActionCard | JSX or markup | Contributes &lt;ActionCard to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 316 | key={a.id} | Assignment / declaration | Sets or initializes state with key={a.id}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 317 | action={a} | Assignment / declaration | Sets or initializes state with action={a}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 318 | robotId={catalog.robot_id} | Assignment / declaration | Sets or initializes state with robotId={catalog.robot_id}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 319 | pending={motions.pending === a.id} | Assignment / declaration | Sets or initializes state with pending={motions.pending === a.id}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 320 | commandBlock={commandBlock} | Assignment / declaration | Sets or initializes state with commandBlock={commandBlock}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 321 | busyWith={busyWith} | Assignment / declaration | Sets or initializes state with busyWith={busyWith}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 322 | result={cardResult(motions, a.id, requestedId)} | Assignment / declaration | Sets or initializes state with result={cardResult(motions, a.id, requestedId)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 323 | onExecute={() =&gt; onExecute(a.id)} | Assignment / declaration | Sets or initializes state with onExecute={() =&gt; onExecute(a.id)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 324 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 327 | {side} | Statement / continuation | Contributes {side} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 329 | &lt;/SectionFrame&gt; | JSX or markup | Contributes &lt;/SectionFrame&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 330 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | /** Catalog loading / error / empty states, in place of the sections. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 334 | export function CatalogState({ motions }: { motions: Motions }) { | Type, namespace or function declaration | Introduces export function CatalogState({ motions }: { motions: Motions }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 335 | const { catalog, catalogError } = motions; | Assignment / declaration | Sets or initializes state with const { catalog, catalogError } = motions;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 336 | if (!catalog) { | Branch, loop or handler | Controls the following block with if (!catalog) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 337 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 338 | &lt;EmptyState | JSX or markup | Contributes &lt;EmptyState to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 339 | tone={catalogError ? "error" : "neutral"} | Assignment / declaration | Sets or initializes state with tone={catalogError ? "error" : "neutral"}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 340 | title={catalogError ? "Motion catalog unavailable" : "Loading motion catalog…"} | Assignment / declaration | Sets or initializes state with title={catalogError ? "Motion catalog unavailable" : "Loading motion catalog…"}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 341 | description={catalogError ?? undefined} | Assignment / declaration | Sets or initializes state with description={catalogError ?? undefined}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 342 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 345 | return &lt;EmptyState title="No motions in the catalog" description="The robot's motion catalog lists no supported actions." /&gt;; | Control transfer | Executes return &lt;EmptyState title="No motions in the catalog" description="The robot's motion catalog lists no supported actions." /&gt;; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 346 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3fa34464c385ae"></a>

#### 10.480 Booster_T2/dashboard/frontend/src/components/motions/RobotModelPanel.tsx

- Package and format — · tsx · browser / Node.js build. 74 lines.
- Role RobotModelPanel — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { Icon } from "@/components/Icon";
    2  import type { LiveView } from "@/hooks/useLiveView";
    3  import { useRobotSensors } from "@/hooks/useRobotSensors";
    4  import type { DashboardSnapshot } from "@/types/api";
    5  import { fixed } from "@/utils/format";
    6  import type { ModelView } from "@/utils/robotMedia";
    7  import { titleLabel } from "@/utils/status";
    8  
    9  /** Battery changes slowly; the Sensors page reads the full set faster. */
   10  const SENSOR_POLL_MS = 2000;
   11  const NOT_REPORTED = "Not reported";
   12  
   13  function uptime(seconds: number | null | undefined): string | null {
   14    if (seconds == null) return null;
   15    const s = Math.floor(seconds);
   16    const pad = (n: number) => String(n).padStart(2, "0");
   17    return `${pad(Math.floor(s / 3600))}:${pad(Math.floor((s % 3600) / 60))}:${pad(s % 60)}`;
   18  }
   19  
   20  /**
   21   * Robot model (its render from `robotModelViews`; Booster T2: from its
   22   * official URDF) with the robot's information as reported: mode and uptime
   23   * from the live telemetry, battery from its sensors. A value the robot does
   24   * not report says so.
   25   */
   26  export function RobotModelPanel({
   27    robotName,
   28    views,
   29    snap,
   30    view,
   31  }: {
   32    robotName: string;
   33    views: ModelView[];
   34    snap: DashboardSnapshot | null;
   35    view: LiveView;
   36  }) {
   37    const render = views[0]!;
   38    const sensors = useRobotSensors(true, SENSOR_POLL_MS);
   39    const percent = sensors.snapshot?.battery.values?.percent ?? null;
   40    const fresh = snap && !view.frozen ? snap : null;
   41    const mode = fresh?.robot.robot_mode ?? fresh?.robot_state.mode ?? null;
   42  
   43    const info: { label: string; value: string; title?: string }[] = [
   44      { label: "Model", value: robotName },
   45      { label: "Mode", value: mode ? titleLabel(mode) : NOT_REPORTED },
   46      { label: "Battery", value: percent === null ? NOT_REPORTED : `${fixed(percent, 0)} %`, title: percent === null ? sensors.snapshot?.battery.reason : undefined },
   47      { label: "Uptime", value: uptime(fresh?.robot.uptime_s) ?? NOT_REPORTED },
   48    ];
   49  
   50    return (
   51      <section className="mmodel ma-model" aria-label="Robot Model">
   52        <h2 className="mmodel__title">
   53          <Icon name="cameras" size={17} />
   54          Robot Model
   55        </h2>
   56        <span className="mmodel__name">{robotName}</span>
   57        <figure className="mmodel__figure">
   58          <img src={render.src} alt={`${robotName} ${render.label.toLowerCase()} rendered from its model`} />
   59          <span className="mmodel__floor" aria-hidden />
   60        </figure>
   61        <section className="mmodel__info" aria-label="Robot information">
   62          <h3 className="mmodel__info-title">Robot Information</h3>
   63          <dl>
   64            {info.map((row) => (
   65              <div key={row.label} title={row.title}>
   66                <dt>{row.label}</dt>
   67                <dd>{row.value}</dd>
   68              </div>
   69            ))}
   70          </dl>
   71        </section>
   72      </section>
   73    );
   74  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { Icon } from "@/components/Icon"; | Statement / continuation | Contributes import { Icon } from "@/components/Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import type { LiveView } from "@/hooks/useLiveView"; | Statement / continuation | Contributes import type { LiveView } from "@/hooks/useLiveView"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { useRobotSensors } from "@/hooks/useRobotSensors"; | Statement / continuation | Contributes import { useRobotSensors } from "@/hooks/useRobotSensors"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import type { DashboardSnapshot } from "@/types/api"; | Statement / continuation | Contributes import type { DashboardSnapshot } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import { fixed } from "@/utils/format"; | Statement / continuation | Contributes import { fixed } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import type { ModelView } from "@/utils/robotMedia"; | Statement / continuation | Contributes import type { ModelView } from "@/utils/robotMedia"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { titleLabel } from "@/utils/status"; | Statement / continuation | Contributes import { titleLabel } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | /** Battery changes slowly; the Sensors page reads the full set faster. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | const SENSOR_POLL_MS = 2000; | Assignment / declaration | Sets or initializes state with const SENSOR_POLL_MS = 2000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | const NOT_REPORTED = "Not reported"; | Assignment / declaration | Sets or initializes state with const NOT_REPORTED = "Not reported";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | function uptime(seconds: number \| null \| undefined): string \| null { | Call, signature or argument list | Uses uptime in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | uptime |
| 14 | if (seconds == null) return null; | Branch, loop or handler | Controls the following block with if (seconds == null) return null;. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | const s = Math.floor(seconds); | Assignment / declaration | Sets or initializes state with const s = Math.floor(seconds);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | const pad = (n: number) =&gt; String(n).padStart(2, "0"); | Assignment / declaration | Sets or initializes state with const pad = (n: number) =&gt; String(n).padStart(2, "0");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | return `${pad(Math.floor(s / 3600))}:${pad(Math.floor((s % 3600) / 60))}:${pad(s % 60)}`; | Control transfer | Executes return `${pad(Math.floor(s / 3600))}:${pad(Math.floor((s % 3600) / 60))}:${pad(s % 60)}`; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * Robot model (its render from `robotModelViews`; Booster T2: from its | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * official URDF) with the robot's information as reported: mode and uptime | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * from the live telemetry, battery from its sensors. A value the robot does | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | * not report says so. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | export function RobotModelPanel({ | Type, namespace or function declaration | Introduces export function RobotModelPanel({. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 27 | robotName, | Statement / continuation | Contributes robotName, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | views, | Statement / continuation | Contributes views, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | snap, | Statement / continuation | Contributes snap, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | view, | Statement / continuation | Contributes view, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | }: { | Statement / continuation | Contributes }: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | robotName: string; | Statement / continuation | Contributes robotName: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | views: ModelView[]; | Statement / continuation | Contributes views: ModelView[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | snap: DashboardSnapshot \| null; | Statement / continuation | Contributes snap: DashboardSnapshot \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | view: LiveView; | Statement / continuation | Contributes view: LiveView; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | }) { | Statement / continuation | Contributes }) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | const render = views[0]!; | Assignment / declaration | Sets or initializes state with const render = views[0]!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | const sensors = useRobotSensors(true, SENSOR_POLL_MS); | Assignment / declaration | Sets or initializes state with const sensors = useRobotSensors(true, SENSOR_POLL_MS);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | const percent = sensors.snapshot?.battery.values?.percent ?? null; | Assignment / declaration | Sets or initializes state with const percent = sensors.snapshot?.battery.values?.percent ?? null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | const fresh = snap && !view.frozen ? snap : null; | Assignment / declaration | Sets or initializes state with const fresh = snap && !view.frozen ? snap : null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | const mode = fresh?.robot.robot_mode ?? fresh?.robot_state.mode ?? null; | Assignment / declaration | Sets or initializes state with const mode = fresh?.robot.robot_mode ?? fresh?.robot_state.mode ?? null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | const info: { label: string; value: string; title?: string }[] = [ | Assignment / declaration | Sets or initializes state with const info: { label: string; value: string; title?: string }[] = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | { label: "Model", value: robotName }, | Statement / continuation | Contributes { label: "Model", value: robotName }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | { label: "Mode", value: mode ? titleLabel(mode) : NOT_REPORTED }, | Call, signature or argument list | Uses titleLabel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | titleLabel |
| 46 | { label: "Battery", value: percent === null ? NOT_REPORTED : `${fixed(percent, 0)} %`, title: percent === null ? sensors.snapshot?.battery.reason : undefined }, | Call, signature or argument list | Uses fixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | fixed |
| 47 | { label: "Uptime", value: uptime(fresh?.robot.uptime_s) ?? NOT_REPORTED }, | Call, signature or argument list | Uses uptime in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | uptime |
| 48 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | &lt;section className="mmodel ma-model" aria-label="Robot Model"&gt; | Assignment / declaration | Sets or initializes state with &lt;section className="mmodel ma-model" aria-label="Robot Model"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | &lt;h2 className="mmodel__title"&gt; | Assignment / declaration | Sets or initializes state with &lt;h2 className="mmodel__title"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | &lt;Icon name="cameras" size={17} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="cameras" size={17} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | Robot Model | Statement / continuation | Contributes Robot Model to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;/h2&gt; | JSX or markup | Contributes &lt;/h2&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;span className="mmodel__name"&gt;{robotName}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mmodel__name"&gt;{robotName}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | &lt;figure className="mmodel__figure"&gt; | Assignment / declaration | Sets or initializes state with &lt;figure className="mmodel__figure"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | &lt;img src={render.src} alt={`${robotName} ${render.label.toLowerCase()} rendered from its model`} /&gt; | Assignment / declaration | Sets or initializes state with &lt;img src={render.src} alt={`${robotName} ${render.label.toLowerCase()} rendered from its model`} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;span className="mmodel__floor" aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mmodel__floor" aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | &lt;/figure&gt; | JSX or markup | Contributes &lt;/figure&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;section className="mmodel__info" aria-label="Robot information"&gt; | Assignment / declaration | Sets or initializes state with &lt;section className="mmodel__info" aria-label="Robot information"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | &lt;h3 className="mmodel__info-title"&gt;Robot Information&lt;/h3&gt; | Assignment / declaration | Sets or initializes state with &lt;h3 className="mmodel__info-title"&gt;Robot Information&lt;/h3&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;dl&gt; | JSX or markup | Contributes &lt;dl&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | {info.map((row) =&gt; ( | Call, signature or argument list | Uses info.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | info.map |
| 65 | &lt;div key={row.label} title={row.title}&gt; | Assignment / declaration | Sets or initializes state with &lt;div key={row.label} title={row.title}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | &lt;dt&gt;{row.label}&lt;/dt&gt; | JSX or markup | Contributes &lt;dt&gt;{row.label}&lt;/dt&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | &lt;dd&gt;{row.value}&lt;/dd&gt; | JSX or markup | Contributes &lt;dd&gt;{row.value}&lt;/dd&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | &lt;/dl&gt; | JSX or markup | Contributes &lt;/dl&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;/section&gt; | JSX or markup | Contributes &lt;/section&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;/section&gt; | JSX or markup | Contributes &lt;/section&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-fc5abaac6c989d"></a>

#### 10.481 Booster_T2/dashboard/frontend/src/components/navigation/MappingPanels.tsx

- Package and format — · tsx · browser / Node.js build. 284 lines.
- Role MappingPanels — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { useState, type FormEvent, type ReactNode } from "react";
    2  import { Icon } from "@/components/Icon";
    3  import { Panel } from "@/components/Panel";
    4  import { StatusBadge } from "@/components/StatusBadge";
    5  import { StatusDot } from "@/components/StatusDot";
    6  import type { RobotMappingView } from "@/hooks/useRobotMapping";
    7  import type { MappingInputState, MappingState, MappingStatus, OdometryStatus, SavedMap } from "@/types/mapping";
    8  import { EMPTY, fixed, formatDuration } from "@/utils/format";
    9  import type { Tone } from "@/utils/status";
   10  
   11  export const STATE_TONE: Record<MappingState, Tone> = {
   12    UNAVAILABLE: "neutral",
   13    IDLE: "neutral",
   14    STARTING: "info",
   15    MAPPING: "ok",
   16    STOPPING: "warn",
   17    ERROR: "error",
   18  };
   19  const INPUT_TONE: Record<MappingInputState, Tone> = { OK: "ok", WAITING: "neutral", WARNING: "warn", MISSING: "error" };
   20  const INPUT_LABEL: Record<MappingInputState, string> = { OK: "OK", WAITING: "Waiting", WARNING: "Check", MISSING: "Missing" };
   21  const TRACKING_TONE: Record<OdometryStatus["tracking"], Tone> = { OK: "ok", LOST: "error", WAITING: "neutral" };
   22  /** The backend's map name rule (letters, digits, spaces, - _ . ; at most 40). */
   23  export const MAP_NAME = /^[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}$/;
   24  
   25  /** Whole degrees from radians, never "-0°". */
   26  const deg = (radians: number | null | undefined) => (radians === null || radians === undefined ? EMPTY : `${fixed((radians * 180) / Math.PI, 0)}°`);
   27  const confirmed = (question: string) => typeof window === "undefined" || window.confirm(question);
   28  
   29  function Rows({ rows }: { rows: [string, ReactNode][] }) {
   30    return (
   31      <dl className="maprows">
   32        {rows.map(([k, v]) => (
   33          <div key={k}>
   34            <dt>{k}</dt>
   35            <dd>{v}</dd>
   36          </div>
   37        ))}
   38      </dl>
   39    );
   40  }
   41  
   42  function workingMap(status: MappingStatus): string {
   43    const db = status.database;
   44    if (!db?.exists) return "No working map yet";
   45    const size = db.size_mb !== null ? `${fixed(db.size_mb, 1)} MB` : "";
   46    const saved = db.unsaved ? "not saved" : db.loaded_from ? `saved as “${db.loaded_from}”` : "saved";
   47    return [size, saved].filter(Boolean).join(" · ");
   48  }
   49  
   50  /** Start a new map, continue the working one, stop (RTAB-Map writes its database), save the stopped map. */
   51  export function MappingControlPanel({ status, view }: { status: MappingStatus; view: RobotMappingView }) {
   52    const [name, setName] = useState("");
   53    const busy = view.pending !== null;
   54    const db = status.database;
   55    const nameOk = MAP_NAME.test(name) && name.trim() === name;
   56    const startNew = () => {
   57      if (db?.exists && db.unsaved && !confirmed("The working map is not saved. Start a new map and discard it?")) return;
   58      view.start("new");
   59    };
   60    const save = (event: FormEvent) => {
   61      event.preventDefault();
   62      if (!nameOk || !status.can_save || busy) return;
   63      view.save(name);
   64      setName("");
   65    };
   66    const running = status.state === "STARTING" || status.state === "MAPPING" || status.state === "STOPPING";
   67    const lines = status.log;
   68    return (
   69      <Panel
   70        title="Mapping"
   71        icon="map_pin"
   72        className="na-ctl"
   73        bodyClassName="mapctl"
   74        meta={<StatusBadge state={status.state} tone={STATE_TONE[status.state]} label={status.state} size="sm" />}
   75      >
   76        <p className={`mapctl__detail${status.state === "ERROR" ? " mapctl__detail--error" : ""}`}>{status.detail}</p>
   77        {running && (
   78          <p className="mapctl__facts mono">
   79            {[
   80              status.mode === "continue" ? (db?.loaded_from ? `Continuing “${db.loaded_from}”` : "Continuing the working map") : "New map",
   81              `running ${formatDuration(status.elapsed_s)}`,
   82              status.cpu_percent !== null ? `CPU ${fixed(status.cpu_percent, 0)} % of a core` : null,
   83            ]
   84              .filter(Boolean)
   85              .join(" · ")}
   86          </p>
   87        )}
   88        <div className="mapctl__actions">
   89          <button type="button" className="btn btn--primary" disabled={!status.can_start || busy} onClick={startNew}>
   90            <Icon name="map_pin" size={15} /> Start New Map
   91          </button>
   92          <button
   93            type="button"
   94            className="btn"
   95            disabled={!status.can_start || !db?.exists || busy}
   96            onClick={() => view.start("continue")}
   97            title="Extend the working map: RTAB-Map joins the new session to it when it recognises a mapped place"
   98          >
   99            Continue Map
  100          </button>
  101          <button type="button" className="btn btn--danger" disabled={!status.can_stop || busy} onClick={view.stop}>
  102            <Icon name="stop_square" size={15} /> Stop
  103          </button>
  104        </div>
  105        <p className="mapctl__db">
  106          <span className="muted">Working map</span> {workingMap(status)}
  107        </p>
  108        <form className="mapctl__save" onSubmit={save}>
  109          <input
  110            className="input input--sm"
  111            value={name}
  112            maxLength={40}
  113            placeholder="Map name"
  114            aria-label="Map name"
  115            disabled={!status.can_save}
  116            onChange={(e) => setName(e.target.value)}
  117          />
  118          <button
  119            type="submit"
  120            className="btn btn--sm"
  121            disabled={!status.can_save || !nameOk || busy}
  122            title={status.can_save ? "Save the working map under this name" : "Stop mapping to save (RTAB-Map writes its database when it stops)"}
  123          >
  124            <Icon name="database" size={14} /> Save Map
  125          </button>
  126        </form>
  127        {view.actionError && (
  128          <p className="mapctl__error" role="alert">
  129            {view.actionError}
  130          </p>
  131        )}
  132        {lines.length > 0 && (
  133          <details className="mapctl__log" open={status.state === "ERROR"}>
  134            <summary>{`RTAB-Map messages (${lines.length})`}</summary>
  135            <ol className="mono">
  136              {lines.slice(-12).map((line, i) => (
  137                <li key={i} title={line}>
  138                  {line}
  139                </li>
  140              ))}
  141            </ol>
  142          </details>
  143        )}
  144      </Panel>
  145    );
  146  }
  147  
  148  /** What mapping reads: the head colour and depth images, camera info, IMU, the camera's TF and the robot's clock. */
  149  export function MappingInputsPanel({ status }: { status: MappingStatus }) {
  150    const ok = status.inputs.filter((i) => i.state === "OK").length;
  151    const missing = status.inputs.some((i) => i.state === "MISSING");
  152    return (
  153      <Panel
  154        title="Inputs"
  155        icon="cameras"
  156        className="na-inp"
  157        meta={
  158          status.inputs.length > 0 && (
  159            <StatusDot state={null} tone={missing ? "error" : ok === status.inputs.length ? "ok" : "neutral"} label={`${ok} of ${status.inputs.length} OK`} strong />
  160          )
  161        }
  162      >
  163        {status.inputs.length === 0 ? (
  164          <p className="muted">{status.detail}</p>
  165        ) : (
  166          <ul className="mapin">
  167            {status.inputs.map((input, i) => (
  168              <li key={`${input.key}${i}`} className="mapin__row">
  169                <StatusDot state={null} tone={INPUT_TONE[input.state]} label={input.label} title={INPUT_LABEL[input.state]} />
  170                <span className="mapin__value mono">{input.value ?? INPUT_LABEL[input.state]}</span>
  171                {input.source && (
  172                  <span className="mapin__source mono" title={input.source}>
  173                    {input.source}
  174                  </span>
  175                )}
  176                {input.detail && (
  177                  <span className="mapin__detail muted" title={input.detail}>
  178                    {input.detail}
  179                  </span>
  180                )}
  181              </li>
  182            ))}
  183          </ul>
  184        )}
  185      </Panel>
  186    );
  187  }
  188  
  189  /** Visual odometry, the SLAM graph and the robot's pose in the map. */
  190  export function SlamPanel({ status }: { status: MappingStatus }) {
  191    const o = status.odometry;
  192    const s = status.slam;
  193    const p = status.pose;
  194    const b = status.body;
  195    return (
  196      <Panel
  197        title="SLAM"
  198        icon="pipeline"
  199        className="na-slam"
  200        meta={o && <StatusBadge state={o.tracking} tone={TRACKING_TONE[o.tracking]} label={o.tracking === "OK" ? "TRACKING" : o.tracking} size="sm" />}
  201      >
  202        <Rows
  203          rows={[
  204            ["Odometry", <span key="o" className="mono">{o?.rate_hz ? `${fixed(o.rate_hz, 0)} Hz · ${fixed(o.time_ms, 0)} ms` : EMPTY}</span>],
  205            ["Features", <span key="f" className="mono">{o?.inliers != null ? `${o.inliers} inliers / ${o.features ?? EMPTY}` : EMPTY}</span>],
  206            ["Graph nodes", <span key="n" className="mono">{s?.nodes != null ? `${s.nodes}${s.working_memory != null ? ` (${s.working_memory} in memory)` : ""}` : EMPTY}</span>],
  207            ["Loop closures", <span key="l" className="mono">{s ? `${s.loop_closures}${s.last_loop_id ? ` (last with node ${s.last_loop_id})` : ""}` : EMPTY}</span>],
  208            ["Map update", <span key="u" className="mono">{s?.time_ms != null ? `${fixed(s.time_ms, 0)} ms · ${fixed(s.rate_hz, 0)} Hz` : EMPTY}</span>],
  209            ["Trajectory", <span key="t" className="mono">{s?.path_length_m != null ? `${fixed(s.path_length_m, 1)} m` : EMPTY}</span>],
  210            ["Pose (map)", <span key="p" className="mono">{p ? `x ${fixed(p.x)} · y ${fixed(p.y)} m · ${deg(p.yaw)}` : EMPTY}</span>],
  211            ["Trunk height", <span key="h" className="mono">{b?.height_m != null ? `${fixed(b.height_m)} m` : EMPTY}</span>],
  212            ["Head", <span key="hd" className="mono">{b?.head_yaw != null ? `yaw ${deg(b.head_yaw)} · pitch ${deg(b.head_pitch)}` : EMPTY}</span>],
  213            ["Odometry lost", <span key="lo" className="mono">{o ? `${o.lost_events}×` : EMPTY}</span>],
  214          ]}
  215        />
  216      </Panel>
  217    );
  218  }
  219  
  220  function savedFacts(map: SavedMap): string {
  221    const date = map.created_ms ? new Date(map.created_ms).toLocaleString(undefined, { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" }) : "";
  222    const size = map.width && map.height && map.resolution_m ? `${fixed(map.width * map.resolution_m, 1)} × ${fixed(map.height * map.resolution_m, 1)} m` : "";
  223    return [date, size, map.nodes != null ? `${map.nodes} nodes` : "", `${fixed(map.size_mb, 1)} MB`].filter(Boolean).join(" · ");
  224  }
  225  
  226  /** Saved maps: preview one on the map, continue mapping it, or delete it. */
  227  export function SavedMapsPanel({
  228    status,
  229    view,
  230    preview,
  231    onPreview,
  232  }: {
  233    status: MappingStatus;
  234    view: RobotMappingView;
  235    preview: string | null;
  236    onPreview: (name: string | null) => void;
  237  }) {
  238    const busy = view.pending !== null;
  239    const continueFrom = (name: string) => {
  240      if (status.database?.exists && status.database.unsaved && !confirmed(`The working map is not saved. Replace it with “${name}”?`)) return;
  241      onPreview(null);
  242      view.start("continue", name);
  243    };
  244    const remove = (name: string) => {
  245      if (!confirmed(`Delete the saved map “${name}”? This cannot be undone.`)) return;
  246      if (preview === name) onPreview(null);
  247      view.remove(name);
  248    };
  249    return (
  250      <Panel title="Saved Maps" icon="database" className="na-maps" meta={<span className="muted">{`${status.maps.length} saved`}</span>}>
  251        {status.maps.length === 0 ? (
  252          <p className="muted">No saved maps yet: stop mapping, name the map and save it.</p>
  253        ) : (
  254          <ul className="mapsaved">
  255            {status.maps.map((map) => (
  256              <li key={map.name} className={`mapsaved__row${preview === map.name ? " mapsaved__row--on" : ""}`}>
  257                <div className="mapsaved__text">
  258                  <strong>{map.name}</strong>
  259                  <span className="muted">{savedFacts(map)}</span>
  260                </div>
  261                <div className="mapsaved__actions">
  262                  <button
  263                    type="button"
  264                    className={`btn btn--sm btn--ghost${preview === map.name ? " btn--on" : ""}`}
  265                    aria-pressed={preview === map.name}
  266                    onClick={() => onPreview(preview === map.name ? null : map.name)}
  267                    disabled={!map.grid_url}
  268                  >
  269                    View
  270                  </button>
  271                  <button type="button" className="btn btn--sm" disabled={!status.can_start || busy} onClick={() => continueFrom(map.name)}>
  272                    Continue
  273                  </button>
  274                  <button type="button" className="btn btn--sm btn--ghost" disabled={busy} onClick={() => remove(map.name)} aria-label={`Delete ${map.name}`}>
  275                    <Icon name="eraser" size={14} />
  276                  </button>
  277                </div>
  278              </li>
  279            ))}
  280          </ul>
  281        )}
  282      </Panel>
  283    );
  284  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { useState, type FormEvent, type ReactNode } from "react"; | Statement / continuation | Contributes import { useState, type FormEvent, type ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Icon } from "@/components/Icon"; | Statement / continuation | Contributes import { Icon } from "@/components/Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { Panel } from "@/components/Panel"; | Statement / continuation | Contributes import { Panel } from "@/components/Panel"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { StatusBadge } from "@/components/StatusBadge"; | Statement / continuation | Contributes import { StatusBadge } from "@/components/StatusBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import { StatusDot } from "@/components/StatusDot"; | Statement / continuation | Contributes import { StatusDot } from "@/components/StatusDot"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import type { RobotMappingView } from "@/hooks/useRobotMapping"; | Statement / continuation | Contributes import type { RobotMappingView } from "@/hooks/useRobotMapping"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { MappingInputState, MappingState, MappingStatus, OdometryStatus, SavedMap } from "@/types/mapping"; | Statement / continuation | Contributes import type { MappingInputState, MappingState, MappingStatus, OdometryStatus, SavedMap } from "@/types/mapping"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { EMPTY, fixed, formatDuration } from "@/utils/format"; | Statement / continuation | Contributes import { EMPTY, fixed, formatDuration } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { Tone } from "@/utils/status"; | Statement / continuation | Contributes import type { Tone } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | export const STATE_TONE: Record&lt;MappingState, Tone&gt; = { | Assignment / declaration | Sets or initializes state with export const STATE_TONE: Record&lt;MappingState, Tone&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | UNAVAILABLE: "neutral", | Statement / continuation | Contributes UNAVAILABLE: "neutral", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | IDLE: "neutral", | Statement / continuation | Contributes IDLE: "neutral", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | STARTING: "info", | Statement / continuation | Contributes STARTING: "info", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | MAPPING: "ok", | Statement / continuation | Contributes MAPPING: "ok", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | STOPPING: "warn", | Statement / continuation | Contributes STOPPING: "warn", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ERROR: "error", | Statement / continuation | Contributes ERROR: "error", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | const INPUT_TONE: Record&lt;MappingInputState, Tone&gt; = { OK: "ok", WAITING: "neutral", WARNING: "warn", MISSING: "error" }; | Assignment / declaration | Sets or initializes state with const INPUT_TONE: Record&lt;MappingInputState, Tone&gt; = { OK: "ok", WAITING: "neutral", WARNING: "warn", MISSING: "error" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | const INPUT_LABEL: Record&lt;MappingInputState, string&gt; = { OK: "OK", WAITING: "Waiting", WARNING: "Check", MISSING: "Missing" }; | Assignment / declaration | Sets or initializes state with const INPUT_LABEL: Record&lt;MappingInputState, string&gt; = { OK: "OK", WAITING: "Waiting", WARNING: "Check", MISSING: "Missing" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | const TRACKING_TONE: Record&lt;OdometryStatus["tracking"], Tone&gt; = { OK: "ok", LOST: "error", WAITING: "neutral" }; | Assignment / declaration | Sets or initializes state with const TRACKING_TONE: Record&lt;OdometryStatus["tracking"], Tone&gt; = { OK: "ok", LOST: "error", WAITING: "neutral" };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | /** The backend's map name rule (letters, digits, spaces, - _ . ; at most 40). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | export const MAP_NAME = /^[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}$/; | Assignment / declaration | Sets or initializes state with export const MAP_NAME = /^[A-Za-z0-9][A-Za-z0-9 _.-]{0,39}$/;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | /** Whole degrees from radians, never "-0°". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | const deg = (radians: number \| null \| undefined) =&gt; (radians === null \|\| radians === undefined ? EMPTY : `${fixed((radians * 180) / Math.PI, 0)}°`); | Assignment / declaration | Sets or initializes state with const deg = (radians: number \| null \| undefined) =&gt; (radians === null \|\| radians === undefined ? EMPTY : `${fixed((radians * 180) / Math.PI, 0)}…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | const confirmed = (question: string) =&gt; typeof window === "undefined" \|\| window.confirm(question); | Assignment / declaration | Sets or initializes state with const confirmed = (question: string) =&gt; typeof window === "undefined" \|\| window.confirm(question);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | function Rows({ rows }: { rows: [string, ReactNode][] }) { | Call, signature or argument list | Uses Rows in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Rows |
| 30 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | &lt;dl className="maprows"&gt; | Assignment / declaration | Sets or initializes state with &lt;dl className="maprows"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | {rows.map(([k, v]) =&gt; ( | Call, signature or argument list | Uses rows.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rows.map |
| 33 | &lt;div key={k}&gt; | Assignment / declaration | Sets or initializes state with &lt;div key={k}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;dt&gt;{k}&lt;/dt&gt; | JSX or markup | Contributes &lt;dt&gt;{k}&lt;/dt&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;dd&gt;{v}&lt;/dd&gt; | JSX or markup | Contributes &lt;dd&gt;{v}&lt;/dd&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | &lt;/dl&gt; | JSX or markup | Contributes &lt;/dl&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | function workingMap(status: MappingStatus): string { | Call, signature or argument list | Uses workingMap in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | workingMap |
| 43 | const db = status.database; | Assignment / declaration | Sets or initializes state with const db = status.database;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | if (!db?.exists) return "No working map yet"; | Branch, loop or handler | Controls the following block with if (!db?.exists) return "No working map yet";. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | const size = db.size_mb !== null ? `${fixed(db.size_mb, 1)} MB` : ""; | Assignment / declaration | Sets or initializes state with const size = db.size_mb !== null ? `${fixed(db.size_mb, 1)} MB` : "";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | const saved = db.unsaved ? "not saved" : db.loaded_from ? `saved as “${db.loaded_from}”` : "saved"; | Assignment / declaration | Sets or initializes state with const saved = db.unsaved ? "not saved" : db.loaded_from ? `saved as “${db.loaded_from}”` : "saved";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | return [size, saved].filter(Boolean).join(" · "); | Control transfer | Executes return [size, saved].filter(Boolean).join(" · "); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | /** Start a new map, continue the working one, stop (RTAB-Map writes its database), save the stopped map. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | export function MappingControlPanel({ status, view }: { status: MappingStatus; view: RobotMappingView }) { | Type, namespace or function declaration | Introduces export function MappingControlPanel({ status, view }: { status: MappingStatus; view: RobotMappingView }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 52 | const [name, setName] = useState(""); | Assignment / declaration | Sets or initializes state with const [name, setName] = useState("");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | const busy = view.pending !== null; | Assignment / declaration | Sets or initializes state with const busy = view.pending !== null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | const db = status.database; | Assignment / declaration | Sets or initializes state with const db = status.database;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | const nameOk = MAP_NAME.test(name) && name.trim() === name; | Assignment / declaration | Sets or initializes state with const nameOk = MAP_NAME.test(name) && name.trim() === name;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | const startNew = () =&gt; { | Assignment / declaration | Sets or initializes state with const startNew = () =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | if (db?.exists && db.unsaved && !confirmed("The working map is not saved. Start a new map and discard it?")) return; | Branch, loop or handler | Controls the following block with if (db?.exists && db.unsaved && !confirmed("The working map is not saved. Start a new map and discard it?")) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | view.start("new"); | Call, signature or argument list | Uses view.start in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.start |
| 59 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | const save = (event: FormEvent) =&gt; { | Assignment / declaration | Sets or initializes state with const save = (event: FormEvent) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | event.preventDefault(); | Call, signature or argument list | Uses event.preventDefault in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | event.preventDefault |
| 62 | if (!nameOk \|\| !status.can_save \|\| busy) return; | Branch, loop or handler | Controls the following block with if (!nameOk \|\| !status.can_save \|\| busy) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | view.save(name); | Call, signature or argument list | Uses view.save in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.save |
| 64 | setName(""); | Call, signature or argument list | Uses setName in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setName |
| 65 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | const running = status.state === "STARTING" \|\| status.state === "MAPPING" \|\| status.state === "STOPPING"; | Assignment / declaration | Sets or initializes state with const running = status.state === "STARTING" \|\| status.state === "MAPPING" \|\| status.state === "STOPPING";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | const lines = status.log; | Assignment / declaration | Sets or initializes state with const lines = status.log;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | &lt;Panel | JSX or markup | Contributes &lt;Panel to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | title="Mapping" | Assignment / declaration | Sets or initializes state with title="Mapping". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | icon="map_pin" | Assignment / declaration | Sets or initializes state with icon="map_pin". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | className="na-ctl" | Assignment / declaration | Sets or initializes state with className="na-ctl". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | bodyClassName="mapctl" | Assignment / declaration | Sets or initializes state with bodyClassName="mapctl". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | meta={&lt;StatusBadge state={status.state} tone={STATE_TONE[status.state]} label={status.state} size="sm" /&gt;} | Assignment / declaration | Sets or initializes state with meta={&lt;StatusBadge state={status.state} tone={STATE_TONE[status.state]} label={status.state} size="sm" /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | &lt;p className={`mapctl__detail${status.state === "ERROR" ? " mapctl__detail--error" : ""}`}&gt;{status.detail}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className={`mapctl__detail${status.state === "ERROR" ? " mapctl__detail--error" : ""}`}&gt;{status.detail}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | {running && ( | Statement / continuation | Contributes {running && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | &lt;p className="mapctl__facts mono"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="mapctl__facts mono"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | {[ | Statement / continuation | Contributes {[ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | status.mode === "continue" ? (db?.loaded_from ? `Continuing “${db.loaded_from}”` : "Continuing the working map") : "New map", | Statement / continuation | Contributes status.mode === "continue" ? (db?.loaded_from ? `Continuing “${db.loaded_from}”` : "Continuing the working map") : "New map", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | `running ${formatDuration(status.elapsed_s)}`, | Call, signature or argument list | Uses formatDuration in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatDuration |
| 82 | status.cpu_percent !== null ? `CPU ${fixed(status.cpu_percent, 0)} % of a core` : null, | Call, signature or argument list | Uses fixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | fixed |
| 83 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | .filter(Boolean) | Call, signature or argument list | Uses .filter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .filter |
| 85 | .join(" · ")} | Call, signature or argument list | Uses .join in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .join |
| 86 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | &lt;div className="mapctl__actions"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mapctl__actions"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | &lt;button type="button" className="btn btn--primary" disabled={!status.can_start \|\| busy} onClick={startNew}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--primary" disabled={!status.can_start \|\| busy} onClick={startNew}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | &lt;Icon name="map_pin" size={15} /&gt; Start New Map | Assignment / declaration | Sets or initializes state with &lt;Icon name="map_pin" size={15} /&gt; Start New Map. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | type="button" | Assignment / declaration | Sets or initializes state with type="button". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | className="btn" | Assignment / declaration | Sets or initializes state with className="btn". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | disabled={!status.can_start \|\| !db?.exists \|\| busy} | Assignment / declaration | Sets or initializes state with disabled={!status.can_start \|\| !db?.exists \|\| busy}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | onClick={() =&gt; view.start("continue")} | Assignment / declaration | Sets or initializes state with onClick={() =&gt; view.start("continue")}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | title="Extend the working map: RTAB-Map joins the new session to it when it recognises a mapped place" | Assignment / declaration | Sets or initializes state with title="Extend the working map: RTAB-Map joins the new session to it when it recognises a mapped place". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | Continue Map | Statement / continuation | Contributes Continue Map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;button type="button" className="btn btn--danger" disabled={!status.can_stop \|\| busy} onClick={view.stop}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--danger" disabled={!status.can_stop \|\| busy} onClick={view.stop}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 | &lt;Icon name="stop_square" size={15} /&gt; Stop | Assignment / declaration | Sets or initializes state with &lt;Icon name="stop_square" size={15} /&gt; Stop. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 103 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;p className="mapctl__db"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="mapctl__db"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | &lt;span className="muted"&gt;Working map&lt;/span&gt; {workingMap(status)} | Assignment / declaration | Sets or initializes state with &lt;span className="muted"&gt;Working map&lt;/span&gt; {workingMap(status)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;form className="mapctl__save" onSubmit={save}&gt; | Assignment / declaration | Sets or initializes state with &lt;form className="mapctl__save" onSubmit={save}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | &lt;input | JSX or markup | Contributes &lt;input to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | className="input input--sm" | Assignment / declaration | Sets or initializes state with className="input input--sm". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 | value={name} | Assignment / declaration | Sets or initializes state with value={name}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | maxLength={40} | Assignment / declaration | Sets or initializes state with maxLength={40}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 113 | placeholder="Map name" | Assignment / declaration | Sets or initializes state with placeholder="Map name". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 114 | aria-label="Map name" | Assignment / declaration | Sets or initializes state with aria-label="Map name". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | disabled={!status.can_save} | Assignment / declaration | Sets or initializes state with disabled={!status.can_save}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 | onChange={(e) =&gt; setName(e.target.value)} | Assignment / declaration | Sets or initializes state with onChange={(e) =&gt; setName(e.target.value)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 117 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | type="submit" | Assignment / declaration | Sets or initializes state with type="submit". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | className="btn btn--sm" | Assignment / declaration | Sets or initializes state with className="btn btn--sm". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | disabled={!status.can_save \|\| !nameOk \|\| busy} | Assignment / declaration | Sets or initializes state with disabled={!status.can_save \|\| !nameOk \|\| busy}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 122 | title={status.can_save ? "Save the working map under this name" : "Stop mapping to save (RTAB-Map writes its database when it stops)"} | Assignment / declaration | Sets or initializes state with title={status.can_save ? "Save the working map under this name" : "Stop mapping to save (RTAB-Map writes its database when it stops)"}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | &lt;Icon name="database" size={14} /&gt; Save Map | Assignment / declaration | Sets or initializes state with &lt;Icon name="database" size={14} /&gt; Save Map. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;/form&gt; | JSX or markup | Contributes &lt;/form&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | {view.actionError && ( | Statement / continuation | Contributes {view.actionError && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | &lt;p className="mapctl__error" role="alert"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="mapctl__error" role="alert"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 | {view.actionError} | Statement / continuation | Contributes {view.actionError} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | {lines.length &gt; 0 && ( | Statement / continuation | Contributes {lines.length &gt; 0 && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | &lt;details className="mapctl__log" open={status.state === "ERROR"}&gt; | Assignment / declaration | Sets or initializes state with &lt;details className="mapctl__log" open={status.state === "ERROR"}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | &lt;summary&gt;{`RTAB-Map messages (${lines.length})`}&lt;/summary&gt; | Call, signature or argument list | Uses messages in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | messages |
| 135 | &lt;ol className="mono"&gt; | Assignment / declaration | Sets or initializes state with &lt;ol className="mono"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | {lines.slice(-12).map((line, i) =&gt; ( | Call, signature or argument list | Uses lines.slice in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lines.slice |
| 137 | &lt;li key={i} title={line}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={i} title={line}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 138 | {line} | Statement / continuation | Contributes {line} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;/ol&gt; | JSX or markup | Contributes &lt;/ol&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;/details&gt; | JSX or markup | Contributes &lt;/details&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | /** What mapping reads: the head colour and depth images, camera info, IMU, the camera's TF and the robot's clock. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | export function MappingInputsPanel({ status }: { status: MappingStatus }) { | Type, namespace or function declaration | Introduces export function MappingInputsPanel({ status }: { status: MappingStatus }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 150 | const ok = status.inputs.filter((i) =&gt; i.state === "OK").length; | Assignment / declaration | Sets or initializes state with const ok = status.inputs.filter((i) =&gt; i.state === "OK").length;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 151 | const missing = status.inputs.some((i) =&gt; i.state === "MISSING"); | Assignment / declaration | Sets or initializes state with const missing = status.inputs.some((i) =&gt; i.state === "MISSING");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 152 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 153 | &lt;Panel | JSX or markup | Contributes &lt;Panel to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | title="Inputs" | Assignment / declaration | Sets or initializes state with title="Inputs". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 155 | icon="cameras" | Assignment / declaration | Sets or initializes state with icon="cameras". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 156 | className="na-inp" | Assignment / declaration | Sets or initializes state with className="na-inp". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 157 | meta={ | Assignment / declaration | Sets or initializes state with meta={. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 158 | status.inputs.length &gt; 0 && ( | Statement / continuation | Contributes status.inputs.length &gt; 0 && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | &lt;StatusDot state={null} tone={missing ? "error" : ok === status.inputs.length ? "ok" : "neutral"} label={`${ok} of ${status.inputs.length} OK`} strong /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={null} tone={missing ? "error" : ok === status.inputs.length ? "ok" : "neutral"} label={`${ok} of ${status.inputs.length} OK`} …. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 160 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | {status.inputs.length === 0 ? ( | Statement / continuation | Contributes {status.inputs.length === 0 ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | &lt;p className="muted"&gt;{status.detail}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted"&gt;{status.detail}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 165 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 166 | &lt;ul className="mapin"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="mapin"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 167 | {status.inputs.map((input, i) =&gt; ( | Call, signature or argument list | Uses status.inputs.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status.inputs.map |
| 168 | &lt;li key={`${input.key}${i}`} className="mapin__row"&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={`${input.key}${i}`} className="mapin__row"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 169 | &lt;StatusDot state={null} tone={INPUT_TONE[input.state]} label={input.label} title={INPUT_LABEL[input.state]} /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={null} tone={INPUT_TONE[input.state]} label={input.label} title={INPUT_LABEL[input.state]} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 170 | &lt;span className="mapin__value mono"&gt;{input.value ?? INPUT_LABEL[input.state]}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mapin__value mono"&gt;{input.value ?? INPUT_LABEL[input.state]}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 | {input.source && ( | Statement / continuation | Contributes {input.source && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | &lt;span className="mapin__source mono" title={input.source}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mapin__source mono" title={input.source}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 173 | {input.source} | Statement / continuation | Contributes {input.source} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | {input.detail && ( | Statement / continuation | Contributes {input.detail && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | &lt;span className="mapin__detail muted" title={input.detail}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mapin__detail muted" title={input.detail}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 178 | {input.detail} | Statement / continuation | Contributes {input.detail} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 180 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | /** Visual odometry, the SLAM graph and the robot's pose in the map. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 190 | export function SlamPanel({ status }: { status: MappingStatus }) { | Type, namespace or function declaration | Introduces export function SlamPanel({ status }: { status: MappingStatus }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 191 | const o = status.odometry; | Assignment / declaration | Sets or initializes state with const o = status.odometry;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 192 | const s = status.slam; | Assignment / declaration | Sets or initializes state with const s = status.slam;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 193 | const p = status.pose; | Assignment / declaration | Sets or initializes state with const p = status.pose;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 194 | const b = status.body; | Assignment / declaration | Sets or initializes state with const b = status.body;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 195 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 196 | &lt;Panel | JSX or markup | Contributes &lt;Panel to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | title="SLAM" | Assignment / declaration | Sets or initializes state with title="SLAM". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 198 | icon="pipeline" | Assignment / declaration | Sets or initializes state with icon="pipeline". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 199 | className="na-slam" | Assignment / declaration | Sets or initializes state with className="na-slam". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 200 | meta={o && &lt;StatusBadge state={o.tracking} tone={TRACKING_TONE[o.tracking]} label={o.tracking === "OK" ? "TRACKING" : o.tracking} size="sm" /&gt;} | Assignment / declaration | Sets or initializes state with meta={o && &lt;StatusBadge state={o.tracking} tone={TRACKING_TONE[o.tracking]} label={o.tracking === "OK" ? "TRACKING" : o.tracking} size="sm" /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 201 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | &lt;Rows | JSX or markup | Contributes &lt;Rows to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 | rows={[ | Assignment / declaration | Sets or initializes state with rows={[. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 204 | ["Odometry", &lt;span key="o" className="mono"&gt;{o?.rate_hz ? `${fixed(o.rate_hz, 0)} Hz · ${fixed(o.time_ms, 0)} ms` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Odometry", &lt;span key="o" className="mono"&gt;{o?.rate_hz ? `${fixed(o.rate_hz, 0)} Hz · ${fixed(o.time_ms, 0)} ms` : EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 205 | ["Features", &lt;span key="f" className="mono"&gt;{o?.inliers != null ? `${o.inliers} inliers / ${o.features ?? EMPTY}` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Features", &lt;span key="f" className="mono"&gt;{o?.inliers != null ? `${o.inliers} inliers / ${o.features ?? EMPTY}` : EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 206 | ["Graph nodes", &lt;span key="n" className="mono"&gt;{s?.nodes != null ? `${s.nodes}${s.working_memory != null ? ` (${s.working_memory} in memory)` : ""}` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Graph nodes", &lt;span key="n" className="mono"&gt;{s?.nodes != null ? `${s.nodes}${s.working_memory != null ? ` (${s.working_memory} in memory)` : …. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 | ["Loop closures", &lt;span key="l" className="mono"&gt;{s ? `${s.loop_closures}${s.last_loop_id ? ` (last with node ${s.last_loop_id})` : ""}` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Loop closures", &lt;span key="l" className="mono"&gt;{s ? `${s.loop_closures}${s.last_loop_id ? ` (last with node ${s.last_loop_id})` : ""}` : EMPTY…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 208 | ["Map update", &lt;span key="u" className="mono"&gt;{s?.time_ms != null ? `${fixed(s.time_ms, 0)} ms · ${fixed(s.rate_hz, 0)} Hz` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Map update", &lt;span key="u" className="mono"&gt;{s?.time_ms != null ? `${fixed(s.time_ms, 0)} ms · ${fixed(s.rate_hz, 0)} Hz` : EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 209 | ["Trajectory", &lt;span key="t" className="mono"&gt;{s?.path_length_m != null ? `${fixed(s.path_length_m, 1)} m` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Trajectory", &lt;span key="t" className="mono"&gt;{s?.path_length_m != null ? `${fixed(s.path_length_m, 1)} m` : EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 210 | ["Pose (map)", &lt;span key="p" className="mono"&gt;{p ? `x ${fixed(p.x)} · y ${fixed(p.y)} m · ${deg(p.yaw)}` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Pose (map)", &lt;span key="p" className="mono"&gt;{p ? `x ${fixed(p.x)} · y ${fixed(p.y)} m · ${deg(p.yaw)}` : EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 211 | ["Trunk height", &lt;span key="h" className="mono"&gt;{b?.height_m != null ? `${fixed(b.height_m)} m` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Trunk height", &lt;span key="h" className="mono"&gt;{b?.height_m != null ? `${fixed(b.height_m)} m` : EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 | ["Head", &lt;span key="hd" className="mono"&gt;{b?.head_yaw != null ? `yaw ${deg(b.head_yaw)} · pitch ${deg(b.head_pitch)}` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Head", &lt;span key="hd" className="mono"&gt;{b?.head_yaw != null ? `yaw ${deg(b.head_yaw)} · pitch ${deg(b.head_pitch)}` : EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 213 | ["Odometry lost", &lt;span key="lo" className="mono"&gt;{o ? `${o.lost_events}×` : EMPTY}&lt;/span&gt;], | Assignment / declaration | Sets or initializes state with ["Odometry lost", &lt;span key="lo" className="mono"&gt;{o ? `${o.lost_events}×` : EMPTY}&lt;/span&gt;],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 214 | ]} | Statement / continuation | Contributes ]} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 217 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | function savedFacts(map: SavedMap): string { | Call, signature or argument list | Uses savedFacts in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | savedFacts |
| 221 | const date = map.created_ms ? new Date(map.created_ms).toLocaleString(undefined, { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" }) : ""; | Assignment / declaration | Sets or initializes state with const date = map.created_ms ? new Date(map.created_ms).toLocaleString(undefined, { month: "short", day: "numeric", hour: "2-digit", minute: "2-d…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 222 | const size = map.width && map.height && map.resolution_m ? `${fixed(map.width * map.resolution_m, 1)} × ${fixed(map.height * map.resolution_m, 1)} m` : ""; | Assignment / declaration | Sets or initializes state with const size = map.width && map.height && map.resolution_m ? `${fixed(map.width * map.resolution_m, 1)} × ${fixed(map.height * map.resolution_m, 1…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 223 | return [date, size, map.nodes != null ? `${map.nodes} nodes` : "", `${fixed(map.size_mb, 1)} MB`].filter(Boolean).join(" · "); | Control transfer | Executes return [date, size, map.nodes != null ? `${map.nodes} nodes` : "", `${fixed(map.size_mb, 1)} MB`].filter(Boolean).join(" · "); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | /** Saved maps: preview one on the map, continue mapping it, or delete it. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 227 | export function SavedMapsPanel({ | Type, namespace or function declaration | Introduces export function SavedMapsPanel({. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 228 | status, | Statement / continuation | Contributes status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | view, | Statement / continuation | Contributes view, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | preview, | Statement / continuation | Contributes preview, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | onPreview, | Statement / continuation | Contributes onPreview, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | }: { | Statement / continuation | Contributes }: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | status: MappingStatus; | Statement / continuation | Contributes status: MappingStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | view: RobotMappingView; | Statement / continuation | Contributes view: RobotMappingView; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | preview: string \| null; | Statement / continuation | Contributes preview: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | onPreview: (name: string \| null) =&gt; void; | Call, signature or argument list | Uses onPreview: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onPreview: |
| 237 | }) { | Statement / continuation | Contributes }) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | const busy = view.pending !== null; | Assignment / declaration | Sets or initializes state with const busy = view.pending !== null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 239 | const continueFrom = (name: string) =&gt; { | Assignment / declaration | Sets or initializes state with const continueFrom = (name: string) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 240 | if (status.database?.exists && status.database.unsaved && !confirmed(`The working map is not saved. Replace it with “${name}”?`)) return; | Branch, loop or handler | Controls the following block with if (status.database?.exists && status.database.unsaved && !confirmed(`The working map is not saved. Replace it with “${name}”?`)) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 241 | onPreview(null); | Call, signature or argument list | Uses onPreview in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | onPreview |
| 242 | view.start("continue", name); | Call, signature or argument list | Uses view.start in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.start |
| 243 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | const remove = (name: string) =&gt; { | Assignment / declaration | Sets or initializes state with const remove = (name: string) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 245 | if (!confirmed(`Delete the saved map “${name}”? This cannot be undone.`)) return; | Branch, loop or handler | Controls the following block with if (!confirmed(`Delete the saved map “${name}”? This cannot be undone.`)) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 246 | if (preview === name) onPreview(null); | Branch, loop or handler | Controls the following block with if (preview === name) onPreview(null);. | Can change which calls and state updates execute. | Enclosing implementation |
| 247 | view.remove(name); | Call, signature or argument list | Uses view.remove in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | view.remove |
| 248 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 250 | &lt;Panel title="Saved Maps" icon="database" className="na-maps" meta={&lt;span className="muted"&gt;{`${status.maps.length} saved`}&lt;/span&gt;}&gt; | Assignment / declaration | Sets or initializes state with &lt;Panel title="Saved Maps" icon="database" className="na-maps" meta={&lt;span className="muted"&gt;{`${status.maps.length} saved`}&lt;/span&gt;}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 251 | {status.maps.length === 0 ? ( | Statement / continuation | Contributes {status.maps.length === 0 ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | &lt;p className="muted"&gt;No saved maps yet: stop mapping, name the map and save it.&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="muted"&gt;No saved maps yet: stop mapping, name the map and save it.&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 253 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 254 | &lt;ul className="mapsaved"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="mapsaved"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 255 | {status.maps.map((map) =&gt; ( | Call, signature or argument list | Uses status.maps.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status.maps.map |
| 256 | &lt;li key={map.name} className={`mapsaved__row${preview === map.name ? " mapsaved__row--on" : ""}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;li key={map.name} className={`mapsaved__row${preview === map.name ? " mapsaved__row--on" : ""}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 257 | &lt;div className="mapsaved__text"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mapsaved__text"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 258 | &lt;strong&gt;{map.name}&lt;/strong&gt; | JSX or markup | Contributes &lt;strong&gt;{map.name}&lt;/strong&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 259 | &lt;span className="muted"&gt;{savedFacts(map)}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="muted"&gt;{savedFacts(map)}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 260 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 | &lt;div className="mapsaved__actions"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="mapsaved__actions"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 262 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 263 | type="button" | Assignment / declaration | Sets or initializes state with type="button". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 264 | className={`btn btn--sm btn--ghost${preview === map.name ? " btn--on" : ""}`} | Assignment / declaration | Sets or initializes state with className={`btn btn--sm btn--ghost${preview === map.name ? " btn--on" : ""}`}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 265 | aria-pressed={preview === map.name} | Assignment / declaration | Sets or initializes state with aria-pressed={preview === map.name}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 266 | onClick={() =&gt; onPreview(preview === map.name ? null : map.name)} | Assignment / declaration | Sets or initializes state with onClick={() =&gt; onPreview(preview === map.name ? null : map.name)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 267 | disabled={!map.grid_url} | Assignment / declaration | Sets or initializes state with disabled={!map.grid_url}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 268 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | View | Statement / continuation | Contributes View to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 271 | &lt;button type="button" className="btn btn--sm" disabled={!status.can_start \|\| busy} onClick={() =&gt; continueFrom(map.name)}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--sm" disabled={!status.can_start \|\| busy} onClick={() =&gt; continueFrom(map.name)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 272 | Continue | Statement / continuation | Contributes Continue to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 274 | &lt;button type="button" className="btn btn--sm btn--ghost" disabled={busy} onClick={() =&gt; remove(map.name)} aria-label={`Delete ${map.name}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--sm btn--ghost" disabled={busy} onClick={() =&gt; remove(map.name)} aria-label={`Delete ${map.name}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 275 | &lt;Icon name="eraser" size={14} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="eraser" size={14} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 276 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 277 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 278 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 279 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 281 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 283 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a767b0f4b4f583"></a>

#### 10.482 Booster_T2/dashboard/frontend/src/components/navigation/OccupancyMap.tsx

- Package and format — · tsx · browser / Node.js build. 264 lines.
- Role OccupancyMap — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { useEffect, useMemo, useRef, useState, type PointerEvent as ReactPointerEvent } from "react";
    2  import { Icon } from "@/components/Icon";
    3  import { Panel } from "@/components/Panel";
    4  import { StatusBadge } from "@/components/StatusBadge";
    5  import { StatusDot } from "@/components/StatusDot";
    6  import { useOccupancyGrid } from "@/hooks/useOccupancyGrid";
    7  import type { MappingStatus, SavedMap } from "@/types/mapping";
    8  import { fixed } from "@/utils/format";
    9  import { knownBounds, scaleStep, unionBounds } from "@/utils/occupancyGrid";
   10  
   11  /** Visible height of the view in metres (the width follows the panel's shape). */
   12  interface View {
   13    cx: number;
   14    cy: number;
   15    span: number;
   16  }
   17  
   18  const MIN_SPAN = 1.5;
   19  const MAX_SPAN = 300;
   20  const clampSpan = (span: number) => Math.min(MAX_SPAN, Math.max(MIN_SPAN, span));
   21  const RUNNING = new Set(["STARTING", "MAPPING", "STOPPING"]);
   22  
   23  function emptyText(status: MappingStatus, preview: SavedMap | null, error: string | null): string {
   24    if (preview) return error ?? "Loading the saved map…";
   25    if (error) return error;
   26    switch (status.state) {
   27      case "UNAVAILABLE":
   28        return status.detail;
   29      case "STARTING":
   30        return "Waiting for RTAB-Map's first map…";
   31      case "MAPPING":
   32        return "Waiting for the first occupancy grid: walk the robot slowly";
   33      default:
   34        return "No map yet: start a new map";
   35    }
   36  }
   37  
   38  /**
   39   * The occupancy grid RTAB-Map builds from the head depth camera (free, occupied, unknown),
   40   * the optimised trajectory and the robot's pose, in the map frame (metres, y up).
   41   * A saved map can be previewed instead (its grid only). View tools change the view only.
   42   */
   43  export function OccupancyMapPanel({ status, preview, onClosePreview }: { status: MappingStatus; preview: SavedMap | null; onClosePreview: () => void }) {
   44    const url = preview ? preview.grid_url : (status.grid?.url ?? null);
   45    const { grid, image, error } = useOccupancyGrid(url);
   46    const path = preview ? [] : status.path;
   47    const pose = preview ? null : status.pose;
   48    const known = useMemo(() => (grid ? knownBounds(grid) : null), [grid]);
   49  
   50    const box = useRef<HTMLDivElement>(null);
   51    const [size, setSize] = useState({ w: 1600, h: 900 });
   52    const [manual, setManual] = useState<View | null>(null);
   53    const [follow, setFollow] = useState(false);
   54    const drag = useRef<{ x: number; y: number; view: View } | null>(null);
   55  
   56    useEffect(() => {
   57      const el = box.current;
   58      if (!el || typeof ResizeObserver === "undefined") return;
   59      const observer = new ResizeObserver(([entry]) => {
   60        if (entry && entry.contentRect.width > 0 && entry.contentRect.height > 0) setSize({ w: entry.contentRect.width, h: entry.contentRect.height });
   61      });
   62      observer.observe(el);
   63      return () => observer.disconnect();
   64    }, []);
   65    useEffect(() => setManual(null), [preview?.name]);
   66  
   67    const aspect = size.w / size.h;
   68    const bounds = unionBounds([known], [...path, ...(pose ? ([[pose.x, pose.y]] as const) : [])]);
   69    const fitted: View = bounds
   70      ? {
   71          cx: (bounds.minX + bounds.maxX) / 2,
   72          cy: (bounds.minY + bounds.maxY) / 2,
   73          span: clampSpan(Math.max(bounds.maxY - bounds.minY, (bounds.maxX - bounds.minX) / aspect) * 1.15 + 0.6),
   74        }
   75      : { cx: 0, cy: 0, span: 6 };
   76    let view = manual ?? fitted;
   77    if (follow && pose) view = { ...view, cx: pose.x, cy: pose.y };
   78    const h = view.span;
   79    const w = view.span * aspect;
   80    const perPixel = h / size.h;
   81    const left = view.cx - w / 2;
   82    const top = -view.cy - h / 2;
   83  
   84    const zoom = (factor: number, at?: { x: number; y: number }) => {
   85      const anchor = at ?? { x: view.cx, y: view.cy };
   86      const span = clampSpan(view.span * factor);
   87      const k = span / view.span;
   88      setManual({ cx: anchor.x + (view.cx - anchor.x) * k, cy: anchor.y + (view.cy - anchor.y) * k, span });
   89    };
   90    const viewRef = useRef({ view, perPixel, left, top, zoom });
   91    viewRef.current = { view, perPixel, left, top, zoom };
   92  
   93    // Wheel zoom around the cursor (a non-passive listener, so the page does not scroll).
   94    useEffect(() => {
   95      const el = box.current;
   96      if (!el) return;
   97      const onWheel = (e: WheelEvent) => {
   98        e.preventDefault();
   99        const r = el.getBoundingClientRect();
  100        const v = viewRef.current;
  101        const at = { x: v.left + (e.clientX - r.left) * v.perPixel, y: -(v.top + (e.clientY - r.top) * v.perPixel) };
  102        v.zoom(Math.exp(e.deltaY * 0.0015), at);
  103      };
  104      el.addEventListener("wheel", onWheel, { passive: false });
  105      return () => el.removeEventListener("wheel", onWheel);
  106    }, []);
  107  
  108    const onPointerDown = (e: ReactPointerEvent<HTMLDivElement>) => {
  109      if (e.button !== 0) return;
  110      e.currentTarget.setPointerCapture(e.pointerId);
  111      drag.current = { x: e.clientX, y: e.clientY, view };
  112      setFollow(false);
  113    };
  114    const onPointerMove = (e: ReactPointerEvent<HTMLDivElement>) => {
  115      const d = drag.current;
  116      if (!d) return;
  117      setManual({ ...d.view, cx: d.view.cx - (e.clientX - d.x) * perPixel, cy: d.view.cy + (e.clientY - d.y) * perPixel });
  118    };
  119    const onPointerUp = () => {
  120      drag.current = null;
  121    };
  122  
  123    const step = h > 60 ? 10 : h > 15 ? 5 : 1;
  124    const lines: number[] = [];
  125    for (let x = Math.floor(left / step) * step; x <= left + w; x += step) lines.push(x);
  126    const rows: number[] = [];
  127    for (let y = Math.floor((-top - h) / step) * step; y <= -top; y += step) rows.push(y);
  128    const scale = scaleStep(w);
  129    const marker = Math.max(0.1, h * 0.02);
  130    const live = !preview && RUNNING.has(status.state) && status.grid !== null && (status.grid.age_s ?? Infinity) < 5;
  131    // Size from the status (or the saved map's facts), shown before the cells arrive.
  132    const info = preview
  133      ? preview.width && preview.height && preview.resolution_m
  134        ? { width: preview.width, height: preview.height, resolution: preview.resolution_m }
  135        : null
  136      : status.grid && { width: status.grid.width, height: status.grid.height, resolution: status.grid.resolution_m };
  137    const dims = info ? `${fixed(info.width * info.resolution, 1)} × ${fixed(info.height * info.resolution, 1)} m · ${fixed(info.resolution * 100, 0)} cm cells` : null;
  138    const empty = !image && path.length === 0 && !pose;
  139  
  140    return (
  141      <Panel
  142        title={preview ? `Saved Map “${preview.name}”` : "Map"}
  143        icon="map_pin"
  144        className="na-map"
  145        bodyClassName="omap"
  146        meta={
  147          <>
  148            {dims && <span className="omap__dims mono">{dims}</span>}
  149            {preview ? (
  150              <StatusBadge state="PREVIEW" tone="info" label="PREVIEW" size="sm" />
  151            ) : (
  152              <StatusDot state={null} tone={live ? "ok" : "neutral"} label={live ? "Live" : status.grid ? "Last map" : "No map"} strong />
  153            )}
  154          </>
  155        }
  156      >
  157        <div
  158          ref={box}
  159          className="omap__canvas"
  160          onPointerDown={onPointerDown}
  161          onPointerMove={onPointerMove}
  162          onPointerUp={onPointerUp}
  163          onPointerCancel={onPointerUp}
  164        >
  165          <svg viewBox={`${left} ${top} ${w} ${h}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label="Occupancy grid, trajectory and robot pose">
  166            {image && grid && (
  167              <image
  168                className="omap__grid"
  169                href={image}
  170                x={grid.originX}
  171                y={-(grid.originY + grid.height * grid.resolution)}
  172                width={grid.width * grid.resolution}
  173                height={grid.height * grid.resolution}
  174                preserveAspectRatio="none"
  175              />
  176            )}
  177            <g className="omap__lines">
  178              {lines.map((x) => (
  179                <line key={`x${x}`} x1={x} x2={x} y1={top} y2={top + h} vectorEffect="non-scaling-stroke" className={x === 0 ? "omap__axis" : undefined} />
  180              ))}
  181              {rows.map((y) => (
  182                <line key={`y${y}`} y1={-y} y2={-y} x1={left} x2={left + w} vectorEffect="non-scaling-stroke" className={y === 0 ? "omap__axis" : undefined} />
  183              ))}
  184            </g>
  185            {path.length > 1 && <polyline className="omap__path" points={path.map(([x, y]) => `${x},${-y}`).join(" ")} vectorEffect="non-scaling-stroke" />}
  186            {path.length > 0 && <circle className="omap__start" cx={path[0]![0]} cy={-path[0]![1]} r={marker * 0.6} />}
  187            {pose && (
  188              <g className="omap__robot" transform={`translate(${pose.x} ${-pose.y}) rotate(${(-(pose.yaw ?? 0) * 180) / Math.PI})`}>
  189                <circle r={marker} />
  190                <path d={`M ${marker * 2.6} 0 L ${marker * 0.7} ${marker * 0.9} L ${marker * 0.7} ${-marker * 0.9} Z`} />
  191              </g>
  192            )}
  193          </svg>
  194          {empty && <p className="omap__empty">{emptyText(status, preview, error)}</p>}
  195          {preview && (
  196            <button type="button" className="btn btn--sm omap__back" onClick={onClosePreview}>
  197              Show Working Map
  198            </button>
  199          )}
  200          <ul className="omap__legend">
  201            <li>
  202              <span className="omap__swatch omap__swatch--free" aria-hidden />
  203              Free
  204            </li>
  205            <li>
  206              <span className="omap__swatch omap__swatch--occupied" aria-hidden />
  207              Occupied
  208            </li>
  209            <li>
  210              <span className="omap__swatch omap__swatch--unknown" aria-hidden />
  211              Unknown
  212            </li>
  213            {!preview && (
  214              <>
  215                <li>
  216                  <span className="omap__swatch omap__swatch--path" aria-hidden />
  217                  Trajectory
  218                </li>
  219                <li>
  220                  <span className="omap__swatch omap__swatch--robot" aria-hidden />
  221                  Robot
  222                </li>
  223              </>
  224            )}
  225          </ul>
  226          <div className="omap__scale mono" aria-label="Scale">
  227            <span className="omap__scale-bar" style={{ ["--scale-px" as string]: `${scale / perPixel}px` }} />
  228            {`${scale} m · grid ${step} m`}
  229          </div>
  230        </div>
  231        <div className="omap__tools" role="group" aria-label="Map view">
  232          <button type="button" className="omap__tool" onClick={() => zoom(1 / 1.5)} title="Zoom in" aria-label="Zoom in">
  233            +
  234          </button>
  235          <button type="button" className="omap__tool" onClick={() => zoom(1.5)} title="Zoom out" aria-label="Zoom out">
  236            −
  237          </button>
  238          <button
  239            type="button"
  240            className="omap__tool"
  241            onClick={() => {
  242              setManual(null);
  243              setFollow(false);
  244            }}
  245            title="Fit the map"
  246            aria-label="Fit the map"
  247          >
  248            <Icon name="maximize" size={16} />
  249          </button>
  250          <button
  251            type="button"
  252            className={`omap__tool ${follow ? "omap__tool--on" : ""}`}
  253            onClick={() => setFollow((f) => !f)}
  254            disabled={!pose}
  255            title="Follow the robot"
  256            aria-pressed={follow}
  257            aria-label="Follow the robot"
  258          >
  259            <Icon name="teleop_path" size={16} />
  260          </button>
  261        </div>
  262      </Panel>
  263    );
  264  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { useEffect, useMemo, useRef, useState, type PointerEvent as ReactPointerEvent } from "react"; | Statement / continuation | Contributes import { useEffect, useMemo, useRef, useState, type PointerEvent as ReactPointerEvent } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Icon } from "@/components/Icon"; | Statement / continuation | Contributes import { Icon } from "@/components/Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { Panel } from "@/components/Panel"; | Statement / continuation | Contributes import { Panel } from "@/components/Panel"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { StatusBadge } from "@/components/StatusBadge"; | Statement / continuation | Contributes import { StatusBadge } from "@/components/StatusBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import { StatusDot } from "@/components/StatusDot"; | Statement / continuation | Contributes import { StatusDot } from "@/components/StatusDot"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { useOccupancyGrid } from "@/hooks/useOccupancyGrid"; | Statement / continuation | Contributes import { useOccupancyGrid } from "@/hooks/useOccupancyGrid"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { MappingStatus, SavedMap } from "@/types/mapping"; | Statement / continuation | Contributes import type { MappingStatus, SavedMap } from "@/types/mapping"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { fixed } from "@/utils/format"; | Statement / continuation | Contributes import { fixed } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import { knownBounds, scaleStep, unionBounds } from "@/utils/occupancyGrid"; | Statement / continuation | Contributes import { knownBounds, scaleStep, unionBounds } from "@/utils/occupancyGrid"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | /** Visible height of the view in metres (the width follows the panel's shape). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | interface View { | Type, namespace or function declaration | Introduces interface View {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | cx: number; | Statement / continuation | Contributes cx: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | cy: number; | Statement / continuation | Contributes cy: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | span: number; | Statement / continuation | Contributes span: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | const MIN_SPAN = 1.5; | Assignment / declaration | Sets or initializes state with const MIN_SPAN = 1.5;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | const MAX_SPAN = 300; | Assignment / declaration | Sets or initializes state with const MAX_SPAN = 300;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | const clampSpan = (span: number) =&gt; Math.min(MAX_SPAN, Math.max(MIN_SPAN, span)); | Assignment / declaration | Sets or initializes state with const clampSpan = (span: number) =&gt; Math.min(MAX_SPAN, Math.max(MIN_SPAN, span));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | const RUNNING = new Set(["STARTING", "MAPPING", "STOPPING"]); | Assignment / declaration | Sets or initializes state with const RUNNING = new Set(["STARTING", "MAPPING", "STOPPING"]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | function emptyText(status: MappingStatus, preview: SavedMap \| null, error: string \| null): string { | Call, signature or argument list | Uses emptyText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | emptyText |
| 24 | if (preview) return error ?? "Loading the saved map…"; | Branch, loop or handler | Controls the following block with if (preview) return error ?? "Loading the saved map…";. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | if (error) return error; | Branch, loop or handler | Controls the following block with if (error) return error;. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | switch (status.state) { | Branch, loop or handler | Controls the following block with switch (status.state) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | case "UNAVAILABLE": | Branch, loop or handler | Controls the following block with case "UNAVAILABLE":. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | return status.detail; | Control transfer | Executes return status.detail; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | case "STARTING": | Branch, loop or handler | Controls the following block with case "STARTING":. | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | return "Waiting for RTAB-Map's first map…"; | Control transfer | Executes return "Waiting for RTAB-Map's first map…"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | case "MAPPING": | Branch, loop or handler | Controls the following block with case "MAPPING":. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | return "Waiting for the first occupancy grid: walk the robot slowly"; | Control transfer | Executes return "Waiting for the first occupancy grid: walk the robot slowly"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | return "No map yet: start a new map"; | Control transfer | Executes return "No map yet: start a new map"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | * The occupancy grid RTAB-Map builds from the head depth camera (free, occupied, unknown), | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | * the optimised trajectory and the robot's pose, in the map frame (metres, y up). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | * A saved map can be previewed instead (its grid only). View tools change the view only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | export function OccupancyMapPanel({ status, preview, onClosePreview }: { status: MappingStatus; preview: SavedMap \| null; onClosePreview: () =&gt; void }) { | Type, namespace or function declaration | Introduces export function OccupancyMapPanel({ status, preview, onClosePreview }: { status: MappingStatus; preview: SavedMap \| null; onClosePreview: () =&gt; …. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 44 | const url = preview ? preview.grid_url : (status.grid?.url ?? null); | Assignment / declaration | Sets or initializes state with const url = preview ? preview.grid_url : (status.grid?.url ?? null);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | const { grid, image, error } = useOccupancyGrid(url); | Assignment / declaration | Sets or initializes state with const { grid, image, error } = useOccupancyGrid(url);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | const path = preview ? [] : status.path; | Assignment / declaration | Sets or initializes state with const path = preview ? [] : status.path;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | const pose = preview ? null : status.pose; | Assignment / declaration | Sets or initializes state with const pose = preview ? null : status.pose;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | const known = useMemo(() =&gt; (grid ? knownBounds(grid) : null), [grid]); | Assignment / declaration | Sets or initializes state with const known = useMemo(() =&gt; (grid ? knownBounds(grid) : null), [grid]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | const box = useRef&lt;HTMLDivElement&gt;(null); | Assignment / declaration | Sets or initializes state with const box = useRef&lt;HTMLDivElement&gt;(null);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | const [size, setSize] = useState({ w: 1600, h: 900 }); | Assignment / declaration | Sets or initializes state with const [size, setSize] = useState({ w: 1600, h: 900 });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | const [manual, setManual] = useState&lt;View \| null&gt;(null); | Assignment / declaration | Sets or initializes state with const [manual, setManual] = useState&lt;View \| null&gt;(null);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | const [follow, setFollow] = useState(false); | Assignment / declaration | Sets or initializes state with const [follow, setFollow] = useState(false);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | const drag = useRef&lt;{ x: number; y: number; view: View } \| null&gt;(null); | Assignment / declaration | Sets or initializes state with const drag = useRef&lt;{ x: number; y: number; view: View } \| null&gt;(null);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | useEffect(() =&gt; { | Call, signature or argument list | Uses useEffect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useEffect |
| 57 | const el = box.current; | Assignment / declaration | Sets or initializes state with const el = box.current;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | if (!el \|\| typeof ResizeObserver === "undefined") return; | Branch, loop or handler | Controls the following block with if (!el \|\| typeof ResizeObserver === "undefined") return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | const observer = new ResizeObserver(([entry]) =&gt; { | Assignment / declaration | Sets or initializes state with const observer = new ResizeObserver(([entry]) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | if (entry && entry.contentRect.width &gt; 0 && entry.contentRect.height &gt; 0) setSize({ w: entry.contentRect.width, h: entry.contentRect.height }); | Branch, loop or handler | Controls the following block with if (entry && entry.contentRect.width &gt; 0 && entry.contentRect.height &gt; 0) setSize({ w: entry.contentRect.width, h: entry.contentRect.height…. | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | observer.observe(el); | Call, signature or argument list | Uses observer.observe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | observer.observe |
| 63 | return () =&gt; observer.disconnect(); | Control transfer | Executes return () =&gt; observer.disconnect(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 | }, []); | Statement / continuation | Contributes }, []); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | useEffect(() =&gt; setManual(null), [preview?.name]); | Call, signature or argument list | Uses useEffect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useEffect |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | const aspect = size.w / size.h; | Assignment / declaration | Sets or initializes state with const aspect = size.w / size.h;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | const bounds = unionBounds([known], [...path, ...(pose ? ([[pose.x, pose.y]] as const) : [])]); | Assignment / declaration | Sets or initializes state with const bounds = unionBounds([known], [...path, ...(pose ? ([[pose.x, pose.y]] as const) : [])]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | const fitted: View = bounds | Assignment / declaration | Sets or initializes state with const fitted: View = bounds. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | ? { | Statement / continuation | Contributes ? { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | cx: (bounds.minX + bounds.maxX) / 2, | Call, signature or argument list | Uses cx: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cx: |
| 72 | cy: (bounds.minY + bounds.maxY) / 2, | Call, signature or argument list | Uses cy: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | cy: |
| 73 | span: clampSpan(Math.max(bounds.maxY - bounds.minY, (bounds.maxX - bounds.minX) / aspect) * 1.15 + 0.6), | Call, signature or argument list | Uses clampSpan in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | clampSpan |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | : { cx: 0, cy: 0, span: 6 }; | Statement / continuation | Contributes : { cx: 0, cy: 0, span: 6 }; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | let view = manual ?? fitted; | Assignment / declaration | Sets or initializes state with let view = manual ?? fitted;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | if (follow && pose) view = { ...view, cx: pose.x, cy: pose.y }; | Branch, loop or handler | Controls the following block with if (follow && pose) view = { ...view, cx: pose.x, cy: pose.y };. | Can change which calls and state updates execute. | Enclosing implementation |
| 78 | const h = view.span; | Assignment / declaration | Sets or initializes state with const h = view.span;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | const w = view.span * aspect; | Assignment / declaration | Sets or initializes state with const w = view.span * aspect;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | const perPixel = h / size.h; | Assignment / declaration | Sets or initializes state with const perPixel = h / size.h;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | const left = view.cx - w / 2; | Assignment / declaration | Sets or initializes state with const left = view.cx - w / 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | const top = -view.cy - h / 2; | Assignment / declaration | Sets or initializes state with const top = -view.cy - h / 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | const zoom = (factor: number, at?: { x: number; y: number }) =&gt; { | Assignment / declaration | Sets or initializes state with const zoom = (factor: number, at?: { x: number; y: number }) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | const anchor = at ?? { x: view.cx, y: view.cy }; | Assignment / declaration | Sets or initializes state with const anchor = at ?? { x: view.cx, y: view.cy };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | const span = clampSpan(view.span * factor); | Assignment / declaration | Sets or initializes state with const span = clampSpan(view.span * factor);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | const k = span / view.span; | Assignment / declaration | Sets or initializes state with const k = span / view.span;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | setManual({ cx: anchor.x + (view.cx - anchor.x) * k, cy: anchor.y + (view.cy - anchor.y) * k, span }); | Call, signature or argument list | Uses setManual in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setManual |
| 89 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | const viewRef = useRef({ view, perPixel, left, top, zoom }); | Assignment / declaration | Sets or initializes state with const viewRef = useRef({ view, perPixel, left, top, zoom });. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | viewRef.current = { view, perPixel, left, top, zoom }; | Assignment / declaration | Sets or initializes state with viewRef.current = { view, perPixel, left, top, zoom };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | // Wheel zoom around the cursor (a non-passive listener, so the page does not scroll). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | useEffect(() =&gt; { | Call, signature or argument list | Uses useEffect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useEffect |
| 95 | const el = box.current; | Assignment / declaration | Sets or initializes state with const el = box.current;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | if (!el) return; | Branch, loop or handler | Controls the following block with if (!el) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 97 | const onWheel = (e: WheelEvent) =&gt; { | Assignment / declaration | Sets or initializes state with const onWheel = (e: WheelEvent) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | e.preventDefault(); | Call, signature or argument list | Uses e.preventDefault in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | e.preventDefault |
| 99 | const r = el.getBoundingClientRect(); | Assignment / declaration | Sets or initializes state with const r = el.getBoundingClientRect();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | const v = viewRef.current; | Assignment / declaration | Sets or initializes state with const v = viewRef.current;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | const at = { x: v.left + (e.clientX - r.left) * v.perPixel, y: -(v.top + (e.clientY - r.top) * v.perPixel) }; | Assignment / declaration | Sets or initializes state with const at = { x: v.left + (e.clientX - r.left) * v.perPixel, y: -(v.top + (e.clientY - r.top) * v.perPixel) };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 | v.zoom(Math.exp(e.deltaY * 0.0015), at); | Call, signature or argument list | Uses v.zoom in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | v.zoom |
| 103 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | el.addEventListener("wheel", onWheel, { passive: false }); | Call, signature or argument list | Uses el.addEventListener in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | el.addEventListener |
| 105 | return () =&gt; el.removeEventListener("wheel", onWheel); | Control transfer | Executes return () =&gt; el.removeEventListener("wheel", onWheel); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 106 | }, []); | Statement / continuation | Contributes }, []); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | const onPointerDown = (e: ReactPointerEvent&lt;HTMLDivElement&gt;) =&gt; { | Assignment / declaration | Sets or initializes state with const onPointerDown = (e: ReactPointerEvent&lt;HTMLDivElement&gt;) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | if (e.button !== 0) return; | Branch, loop or handler | Controls the following block with if (e.button !== 0) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | e.currentTarget.setPointerCapture(e.pointerId); | Call, signature or argument list | Uses e.currentTarget.setPointerCapture in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | e.currentTarget.setPointerCapture |
| 111 | drag.current = { x: e.clientX, y: e.clientY, view }; | Assignment / declaration | Sets or initializes state with drag.current = { x: e.clientX, y: e.clientY, view };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | setFollow(false); | Call, signature or argument list | Uses setFollow in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setFollow |
| 113 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | const onPointerMove = (e: ReactPointerEvent&lt;HTMLDivElement&gt;) =&gt; { | Assignment / declaration | Sets or initializes state with const onPointerMove = (e: ReactPointerEvent&lt;HTMLDivElement&gt;) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | const d = drag.current; | Assignment / declaration | Sets or initializes state with const d = drag.current;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 116 | if (!d) return; | Branch, loop or handler | Controls the following block with if (!d) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 117 | setManual({ ...d.view, cx: d.view.cx - (e.clientX - d.x) * perPixel, cy: d.view.cy + (e.clientY - d.y) * perPixel }); | Call, signature or argument list | Uses setManual in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setManual |
| 118 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | const onPointerUp = () =&gt; { | Assignment / declaration | Sets or initializes state with const onPointerUp = () =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | drag.current = null; | Assignment / declaration | Sets or initializes state with drag.current = null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | const step = h &gt; 60 ? 10 : h &gt; 15 ? 5 : 1; | Assignment / declaration | Sets or initializes state with const step = h &gt; 60 ? 10 : h &gt; 15 ? 5 : 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | const lines: number[] = []; | Assignment / declaration | Sets or initializes state with const lines: number[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | for (let x = Math.floor(left / step) * step; x &lt;= left + w; x += step) lines.push(x); | Branch, loop or handler | Controls the following block with for (let x = Math.floor(left / step) * step; x &lt;= left + w; x += step) lines.push(x);. | Can change which calls and state updates execute. | Enclosing implementation |
| 126 | const rows: number[] = []; | Assignment / declaration | Sets or initializes state with const rows: number[] = [];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 127 | for (let y = Math.floor((-top - h) / step) * step; y &lt;= -top; y += step) rows.push(y); | Branch, loop or handler | Controls the following block with for (let y = Math.floor((-top - h) / step) * step; y &lt;= -top; y += step) rows.push(y);. | Can change which calls and state updates execute. | Enclosing implementation |
| 128 | const scale = scaleStep(w); | Assignment / declaration | Sets or initializes state with const scale = scaleStep(w);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 | const marker = Math.max(0.1, h * 0.02); | Assignment / declaration | Sets or initializes state with const marker = Math.max(0.1, h * 0.02);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 130 | const live = !preview && RUNNING.has(status.state) && status.grid !== null && (status.grid.age_s ?? Infinity) &lt; 5; | Assignment / declaration | Sets or initializes state with const live = !preview && RUNNING.has(status.state) && status.grid !== null && (status.grid.age_s ?? Infinity) &lt; 5;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 131 | // Size from the status (or the saved map's facts), shown before the cells arrive. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | const info = preview | Assignment / declaration | Sets or initializes state with const info = preview. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 133 | ? preview.width && preview.height && preview.resolution_m | Statement / continuation | Contributes ? preview.width && preview.height && preview.resolution_m to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | ? { width: preview.width, height: preview.height, resolution: preview.resolution_m } | Statement / continuation | Contributes ? { width: preview.width, height: preview.height, resolution: preview.resolution_m } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | : null | Statement / continuation | Contributes : null to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | : status.grid && { width: status.grid.width, height: status.grid.height, resolution: status.grid.resolution_m }; | Statement / continuation | Contributes : status.grid && { width: status.grid.width, height: status.grid.height, resolution: status.grid.resolution_m }; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | const dims = info ? `${fixed(info.width * info.resolution, 1)} × ${fixed(info.height * info.resolution, 1)} m · ${fixed(info.resolution * 100, 0)} cm cells` : null; | Assignment / declaration | Sets or initializes state with const dims = info ? `${fixed(info.width * info.resolution, 1)} × ${fixed(info.height * info.resolution, 1)} m · ${fixed(info.resolution * 100, 0…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 138 | const empty = !image && path.length === 0 && !pose; | Assignment / declaration | Sets or initializes state with const empty = !image && path.length === 0 && !pose;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 141 | &lt;Panel | JSX or markup | Contributes &lt;Panel to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | title={preview ? `Saved Map “${preview.name}”` : "Map"} | Assignment / declaration | Sets or initializes state with title={preview ? `Saved Map “${preview.name}”` : "Map"}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 143 | icon="map_pin" | Assignment / declaration | Sets or initializes state with icon="map_pin". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 144 | className="na-map" | Assignment / declaration | Sets or initializes state with className="na-map". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 145 | bodyClassName="omap" | Assignment / declaration | Sets or initializes state with bodyClassName="omap". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 | meta={ | Assignment / declaration | Sets or initializes state with meta={. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | {dims && &lt;span className="omap__dims mono"&gt;{dims}&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {dims && &lt;span className="omap__dims mono"&gt;{dims}&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 149 | {preview ? ( | Statement / continuation | Contributes {preview ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | &lt;StatusBadge state="PREVIEW" tone="info" label="PREVIEW" size="sm" /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusBadge state="PREVIEW" tone="info" label="PREVIEW" size="sm" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 151 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 152 | &lt;StatusDot state={null} tone={live ? "ok" : "neutral"} label={live ? "Live" : status.grid ? "Last map" : "No map"} strong /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={null} tone={live ? "ok" : "neutral"} label={live ? "Live" : status.grid ? "Last map" : "No map"} strong /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 153 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | &lt;div | JSX or markup | Contributes &lt;div to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | ref={box} | Assignment / declaration | Sets or initializes state with ref={box}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 159 | className="omap__canvas" | Assignment / declaration | Sets or initializes state with className="omap__canvas". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 160 | onPointerDown={onPointerDown} | Assignment / declaration | Sets or initializes state with onPointerDown={onPointerDown}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 161 | onPointerMove={onPointerMove} | Assignment / declaration | Sets or initializes state with onPointerMove={onPointerMove}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 162 | onPointerUp={onPointerUp} | Assignment / declaration | Sets or initializes state with onPointerUp={onPointerUp}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 163 | onPointerCancel={onPointerUp} | Assignment / declaration | Sets or initializes state with onPointerCancel={onPointerUp}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | &lt;svg viewBox={`${left} ${top} ${w} ${h}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label="Occupancy grid, trajectory and robot pose"&gt; | Assignment / declaration | Sets or initializes state with &lt;svg viewBox={`${left} ${top} ${w} ${h}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label="Occupancy grid, trajectory and robot pose"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 166 | {image && grid && ( | Statement / continuation | Contributes {image && grid && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | &lt;image | JSX or markup | Contributes &lt;image to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 | className="omap__grid" | Assignment / declaration | Sets or initializes state with className="omap__grid". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 169 | href={image} | Assignment / declaration | Sets or initializes state with href={image}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 170 | x={grid.originX} | Assignment / declaration | Sets or initializes state with x={grid.originX}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 | y={-(grid.originY + grid.height * grid.resolution)} | Assignment / declaration | Sets or initializes state with y={-(grid.originY + grid.height * grid.resolution)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 172 | width={grid.width * grid.resolution} | Assignment / declaration | Sets or initializes state with width={grid.width * grid.resolution}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 173 | height={grid.height * grid.resolution} | Assignment / declaration | Sets or initializes state with height={grid.height * grid.resolution}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 174 | preserveAspectRatio="none" | Assignment / declaration | Sets or initializes state with preserveAspectRatio="none". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 175 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | &lt;g className="omap__lines"&gt; | Assignment / declaration | Sets or initializes state with &lt;g className="omap__lines"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 178 | {lines.map((x) =&gt; ( | Call, signature or argument list | Uses lines.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lines.map |
| 179 | &lt;line key={`x${x}`} x1={x} x2={x} y1={top} y2={top + h} vectorEffect="non-scaling-stroke" className={x === 0 ? "omap__axis" : undefined} /&gt; | Assignment / declaration | Sets or initializes state with &lt;line key={`x${x}`} x1={x} x2={x} y1={top} y2={top + h} vectorEffect="non-scaling-stroke" className={x === 0 ? "omap__axis" : undefined} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 180 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | {rows.map((y) =&gt; ( | Call, signature or argument list | Uses rows.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rows.map |
| 182 | &lt;line key={`y${y}`} y1={-y} y2={-y} x1={left} x2={left + w} vectorEffect="non-scaling-stroke" className={y === 0 ? "omap__axis" : undefined} /&gt; | Assignment / declaration | Sets or initializes state with &lt;line key={`y${y}`} y1={-y} y2={-y} x1={left} x2={left + w} vectorEffect="non-scaling-stroke" className={y === 0 ? "omap__axis" : undefined} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 183 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | &lt;/g&gt; | JSX or markup | Contributes &lt;/g&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 | {path.length &gt; 1 && &lt;polyline className="omap__path" points={path.map(([x, y]) =&gt; `${x},${-y}`).join(" ")} vectorEffect="non-scaling-stroke" /&gt;} | Assignment / declaration | Sets or initializes state with {path.length &gt; 1 && &lt;polyline className="omap__path" points={path.map(([x, y]) =&gt; `${x},${-y}`).join(" ")} vectorEffect="non-scaling-stroke" /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 186 | {path.length &gt; 0 && &lt;circle className="omap__start" cx={path[0]![0]} cy={-path[0]![1]} r={marker * 0.6} /&gt;} | Assignment / declaration | Sets or initializes state with {path.length &gt; 0 && &lt;circle className="omap__start" cx={path[0]![0]} cy={-path[0]![1]} r={marker * 0.6} /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 187 | {pose && ( | Statement / continuation | Contributes {pose && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | &lt;g className="omap__robot" transform={`translate(${pose.x} ${-pose.y}) rotate(${(-(pose.yaw ?? 0) * 180) / Math.PI})`}&gt; | Assignment / declaration | Sets or initializes state with &lt;g className="omap__robot" transform={`translate(${pose.x} ${-pose.y}) rotate(${(-(pose.yaw ?? 0) * 180) / Math.PI})`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 189 | &lt;circle r={marker} /&gt; | Assignment / declaration | Sets or initializes state with &lt;circle r={marker} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 190 | &lt;path d={`M ${marker * 2.6} 0 L ${marker * 0.7} ${marker * 0.9} L ${marker * 0.7} ${-marker * 0.9} Z`} /&gt; | Assignment / declaration | Sets or initializes state with &lt;path d={`M ${marker * 2.6} 0 L ${marker * 0.7} ${marker * 0.9} L ${marker * 0.7} ${-marker * 0.9} Z`} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 191 | &lt;/g&gt; | JSX or markup | Contributes &lt;/g&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | &lt;/svg&gt; | JSX or markup | Contributes &lt;/svg&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | {empty && &lt;p className="omap__empty"&gt;{emptyText(status, preview, error)}&lt;/p&gt;} | Assignment / declaration | Sets or initializes state with {empty && &lt;p className="omap__empty"&gt;{emptyText(status, preview, error)}&lt;/p&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 195 | {preview && ( | Statement / continuation | Contributes {preview && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | &lt;button type="button" className="btn btn--sm omap__back" onClick={onClosePreview}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--sm omap__back" onClick={onClosePreview}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 197 | Show Working Map | Statement / continuation | Contributes Show Working Map to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | &lt;ul className="omap__legend"&gt; | Assignment / declaration | Sets or initializes state with &lt;ul className="omap__legend"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 201 | &lt;li&gt; | JSX or markup | Contributes &lt;li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 | &lt;span className="omap__swatch omap__swatch--free" aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="omap__swatch omap__swatch--free" aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 203 | Free | Statement / continuation | Contributes Free to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 205 | &lt;li&gt; | JSX or markup | Contributes &lt;li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 | &lt;span className="omap__swatch omap__swatch--occupied" aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="omap__swatch omap__swatch--occupied" aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 207 | Occupied | Statement / continuation | Contributes Occupied to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 | &lt;li&gt; | JSX or markup | Contributes &lt;li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 | &lt;span className="omap__swatch omap__swatch--unknown" aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="omap__swatch omap__swatch--unknown" aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 211 | Unknown | Statement / continuation | Contributes Unknown to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 | {!preview && ( | Statement / continuation | Contributes {!preview && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | &lt;&gt; | JSX or markup | Contributes &lt;&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 215 | &lt;li&gt; | JSX or markup | Contributes &lt;li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 216 | &lt;span className="omap__swatch omap__swatch--path" aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="omap__swatch omap__swatch--path" aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 217 | Trajectory | Statement / continuation | Contributes Trajectory to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 219 | &lt;li&gt; | JSX or markup | Contributes &lt;li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 | &lt;span className="omap__swatch omap__swatch--robot" aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="omap__swatch omap__swatch--robot" aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 221 | Robot | Statement / continuation | Contributes Robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | &lt;/li&gt; | JSX or markup | Contributes &lt;/li&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 223 | &lt;/&gt; | JSX or markup | Contributes &lt;/&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | &lt;/ul&gt; | JSX or markup | Contributes &lt;/ul&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 226 | &lt;div className="omap__scale mono" aria-label="Scale"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="omap__scale mono" aria-label="Scale"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 227 | &lt;span className="omap__scale-bar" style={{ ["--scale-px" as string]: `${scale / perPixel}px` }} /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="omap__scale-bar" style={{ ["--scale-px" as string]: `${scale / perPixel}px` }} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 228 | {`${scale} m · grid ${step} m`} | Statement / continuation | Contributes {`${scale} m · grid ${step} m`} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 | &lt;div className="omap__tools" role="group" aria-label="Map view"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="omap__tools" role="group" aria-label="Map view"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 232 | &lt;button type="button" className="omap__tool" onClick={() =&gt; zoom(1 / 1.5)} title="Zoom in" aria-label="Zoom in"&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="omap__tool" onClick={() =&gt; zoom(1 / 1.5)} title="Zoom in" aria-label="Zoom in"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 233 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 235 | &lt;button type="button" className="omap__tool" onClick={() =&gt; zoom(1.5)} title="Zoom out" aria-label="Zoom out"&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="omap__tool" onClick={() =&gt; zoom(1.5)} title="Zoom out" aria-label="Zoom out"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 236 | − | Statement / continuation | Contributes − to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 238 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 239 | type="button" | Assignment / declaration | Sets or initializes state with type="button". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 240 | className="omap__tool" | Assignment / declaration | Sets or initializes state with className="omap__tool". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 241 | onClick={() =&gt; { | Assignment / declaration | Sets or initializes state with onClick={() =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 242 | setManual(null); | Call, signature or argument list | Uses setManual in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setManual |
| 243 | setFollow(false); | Call, signature or argument list | Uses setFollow in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | setFollow |
| 244 | }} | Statement / continuation | Contributes }} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | title="Fit the map" | Assignment / declaration | Sets or initializes state with title="Fit the map". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 246 | aria-label="Fit the map" | Assignment / declaration | Sets or initializes state with aria-label="Fit the map". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 247 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | &lt;Icon name="maximize" size={16} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="maximize" size={16} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 249 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 250 | &lt;button | JSX or markup | Contributes &lt;button to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 251 | type="button" | Assignment / declaration | Sets or initializes state with type="button". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 252 | className={`omap__tool ${follow ? "omap__tool--on" : ""}`} | Assignment / declaration | Sets or initializes state with className={`omap__tool ${follow ? "omap__tool--on" : ""}`}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 253 | onClick={() =&gt; setFollow((f) =&gt; !f)} | Assignment / declaration | Sets or initializes state with onClick={() =&gt; setFollow((f) =&gt; !f)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 254 | disabled={!pose} | Assignment / declaration | Sets or initializes state with disabled={!pose}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 255 | title="Follow the robot" | Assignment / declaration | Sets or initializes state with title="Follow the robot". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 256 | aria-pressed={follow} | Assignment / declaration | Sets or initializes state with aria-pressed={follow}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 257 | aria-label="Follow the robot" | Assignment / declaration | Sets or initializes state with aria-label="Follow the robot". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 258 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | &lt;Icon name="teleop_path" size={16} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="teleop_path" size={16} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 260 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 262 | &lt;/Panel&gt; | JSX or markup | Contributes &lt;/Panel&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 263 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

