/**
 * Known people of face recognition (backend app/models/faces.py): `/api/faces`.
 * Unknown faces are saved as "Person N" while Face Names runs on the Perception
 * page; the Face Recognition tab renames, merges and deletes them.
 */

export interface FaceSample {
  id: number;
  /** "auto" (saved while Face Names ran) or "photo" (imported from the faces folder). */
  source: string;
  created_at: number;
  /** JPEG of the aligned face crop. */
  url: string;
}

export interface KnownPerson {
  id: number;
  name: string;
  /** Still the automatic "Person N" name. */
  auto: boolean;
  created_at: number;
  updated_at: number;
  last_seen: number | null;
  seen_count: number;
  samples: FaceSample[];
}

export interface KnownPeople {
  people: KnownPerson[];
  /** Unknown faces are saved as new people while Face Names runs. */
  auto_save: boolean;
  total_samples: number;
  faces_dir: string;
  database: string;
}
