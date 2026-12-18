import { renderToString } from "react-dom/server";
import { MemoryRouter } from "react-router-dom";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { api } from "@/services/apiClient";
import { useFacesStore } from "@/stores/facesStore";
import type { KnownPeople, KnownPerson } from "@/types/faces";
import { FacesPage } from "./FacesPage";

const sample = (id: number) => ({ id, source: "auto", created_at: 0, url: `/api/faces/samples/${id}/image` });
const person = (id: number, name: string, auto: boolean, samples: number[]): KnownPerson => ({
  id, name, auto, created_at: 0, updated_at: 0, last_seen: null, seen_count: 4, samples: samples.map(sample),
});
const DATA: KnownPeople = {
  people: [person(3, "Person 3", true, [31, 32]), person(1, "Alice", false, [11, 12, 13]), person(2, "Person 2", true, [21])],
  auto_save: true, total_samples: 6, faces_dir: "/data/perception/faces", database: "/data/perception/faces.db",
};

function load(data: KnownPeople | null, error: string | null = null) {
  useFacesStore.setState({ data, error });
  return renderToString(
    <MemoryRouter>
      <FacesPage />
    </MemoryRouter>,
  );
}

const card = (html: string, name: string) => {
  const start = html.indexOf(`<article class="fperson`, html.lastIndexOf(`<article`, html.indexOf(`aria-label="${name}"`)));
  expect(start, name).toBeGreaterThan(-1);
  const end = html.indexOf("</article>", start);
  return html.slice(start, end);
};

describe("FacesPage", () => {
  beforeEach(() => useFacesStore.setState({ data: null, error: null }));
  afterEach(() => vi.restoreAllMocks());

  it("lists unnamed people (Person N) to name first, then named people", () => {
    const html = load(DATA);
    expect(html).toContain("Face Recognition");
    expect(html).toContain("3 people · 6 face samples");
    const toName = html.indexOf('aria-label="To name"');
    const named = html.indexOf('aria-label="Named"');
    expect(toName).toBeGreaterThan(-1);
    expect(named).toBeGreaterThan(toName);
    expect(html.indexOf(">Person 3<")).toBeLessThan(named);
    expect(html.indexOf(">Person 2<")).toBeLessThan(named);
    expect(html.indexOf(">Alice<")).toBeGreaterThan(named);
    expect(html).toContain('aria-label="Selected person"');
    expect(html).toContain('aria-label="Name of Person 3"');
    expect(html).not.toContain('aria-label="Name of Person 2"');
  });

  it("each person has an editable name, their face samples, merge and delete", () => {
    const html = card(load(DATA), "Person 3");
    expect(html).toContain('aria-label="Name of Person 3"');
    expect(html).toContain('value="Person 3"');
    expect(html).toMatch(/<button type="submit"[^>]*disabled[^>]*>Save<\/button>/); // nothing typed yet
    expect(html).toContain(">Unnamed<");
    expect(html).toContain('src="/api/faces/samples/31/image"');
    expect(html).toContain('aria-label="Delete face sample 32 of Person 3"');
    expect(html).toMatch(/<option value="1">Alice<\/option><option value="2">Person 2<\/option>/);
    expect(html).not.toContain('<option value="3">');
    expect(html).toContain(">Delete</button>");
    expect(card(load({ ...DATA, people: DATA.people.filter((p) => !p.auto) }), "Alice")).not.toContain(">Unnamed<");
  });

  it("shows the auto-save switch", () => {
    expect(load(DATA)).toMatch(/<input type="checkbox" checked=""\/><span class="faces__switch"[^>]*><\/span>Save unknown faces/);
    expect(load({ ...DATA, auto_save: false })).toMatch(/<input type="checkbox"\/><span class="faces__switch"/);
  });

  it("without people: says how they are added", () => {
    const html = load({ ...DATA, people: [], total_samples: 0 });
    expect(html).toContain("No known people yet");
    expect(html).toMatch(/<a [^>]*href="\/perception"[^>]*>Perception page<\/a>/);
    expect(html).toContain("each new face seen clearly is saved here as Person 1, Person 2");
  });

  it("a read failure: says why", () => {
    expect(load(null, "Backend unreachable")).toContain("Known people unavailable");
    expect(load(DATA, "Timed out")).toContain("Reading the known people failed (Timed out): showing the last list");
  });

  it("actions go to the faces routes with the person's id", async () => {
    const calls: [string, RequestInit | undefined][] = [];
    vi.stubGlobal("fetch", vi.fn(async (url: string, init?: RequestInit) => {
      calls.push([url, init]);
      return new Response(JSON.stringify(DATA), { status: 200, headers: { "Content-Type": "application/json" } });
    }));
    await api.faces.rename(3, "Bob");
    await api.faces.merge(3, 1);
    await api.faces.deletePerson(2);
    await api.faces.deleteSample(31);
    await api.faces.setAutoSave(false);
    expect(calls.map(([u, i]) => `${i?.method ?? "GET"} ${u} ${i?.body ?? ""}`.trim())).toEqual([
      'PATCH /api/faces/people/3 {"name":"Bob"}',
      'POST /api/faces/people/3/merge {"into":1}',
      "DELETE /api/faces/people/2",
      "DELETE /api/faces/samples/31",
      'PUT /api/faces/settings {"auto_save":false}',
    ]);
    vi.unstubAllGlobals();
  });
});
