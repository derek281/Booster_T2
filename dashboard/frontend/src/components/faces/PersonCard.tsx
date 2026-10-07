import { useEffect, useState, type FormEvent } from "react";
import type { FacesView } from "@/hooks/useFaces";
import type { KnownPerson } from "@/types/faces";
import { formatAge } from "@/utils/format";

/** Face samples shown per person (the newest are kept in view). */
const SHOWN_SAMPLES = 8;

/**
 * One known person: their face samples, an editable name, merge into another
 * person, delete. A sample that is someone else can be deleted on its own.
 */
export function PersonCard({ person, others, faces, now }: { person: KnownPerson; others: KnownPerson[]; faces: FacesView; now: number }) {
  const [name, setName] = useState(person.name);
  const [into, setInto] = useState("");
  const [confirming, setConfirming] = useState(false);
  // A rename elsewhere (or the save itself) replaces the text; typing is never overwritten by a re-read.
  useEffect(() => setName(person.name), [person.name]);

  const busy = faces.busy !== null;
  const trimmed = name.trim().replace(/\s+/g, " ");
  const changed = trimmed !== "" && trimmed !== person.name;
  const cover = person.samples[0];

  const save = (e: FormEvent) => {
    e.preventDefault();
    if (changed) void faces.rename(person.id, trimmed);
  };

  return (
    <article className={`fperson ${person.auto ? "fperson--auto" : ""}`} aria-label={person.name}>
      <div className="fperson__top">
        <div className="fperson__cover">{cover ? <img src={cover.url} alt={`${person.name} face`} /> : null}</div>
        <div className="fperson__who">
          <form className="fperson__name" onSubmit={save}>
            <input
              value={name}
              maxLength={40}
              aria-label={`Name of ${person.name}`}
              onChange={(e) => setName(e.target.value)}
              onKeyDown={(e) => e.key === "Escape" && setName(person.name)}
            />
            <button type="submit" className="btn btn--primary" disabled={!changed || busy}>
              {faces.busy === `rename:${person.id}` ? "Saving…" : "Save"}
            </button>
          </form>
          {person.auto && <span className="fbadge">Unnamed</span>}
          <p className="fperson__meta">
            {`${person.samples.length} face samples · seen ${person.seen_count}×`}
            {person.last_seen !== null && ` · last seen ${formatAge(now - person.last_seen)} ago`}
          </p>
        </div>
      </div>

      <ul className="fperson__samples" aria-label={`Face samples of ${person.name}`}>
        {person.samples.slice(-SHOWN_SAMPLES).map((s) => (
          <li key={s.id} title={s.source === "photo" ? "Imported photo" : "Saved from the camera"}>
            <img src={s.url} alt="" loading="lazy" />
            <button
              type="button"
              className="fperson__sample-delete"
              aria-label={`Delete face sample ${s.id} of ${person.name}`}
              title="Not this person: delete this sample"
              disabled={busy}
              onClick={() => void faces.deleteSample(s.id)}
            >
              ×
            </button>
          </li>
        ))}
        {person.samples.length > SHOWN_SAMPLES && <li className="fperson__more">{`+${person.samples.length - SHOWN_SAMPLES}`}</li>}
      </ul>

      <div className="fperson__actions">
        {confirming ? (
          <>
            <span className="fperson__confirm">{`Delete ${person.name} and ${person.samples.length} samples?`}</span>
            <button type="button" className="btn btn--danger" disabled={busy} onClick={() => void faces.deletePerson(person.id)}>
              Delete
            </button>
            <button type="button" className="btn" onClick={() => setConfirming(false)}>
              Cancel
            </button>
          </>
        ) : (
          <>
            <select value={into} aria-label={`Merge ${person.name} into`} disabled={busy || others.length === 0} onChange={(e) => setInto(e.target.value)}>
              <option value="">Same person as…</option>
              {others.map((o) => (
                <option key={o.id} value={o.id}>
                  {o.name}
                </option>
              ))}
            </select>
            <button
              type="button"
              className="btn"
              disabled={busy || into === ""}
              title="Move every sample of this person to the chosen person"
              onClick={() => void faces.merge(person.id, Number(into)).then((ok) => ok && setInto(""))}
            >
              Merge
            </button>
            <button type="button" className="btn fperson__delete" disabled={busy} onClick={() => setConfirming(true)}>
              Delete
            </button>
          </>
        )}
      </div>
    </article>
  );
}
