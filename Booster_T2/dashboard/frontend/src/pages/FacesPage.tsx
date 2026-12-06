import { Link } from "react-router-dom";
import { EmptyState } from "@/components/EmptyState";
import { PersonCard } from "@/components/faces/PersonCard";
import { Icon } from "@/components/Icon";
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
  const now = performance.timeOrigin + useNow(5000);
  const data = faces.data;
  const people = data?.people ?? [];
  const unnamed = people.filter((p) => p.auto);
  const named = people.filter((p) => !p.auto);
  const card = (p: (typeof people)[number]) => (
    <PersonCard key={p.id} person={p} others={people.filter((o) => o.id !== p.id)} faces={faces} now={now} />
  );

  return (
    <div className="page faces">
      <PageHeader
        title="Face Recognition"
        icon={<Icon name="face" size={26} strokeWidth={2} />}
        className="faces__header"
        actionsClassName="faces__tools"
        subtitle="Unknown faces are saved as Person 1, Person 2, … while Face Names runs on the Perception page. Give them their names here."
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
              {"Check "}
              <b>Face Names</b>
              {" on the "}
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
              <div className="faces__grid">{unnamed.map(card)}</div>
            </section>
          )}
          {named.length > 0 && (
            <section className="faces__group" aria-label="Named">
              <h2 className="faces__group-title">
                Named <span>{named.length}</span>
              </h2>
              <div className="faces__grid">{named.map(card)}</div>
            </section>
          )}
          <p className="faces__where">{`Database: ${data.database} · photos in ${data.faces_dir}/<Name>/ are imported when Face Names starts`}</p>
        </div>
      )}
    </div>
  );
}
