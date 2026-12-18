import { useState } from "react";
import { Link } from "react-router-dom";
import { EmptyState } from "@/components/EmptyState";
import { PersonCard } from "@/components/faces/PersonCard";
import { Icon } from "@/components/Icon";
import { Panel } from "@/components/Panel";
import { CameraStatusCard } from "@/components/perception/PerceptionCards";
import { ColorStream } from "@/components/perception/PerceptionStreams";
import { CameraPanel } from "@/components/teleop/CameraPanel";
import { usePerceptionRuntime } from "@/hooks/usePerceptionRuntime";
import { useRobotCameras } from "@/hooks/useRobotCameras";
import { PageHeader } from "@/components/PageHeader";
import { useFaces } from "@/hooks/useFaces";
import { useNow } from "@/hooks/useNow";

/**
 * Face Recognition: the people the dashboard knows. While Face Names runs on
 * the Perception page, every new face seen clearly is saved here as
 * "Person 1", "Person 2", …; this tab gives them their real names, merges a
 * person saved twice, and deletes people or wrong samples.
 */
export function FacesPage() {
  const faces = useFaces();
  const runtime = usePerceptionRuntime();
  const cameras = useRobotCameras();
  const [expression, setExpression] = useState(false);
  const [selectedId, setSelectedId] = useState<number | null>(null);
  const status = runtime.snapshot;
  const faceFunction = status?.functions.find((item) => item.key === "faces");
  const streams = cameras.snapshot?.cameras ?? [];
  const rgbStreams = streams.filter((item) => !item.topic.toLowerCase().includes("depth"));
  const stream = rgbStreams.find((item) => item.key === status?.color_source?.key) ?? rgbStreams[0] ?? null;
  const switching = runtime.pending.has("faces");
  const demo = faceFunction?.enabled && status?.face_source === "demo";
  const results = faceFunction?.enabled && !runtime.frozen ? status?.results ?? null : null;
  const now = performance.timeOrigin + useNow(5000);
  const data = faces.data;
  const people = data?.people ?? [];
  const unnamed = people.filter((p) => p.auto);
  const named = people.filter((p) => !p.auto);
  const selected = people.find((person) => person.id === selectedId) ?? unnamed[0] ?? named[0];
  const personButton = (person: (typeof people)[number]) => (
    <li key={person.id}>
      <button type="button" className="btn faces__person-button" aria-pressed={selected?.id === person.id}
        onClick={() => setSelectedId(person.id)}>
        <span>{person.name}</span>
        <small>{person.samples.length} {person.samples.length === 1 ? "photo" : "photos"}</small>
      </button>
    </li>
  );

  return (
    <div className="page faces">
      <PageHeader
        title="Face Recognition"
        icon={<Icon name="face" size={26} strokeWidth={2} />}
        className="faces__header"
        actionsClassName="faces__tools"
        subtitle="Watch the camera, review reference photos, and name people."
        actions={
          data && (
            <>
              <span className="faces__count">{`${people.length} people · ${data.total_samples} face samples`}</span>
              <label className="faces__auto" title="While Face Names runs: save each new face as Person N, and add samples to known people">
                <input type="checkbox" checked={data.auto_save} disabled={faces.busy !== null} onChange={(e) => void faces.setAutoSave(e.target.checked)} />
                <span className="faces__switch" aria-hidden />
                Save unknown faces
              </label>
            </>
          )
        }
      />
      {(faces.actionError || (faces.error && data)) && (
        <div className="faces__notice" role="alert">
          {faces.actionError ?? `Reading the known people failed (${faces.error}): showing the last list`}
        </div>
      )}
      <div className="faces__workspace">
        <div className="faces__camera">
          <Panel title="Camera Playback" meta={
            <div className="faces__playback-controls">
              <button type="button" className="btn btn--sm" disabled={!status?.active || switching}
                aria-pressed={Boolean(faceFunction?.enabled && !demo)}
                onClick={() => runtime.setFunction("faces", true, "camera")}>Start face detection · Physical Robot</button>
              <button type="button" className="btn btn--sm" disabled={!status?.active || switching}
                aria-pressed={Boolean(demo)}
                onClick={() => runtime.setFunction("faces", true, "demo")}>Start face detection · Demo</button>
              {faceFunction?.enabled && <button type="button" className="btn btn--sm" disabled={switching}
                onClick={() => runtime.setFunction("faces", false, "camera")}>Stop detection</button>}
              <button type="button" className="btn btn--sm" aria-pressed={expression}
                disabled={!faceFunction?.enabled} onClick={() => setExpression(!expression)}>Expression</button>
            </div>
          }>
            {results?.color ? (
              <ColorStream results={results} waiting="Waiting for a processed camera frame"
                label="Face recognition camera playback" faceLabels={expression ? "expression" : "names"} />
            ) : demo ? <p role="status">Loading demo playback…</p> : (
              <CameraPanel title="Head RGB" streams={stream ? [stream] : []}
                noSource="Waiting for an RGB camera stream" showTools={false} />
            )}
          </Panel>
          {demo ? <Panel title="Camera Status"><p>Demo video</p></Panel> :
            <CameraStatusCard title="Camera Status" stream={stream} missing="Waiting for the face recognition camera source" />}
          {(runtime.switchError || runtime.frozen || (faceFunction?.enabled && faceFunction.detail)) && (
            <p className="faces__notice" role="status">{runtime.switchError || runtime.frozen || (faceFunction?.enabled && faceFunction.detail)}</p>
          )}
        </div>
        <section className="faces__people" aria-label="Name people">
          <h2 className="faces__group-title">Name people</h2>
          {!data ? (
            <EmptyState
              tone={faces.error ? "error" : "neutral"}
              title={faces.error ? "Known people unavailable" : "Loading known people…"}
              description={faces.error ?? "Reading the face database from the backend."}
            />
          ) : people.length === 0 ? (
            <EmptyState
              title="No known people yet"
              description={
                <>
                  {"Start face detection above or enable Face Names on the "}
                  <Link to="/perception">Perception page</Link>
                  {data.auto_save
                    ? ": each new face seen clearly is saved here as Person 1, Person 2, …"
                    : ". Saving unknown faces is off: switch it on above to save new faces."}
                </>
              }
            />
          ) : (
            <div className="faces__body">
              {unnamed.length > 0 && (
                <section className="faces__group" aria-label="To name">
                  <h2 className="faces__group-title">
                    To name <span>{unnamed.length}</span>
                  </h2>
                  <ul className="faces__person-list">{unnamed.map(personButton)}</ul>
                </section>
              )}
              {named.length > 0 && (
                <section className="faces__group" aria-label="Named">
                  <h2 className="faces__group-title">
                    Named <span>{named.length}</span>
                  </h2>
                  <ul className="faces__person-list">{named.map(personButton)}</ul>
                </section>
              )}
              {selected && (
                <section className="faces__group" aria-label="Selected person">
                  <h2 className="faces__group-title">Reference photos and name</h2>
                  <PersonCard key={selected.id} person={selected}
                    others={people.filter((person) => person.id !== selected.id)} faces={faces} now={now} />
                </section>
              )}
              <p className="faces__where">{`Database: ${data.database} · photos in ${data.faces_dir}/<Name>/ are imported when Face Names starts`}</p>
            </div>
          )}
        </section>
      </div>
    </div>
  );
}
