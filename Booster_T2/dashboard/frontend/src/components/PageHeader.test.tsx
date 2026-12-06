import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import { PageHeader } from "./PageHeader";

describe("PageHeader", () => {
  it("renders title, badges, subtitle and actions in the shared title area", () => {
    const html = renderToStaticMarkup(
      <PageHeader title="Sensors" subtitle="Read-only" badges={<span>MOCK</span>} actions={<button>Go</button>} actionsClassName="sensors__tools" />,
    );
    expect(html).toMatch(/^<header class="page-header">/);
    expect(html).toContain('<h1 class="page-header__title">Sensors</h1><div class="page-header__badges"><span>MOCK</span></div>');
    expect(html).toContain('<p class="page-header__subtitle">Read-only</p>');
    expect(html).toContain('<div class="page-header__actions sensors__tools"><button>Go</button></div>');
  });

  it("omits empty slots and supports the stacked variant", () => {
    const html = renderToStaticMarkup(<PageHeader title="Teleop" stacked className="teleop__header" />);
    expect(html).toContain('class="page-header page-header--stacked teleop__header"');
    expect(html).not.toContain("page-header__badges");
    expect(html).not.toContain("page-header__subtitle");
    expect(html).not.toContain("page-header__actions");
  });
});
