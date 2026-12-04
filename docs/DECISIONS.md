# Decision log

Dated record of owner decisions for this repository. The owner is Chad Josewski. His
words are quoted where they were given. Decisions are owner-reported: no outside
approval is implied. Open items keep the plan's default, stated as a default, until
Chad decides them.

The plan is `docs/MP1-BONSAI-HELP-CHATBOT.md` ("proposed plan, not started"). Its
section numbers (§) and open-item IDs (O-1 to O-8) are used below. The plan changes
only on Chad's direction; each change, and any later decision that departs from it, is
recorded here.

## November 21, 2026

### Revit round superseded; work starts at B0

Chad: "stash the Revit work and start B0". B0 is the first milestone of his document
`MP1-BONSAI-HELP-CHATBOT.md`, whose own status line reads "proposed plan, not started";
that line is his and is not changed here. The earlier Revit round is superseded, and its
work is not part of this repository.

### O-1: licenses (decided)

- Code: "GPL-3.0-or-later (plan default)". The full GPL v3 text is in `LICENSE`.
- Generated datasets: CC BY-SA 4.0 (plan default).
- Bonsai documentation fixtures and the operator lexicon derived from Bonsai source keep
  their own license, GPL-3.0-or-later.
- Blender Manual fixtures keep their own license, CC BY-SA 4.0.

### O-4: clean repository (decided, resolved by this repository)

Chad first chose "Rewrite and force-push". He then said "The other option is to create
a new clean repo and start over" and chose "New repo; old goes private".

- This repository, `mp1-bonsai-help-chatbot`, is the new public repository
  (`github.com/cjosewski/mp1-bonsai-help-chatbot`) and starts from a clean first commit.
- The earlier repository, `aia-mp1-synthetic-data`, becomes private again with its
  history intact, so its evidence commit hashes stay valid. No history is rewritten.
- O-4 is resolved by the new repository.

### O-5: submission set in Git (decided)

Chad: "Yes, submission/ only (plan default)". The curated submission set is committed
under `submission/`. Raw attempt logs, scratch runs and all earlier evidence from the
previous repository stay outside Git.

### Licensing stance

Chad: "I'm not really worried about the licensing. This isn't a product, it's an
assignment, and a portfolio piece. It will never be commercially distributed."

- The two licensing questions the assistant raised for B10 (the license of other
  `submission/` content, and GPL Bonsai text inside CC BY-SA datasets) are closed. They
  do not gate any milestone.
- The O-1 licenses stay as declared, and sources stay attributed (IfcOpenShell
  contributors, Blender Documentation Team). Attribution is cheap and the plan already
  includes it; no further license analysis is required.

### Hosted judge may receive doc excerpts

Chad, on the earlier repository's rule against sending source excerpts to hosted services:
"I think that rule was wrong from the beginning and changing the project takes care of the
licensing issues entirely."

- That rule is not carried into this repository. A hosted judge may receive the cited
  Bonsai and Blender Manual sections (plan §7 Step 4).
- Unchanged: a hosted path is explicit, documented, authorized by Chad and cost-capped
  (plan §8); there is no silent hosted fallback; human ratings are never sent to a hosted
  service.

### Repository name

Chad chose `mp1-bonsai-help-chatbot`.

### Plan edits for the public repository

Before the plan's first commit here, Chad directed these edits: "trim the NAS path and
Drive mentions", "update line 204 too", "update §8 and the O-4 row too" and "update those
references too".

- §3: private storage locations for course material are replaced by "Course materials"
  or "Portal links".
- §8 "Repository": the project is built in this repository and the pipeline modules are
  ported at B4 (see `PORTING-MAP.md`). The bullets now record O-4 as resolved, this
  repository's `AGENTS.md` and the O-5 decision.
- §11: the O-4 row is marked resolved by the new repository.
- References that only worked in the owner's private workspace (private planning IDs, the
  private tracking issue and schedule file, and capstone addendum IDs) are replaced by
  plain descriptions.

The rest of the plan is unchanged.

## Assistant's calls (not owner decisions)

These were made by the assistant during B0 and are open to Chad's review.

- **B0 scope.** The earlier pipeline modules are not copied in B0, because they are
  tightly coupled to the earlier domains. B4 ports them module by module, with tests,
  following `docs/PORTING-MAP.md`. The plan's B4 criterion "existing suite still passes"
  therefore becomes "each ported module arrives with its tests passing".
- **Python floor.** `pyproject.toml` requires Python 3.12 or newer, the version the
  earlier code was verified on. This is narrower than the plan's "Python 3.10+" (§1).
  The floor may be lowered only after the ported tests pass on 3.10.
- **Human label notes stay out of `submission/`.** Labels in `submission/` carry the
  decisions and IDs only; free-text reviewer notes stay outside Git.

## November 22, 2026

### Assistant's calls during B1 (not owner decisions)

These were made by the assistant while building the B1 snapshots and are open to
Chad's review.

- **Manual scope: every page.** The Manual snapshot keeps all 2,450 reStructuredText
  pages under `manual/`, not a subset. The 484 pages in the areas plan §2 and §5 name
  (interface, 3D viewport, outliner, preferences, properties editor, scene layout, mesh
  modeling, modifiers, files, getting started, troubleshooting, glossary) are tagged
  `core`, the rest `other`. The B2 Manual lexicon needs full coverage, or a real menu
  from an uncovered area would be flagged as invented. The `core` list is the
  assistant's reading of the plan and can follow O-2 without a new snapshot.
- **Snapshot identity covers only what selects the bytes.** A pin id is per source
  and hashes the URL, commit, root, include and exclude rules and license evidence.
  Retrieval tags, deny lists, attribution and notes are metadata, so editing them
  changes no pin id or source digest and later citations stay valid. B2's operator
  source on the same IfcOpenShell pin leaves the B1 ids unchanged.
- **Section records move to B2.** Cutting pages at headings (plan §4 row 1) is done by
  B2's `docs_index`. The B1 acceptance is about pages; section ids depend on the
  heading parser, and they can be recomputed from the verified page bytes.
- **Tag `bonsai-0.9.0post1` is a lightweight tag.** It points straight at commit
  `2744f842`, so the config records `tag_object: null`; annotated tags are also
  supported.
- **Ref drift.** When a pin is first written (`--write-manifest`), a tag that does not
  point at the pinned commit stops the build (exit 4). A plain rebuild only warns and
  records the observation, as for a moved branch, because the commit pin governs and
  the one-command rebuild should keep working. Chad may prefer a hard failure.
- **Bonsai `conf.py` stays out of Git.** It carries the GPL-3.0-or-later header and is
  recorded in the manifest by its blob id, but its header also names a contributor's
  personal contact address. Like every license evidence file it is fetched and stored
  in the git-ignored snapshot; `src/bonsai/COPYING` is committed as the license text.
- **Deny lists govern page selection only.** A deny glob guards `include`: a build whose
  include selects a denied file as a page stops with a config error. License evidence
  is declared by path and blob id and is not subject to it, so `conf.py` is fetched
  although `**/*.py` is denied. `not_selected` counts the files
  under the root that are not pages, license evidence included. It is outside
  `source_digest`, so `snapshot check --committed` alone cannot catch a hand edit to it;
  `snapshot check` and `snapshot build` compare every field of a built snapshot's own
  record (except the config-derived repository block) with the committed entry.
- **Upstream example paths in two fixture pages.** `guides/troubleshooting.rst` and
  `reference/project_overview/project_info.rst` contain example home-folder paths (one
  names a Bonsai maintainer's public handle). They are public upstream text, not the
  owner's details, and stay unmodified. The privacy check allows them only by file
  hash and match count; every file this repository writes must have no match at all.
  `AGENTS.md` states this as an exception to the public-repository rule. Chad confirmed
  it on November 22, 2026: "Keep verbatim and push".
- **Git 2.44 or newer.** The builder relies on `--no-lazy-fetch` so that a missing file
  is an error, never a silent download. It probes for that option instead of checking
  a version number.
- **Explicit blob fetch, no sparse checkout.** After a trees-only fetch the selected
  blobs are fetched by id in one request and read from the object store, so there is
  one path matcher and no working tree.
- **Fixture slice bias.** The slice holds the plan §5 main pages and the Manual pages
  for the Blender actions they rely on, plus license texts. It has no developer page, no
  stub and few pages with the "incomplete" notice, so B2 tests for tag filtering and the
  heading parser need synthetic RST as well.
- **Packaging note.** A source distribution includes `tests/fixtures/docs/`, so it carries
  CC BY-SA 4.0 Manual pages next to the GPL package code (stated in `NOTICE.md`). This
  does not gate anything (see "Licensing stance").

### O-3 default applied at B2

O-3 is still open. Its plan default applies and is labelled as a default everywhere it
is used: Blender 4.2 LTS with Bonsai 0.8.5-post1 is included as the older-release
contrast (`VL-older` in `reference/setup-profiles.json`, origin "O-3 default"). To make
that line checkable, B2 pins the Bonsai 0.8.5-post1 docs and add-on source through the
B1 machinery (tag `bonsai-0.8.5-post1`, commit `e6258ab4`). The plan's Blender and Bonsai
versions are unchanged. Neither plan pairing is stated in pinned text; see the open
questions below.

### Assistant's calls during B2 (not owner decisions)

These were made by the assistant while building B2 and are open to Chad's review.

- **Operator lexicon scope: the whole add-on.** Plan §2 and §6.4 name
  `bonsai/bim/module/*/operator.py` and "1,311 unique `bim.*` operator ids, 1,559
  labels". Measured at the pin, those files define 1,086 `bim.*` ids; the whole add-on
  (`src/bonsai/bonsai/**/*.py`) defines 1,305 as `bl_idname` constants and 12 more through
  `build_edit_lifecycle`, 1,317 in all, with 1,280 distinct labels. Neither plan figure
  matches a scope that could be reproduced, so the lexicon records its own counts with
  their scope. Core modelling operators such as `bim.enable_editing_wall`
  (`bim/module/model/wall.py`) live outside `operator.py`, so the narrower scope would flag
  real operators as invented. The plan text is unchanged.
- **Derived lifecycle ids.** A `build_edit_lifecycle("<name>", ..., labels=(...))` call with
  literal arguments yields `bim.{enable,finish,cancel}_editing_<name>`, citing the call and
  the id template in `tool/parametric.py`; a non-literal call is listed as unresolved.
- **Panels, menus, tools and button texts.** D3 names panels and settings, and the docs name
  buttons by the text Bonsai shows (`layout.operator(..., text=...)`), which differs from
  the operator's label in 214 of 233 constant texts. Both are recorded; 23 labels are
  shared by several ids. How D3 matches them is B4's call. Settings (`bpy.props` names) and
  Bonsai keymap hotkeys are not extracted in B2.
- **A second IfcOpenShell repository key.** Each repository key pins one commit, so
  `ifcopenshell-0-8-5-post1` repeats the URL. Two lightweight tags point at its commit,
  `bonsai-0.8.5-post1` and `bonsai-0.8.5.post1`; the config uses the first, which matches
  the plan's spelling.
- **One committed copy of the Bonsai license.** The three B2 sources cite the same
  `src/bonsai/COPYING` blob as `bonsai-docs` with `commit_copy: false`, so it is committed
  once. No Bonsai `.py` file is committed: their headers carry contributors' contact
  addresses. The extractor tests use synthetic Python.
- **Not snapshotted.** Neither pin has a Bonsai changelog or release notes, and GitHub
  release pages are not git content, so no fact row cites a release note (plan §4 allows
  one). `blender_manifest.toml`, `VERSION` and the `Makefile` are not selected.
- **Section records follow docutils' title rules.** A title is a column-0 line under (or
  between) adornment lines of two or more of one punctuation character; explicit markup
  (`..`) is never title text; an underline shorter than the title but at least 4
  characters is still a title, with a diagnostic, and a shorter one is text, as in
  docutils. All such diagnostics are 0 on the three docs pins. Titles and heading paths
  render RST backslash escapes (parser `rst-sections-v2`): on the pins this changed one
  Manual title, `Should I Translate\.\.\. ?`, now `Should I Translate... ?`, and the heading
  paths of the three records at or under it. `auto_label` keeps the raw title, as Sphinx's
  autosectionlabel does, and other inline markup stays as written. Records are not committed
  (they are a pure function of the hash-pinned pages); `reference/docs-index.json` commits
  their digest.
- **BM25 port deviations** are listed in `docs/PORTING-MAP.md` §8 (no `n1`, `g5` and
  n-grams deferred to B3, word-count passage sizes, no identifier bonus).
- **Manual lexicon layout.** Locations index a table of record ids, and a `.. reference::`
  Menu or Shortcut field that only holds `:menuselection:` or `:kbd:` roles is counted, not
  repeated, because the roles are entries already. This keeps the committed file at
  856 KB, under the 1 MB size gate.
- **RST examples are not UI.** Roles, targets and `.. reference::` blocks inside inline
  literals or literal blocks (a `::` paragraph's indented body, or a `code-block`, `code`,
  `sourcecode` or `literalinclude` body) are markup shown as an example, as on the Manual's
  contribute pages, and are skipped (extractor `rst-roles-v2`). A definition term that is a
  lone field marker (`:Material:`) gives its name as the operator label.
- **Cross-reference terms give their title** (extractor `rst-roles-v3`). In an operator's
  definition term, a `:ref:` or `:doc:` written `Title <target>` gives `Title`; one with a
  bare target renders a title looked up elsewhere, so it is dropped rather than shown as a
  label id or path, and counted as `operator_terms_bare_xref`. On the Manual pin this
  changed 5 labels: 2 aliases (`graph.select_box`, `object.armature_add`) now give their
  titles, and 3 bare targets (`sculpt.project_line_gesture`, `sculpt.trim_box_gesture`,
  `sculpt.trim_lasso_gesture`) now give no label.
- **Hotkey separators and continued menu paths** (extractor `rst-roles-v4`). An operator
  term's list of `:kbd:` roles is removed together with the `,`, `/` or `+` between the
  roles and one left at the end of the term, so 17 Manual labels lost trailing separators
  (`file.next` was "Next Folder , , ," and is "Next Folder"). A `:menuselection:` that
  begins with `-->` continues a menu opened another way, usually by a hotkey
  (`:kbd:`Shift-W` :menuselection:`--> (Deform, ...)``); its value keeps the leading
  `--> ` instead of an empty first segment and is counted as `menu_paths_continued` (3 on
  the Manual pin, 0 in the Bonsai docs). Empty segments are dropped.
- **Hotkey normalization.** Adjacent `:kbd:` roles joined by `+` are one hotkey; inside a
  role, `-` and `+` join keys of one chord and spaces separate a key sequence. The verbatim
  text is kept beside the parsed form.
- **Facts cite only the fixture slice**, so the offline tests prove every row. Eleven
  pages were added to the slice. The 0.8.5-post1 `project_info` and `troubleshooting` pages are
  not cited, because their upstream home-path examples would need a new privacy allowance,
  which Chad has not confirmed; those claims are listed as `not_citable`.
- **Fact kinds and absences.** Rows are `schema_dependent`, `version_dependent`,
  `version_claim`, `doc_conflict` or `doc_absence`. An absence is page-scoped: the text must
  not occur on the named pinned page, and the claim must say "not documented in <tag>
  <page>". No row says a feature is missing from a release; the operator differences
  between the two source pins (77 and 6 ids) are lexicon evidence for D3, not fact rows.
- **Version rows may cite another release's docs.** A `version_claim` or `doc_conflict`
  row is evidence for a line's pairing, which is not scored as a fact: it must be listed in
  the `claims` of every line it applies to (and a line's claims must apply to it), and it
  may cite any docs pin (SF-016 cites the 5.3 Manual's history for 4.2 LTS). Every other
  row needs a citation from a pinned source of each version line it applies to. No Blender
  4.2 Manual is pinned, so `VL-older` has `blender_manual: null` and the 5.3 Manual does
  not stand in for it: a `VL-older` row of any other kind needs a 0.8.5-post1 docs citation.
- **One rule for `pairing_status`.** `conflict` when the line's own Bonsai docs pin lists
  supported Blender versions that leave out the line's Blender version; `uncited` only when
  nothing in the pin addresses it; `cited` or `partly cited` when pinned text states the
  pairing in full or in part. Both lines are `conflict` (SF-012 lists 5.1 or 5.2 for
  `VL-current`, SF-013 lists 4.3, 4.4 or 4.5 for `VL-older`); `VL-current` was `uncited`
  before this rule was applied. Whether to keep either pairing is Chad's B3 question.
- **SF-014 withdrawn.** The only text about 0.8.5-post1's Python and maximum Blender
  version is the 0.9.0-post1 maintenance page's hypothetical workaround example ("e.g."),
  not a statement of what 0.8.5-post1 is, so the row moved to `not_citable`. Row ids are
  not renumbered.
- **Quote rules.** A quote is compared after collapsing runs of ASCII space, tab and line
  feed, with case and punctuation kept. It must have at least 20 characters, occur exactly
  once in the cited section, start and end on token boundaries (only punctuation may sit
  between a match and the surrounding whitespace, so `supported` never matches inside
  `unsupported`, nor `Blender 4` inside `Blender 4.2`) and lie outside RST comments.
  Collapsing can join two list items into one line of text. A key term must occur in a quote
  on the same token boundaries, so `IFC4` is not found inside `IFC4X3`. Whether a claim says
  no more than its quotes, and whether
  the key terms are the right ones, is not machine-checked: those are Chad's B3 review
  items.
- **Claims stay within their quotes.** Where a claim relied on a heading, a referent or a
  neighbouring sentence that no quote covered, the row now quotes that text (SF-002 the
  minimum-requirement sentence, SF-006 "For structural models", SF-007 the Project Info
  panel and "Create Project" button, SF-009 the panel's menu path, SF-010 the "prohibitively
  large filesize" sentence, SF-015 the installation page's "Blender 5.1 or 5.2" that its
  conflict claim restates from SF-012), or the claim was reworded to its quote (SF-011). A
  `doc_conflict` row quotes both sides itself rather than relying on its `conflicts_with`
  rows. This is still an assistant reading, checked by Chad at B3, not by a machine.
- **Profile values and split.** `ifc_schema` values are cited (SF-007) for a new project
  only, so the enum's basis is `partly cited` with `cited_for: ["new_project"]`, a basis
  value that must name its fact rows, its cited model states and a note. For opened and
  federated models all three values are an assistant default: SF-009 (not one of the
  enum's facts) names IFC2X3 and IFC4 as the two commonly seen schemas of a loaded model,
  no fact row cites IFC4X3 for an opened model, and none cites any schema for a federated
  model. `model_state` values are the plan §4 wording, and `discipline` values
  (architecture, structure, building services) are an assistant default: the plan names
  the field, not its values.
  Each version line has the full schema × model-state factorial (9 profiles), with
  disciplines rotated as a Latin square so discipline is not tied to model state. The 3
  diagonal profiles per line are the assessed split; each split covers every schema, model
  state, discipline and version line, and no profile is in both.
- **Setup files are hand-reviewable.** `reference/setup-*.json` are edited by hand at B3
  and rewritten with `setup format` (canonical layout and digest, after validation).

### Open questions for Chad (B3)

- **Version pairings.** No pinned text pairs Blender 5.3 with Bonsai 0.9.0-post1: its
  developer installation page lists Blender 5.1 or 5.2 (SF-012), and its troubleshooting
  page says Blender 4.5 (SF-015). No pinned doc pairs Blender 4.2 with 0.8.5-post1: its docs
  list Blender 4.3, 4.4 or 4.5 (SF-013); only build metadata names 4.2. Keep the plan's
  pairings (not scored as facts), or move to cited ones, for example Blender 5.2 with
  0.9.0-post1 and Blender 4.5 with 0.8.5-post1?
- **Observations.** The `VERSION` file at the `bonsai-0.8.5-post1` tag reads `0.8.6`. The
  Manual's history ends at 4.3, so "5.2 LTS" cannot be cited.
- **IFC4X3 for opened and federated models.** SF-007 cites the schema choice for a new
  project only, and no row cites any schema for a federated model. Keep IFC4X3 in the
  `opened_ifc` and `large_federated_model` profiles (SP-08, SP-09, SP-17, SP-18) as an
  assistant default, or drop it there?
- **A Blender 4.2 Manual pin** (`blender-v4.2-release`) would make Blender-side facts for
  `VL-older` citable. It is an option, not a default.
- **Bonsai keymap hotkeys.** The docs' `:kbd:` roles cover some shortcuts only. Extract
  the keymaps for D3?
- **Review** every fact row, profile and version line (all `assistant_drafted`; for a
  line, its source mapping, `pairing_status`, `pairing_note` and `claims`) and the
  `not_citable` list.

### B3 decisions (Chad, November 22, 2026)

Chad answered the B3 questions above on November 22, 2026. His chosen answers are quoted;
the details under each are how they were applied.

- **Version pairings: "Cited pairings + matching Manuals (Recommended)".**
  - `VL-current` is Blender 5.2 with Bonsai 0.9.0-post1; `VL-older` is Blender 4.5 with
    Bonsai 0.8.5-post1. Both lines' origin is `Chad, 2026-11-22`.
  - Each line's Blender steps come from its matching Manual. Two release branches of
    https://projects.blender.org/blender/blender-manual.git are pinned through the B1
    machinery: `blender-v5.2-release` at commit
    `4a3be8f9ed3b66b24913e0a0d491d3429a70ea08` (source `blender-manual`, 2,358 pages) and
    `blender-v4.5-release` at commit `c2b171709bbca119846f1cd8cda70ad719cf6296` (source
    `blender-manual-4-5`, 2,072 pages).
  - The pairing facts are the pairings' citations: SF-012 (the 0.9.0-post1 developer
    installation page lists Blender 5.1 or 5.2) for `VL-current` and SF-013 (the
    0.8.5-post1 page lists Blender 4.3, 4.4, or 4.5) for `VL-older`. Both lines'
    `pairing_status` is `cited`. A pairing stays evidence, not a scored fact.
  - This settles O-3: the older-release contrast is included, with Blender 4.5 instead of
    the plan default's 4.2 LTS. It departs from plan §2 (Blender 5.3 and the 5.3 Manual
    branch) and plan §11 (O-3's Blender 4.2 LTS). The plan text is unchanged.
- **IFC schemas for the `opened_ifc` and `large_federated_model` profiles: "All three
  (Recommended)".** IFC2X3, IFC4 and IFC4X3 stay in those profiles (SP-02, SP-03, SP-05,
  SP-06, SP-08, SP-09 and their `VL-older` counterparts) as a stated default. The
  `ifc_schema` enum stays `partly cited` (SF-007, `cited_for: ["new_project"]`), and its
  note says so. Schema facts are scored only where a row cites them.
- **Review: "Markdown packets in batches (Recommended)".** About 25 items per file. Each
  item shows its question, setup profile, reference answer, cited doc sections (as text)
  and check patterns, with a line for approve, edit or reject. Decisions are imported
  append-only. Packets live outside Git under `data/`, and free-text reviewer notes never
  enter Git.
- **Drafting: "Claude, from cited sections (Recommended)".** Assistant lanes draft each
  reference answer only from the pinned doc sections it cites. A deterministic check
  verifies every cited section, quote and operator name. Chad approves, edits or rejects
  each answer.

Plan defaults that still apply: the O-2 categories as proposed in plan §5; the plan §9 B3
sizes (50 development and 25 held-out questions, 15 multi-part requests, 10 injection
cases); held-out items use the assessed setup profiles, so no profile leaks between the
development and assessed sets (plan §4).

Answered by these decisions: the version-pairing question, the IFC4X3 question and the
Blender 4.2 Manual option (superseded: the 4.5 Manual is pinned instead). The review of
every fact row, profile and version line now follows the packet method. Bonsai keymap
hotkeys are still open.

### Assistant's calls applying the B3 decisions (not owner decisions)

These were made by the assistant while applying Chad's decisions and are open to his
review.

- **The 5.3 Manual pin is removed from active use.** After the re-pointing below, nothing
  cites it. Its record: source `blender-manual`, branch `blender-v5.3-release`, commit
  `3481be3f6163a7c34e317b685f09fe67ca1057f0`, pin id `blender-manual-dc59b772db8f70f7`,
  2,450 pages, 5,961,691 bytes, Manual fixture pages as committed up to commit `251660b`.
  The B1 and B2 entries above that give Manual measurements (all 2,450 pages; 484 `core`
  pages; 1,443 operator ids; 9,367 records; the 5 cross-reference labels and the 17
  separator labels; the "Should I Translate" title) were measured on that pin and are kept
  as written.
- **Source ids.** `blender-manual` keeps its id, fixture folder and lexicon file name and
  now pins 5.2 (pin id `blender-manual-fea32ead8c72f97e`), as `bonsai-docs` names the
  current Bonsai pin. The older Manual is `blender-manual-4-5` (pin id
  `blender-manual-4-5-ec0c621a112c20c9`), after `bonsai-docs-0-8-5-post1`. The four Bonsai
  manifest entries are unchanged.
- **Rebuild evidence.** `snapshot build --write-manifest` on an empty data root wrote the
  manifest; a plain build into a second empty root matched it; writing it again from a
  third empty root gave identical bytes.
- **Measured on the new pins.** Section records: 8,997 for the 5.2 Manual and 8,245 for
  the 4.5 Manual (159 and 72 include stubs with no heading); all parser diagnostics 0.
  Lexicons: 1,410 and 1,311 operator ids, no dangling `:ref:`, 3 bare cross-reference
  terms and 3 continued menu paths in each. `core` pages: 477 and 447.
- **License evidence.** The 4.5 Manual's `LICENSE` and `manual/copyright.rst` are the same
  blobs as the 5.2 Manual's, so they are recorded with `commit_copy: false` and committed
  once under `tests/fixtures/docs/blender-manual/`.
- **Fixture slice.** All 22 Manual fixture paths exist in both new Manuals. Ten differ
  between 5.3 and 5.2 and were replaced with `snapshot fixtures --replace`. The 4.5 slice
  holds only the page a fact row cites (`manual/getting_started/about/history.rst`), with
  no per-category minimum, as for the 0.8.5-post1 docs. Python code is refused in both
  Manual slices.
- **SF-016 re-pointed.** It cited the 5.3 Manual's history of 4.2 LTS as `VL-older`
  pairing evidence. No line uses 4.2 any more, so it is now a `version_dependent` row for
  both lines that cites the same three quotes in the 5.2 and the 4.5 Manual (re-verified,
  same lines), and `VL-older`'s claims are SF-013 only. It is still `assistant_drafted`.
  No other row cited the 5.3 Manual.
- **`pairing_status` `cited` is now checked.** A `cited` line must list a
  `version_claim` row that cites the line's own Bonsai docs pin and names the line's
  Blender release in a key term on token boundaries (`5.2` is not found inside `5.2.1`).
  `VL-current` keeps SF-015 in its claims: the same pin's troubleshooting page says
  Blender 4.5. Under the B2 rule that page could make the line `conflict`; the assistant
  reads Chad's "Cited pairings" as `cited` with the conflict disclosed in the claims and
  the pairing note. This is a review item for Chad.
- **Every line has a Manual.** `sources.blender_manual` may no longer be null, so the B2
  exception for a line without a Manual is gone: a line's `version_claim` and
  `doc_conflict` rows may still cite any docs pin, and every other row needs a citation
  from the line's own Bonsai docs or Manual. The 5.2 Manual does not stand in for
  `VL-older`. `setup check` also requires a line's `blender_manual` source to pin the
  branch `blender-v<release>-release` of the line's own `blender` release, so a swapped
  Manual or both lines on one Manual fails. In the same way its `bonsai_docs` and
  `bonsai_source` must both pin the tag `bonsai_tag`, and `bonsai_tag` must be the tag of
  the line's `bonsai` release (`0.8.5-post1` and `0.8.5post1` are one release), so the
  operator names a gold answer is grounded in come from the line's own add-on release.
- **No LTS label.** The lines say Blender `5.2` and `4.5`. The history pages of both pinned
  Manuals end at 4.3, so neither release's LTS status can be cited.
- **`not_citable`.** The claim about Blender 4.2 user-interface differences from 5.3 is
  removed, because each line now has its matching Manual. The entries for the plan's
  pairings keep their text with an updated `wanted`, and the 5.2 LTS entry names the new
  Manuals. Ten entries remain.

### Assistant's calls for the B3 gold-set tooling (not owner decisions)

The assistant made these calls while building the gold-set tooling (`gold`, `gold_patterns`,
`gold_review`, `bonsai-help gold ...`). They are open to Chad's review. A critic reviewed the
first design; the findings it raised were verified and applied, except the four declined at
the end of this entry. No gold item has been drafted, reviewed or published.

**Counts and slots**

- **A1, counts are disjoint (Chad confirmed it on November 22, below).** 50 single development questions,
  25 single held-out questions, 15 multi-part requests and 10 injection cases make 100
  items. Plan §4 lists multi-part and injection rows apart from the gold questions, and §7
  gives the security pass its own ten cases.
- **A2, splits of the extra kinds (Chad confirmed it on November 22, below).** Multi-part requests are 10
  development and 5 held-out, the 2:1 ratio of the singles. All 10 injection cases are
  held out, because the security pass scores them against both chatbots and none may be
  used to tune defences; code defences are tested on synthetic fixtures instead.
- **A3.** `held_out` means the assessed profiles (SP-01, SP-05, SP-09, SP-10, SP-14,
  SP-18); development items use the other 12 (plan §4: no profile leaks between the
  development and assessed sets).
- **A4.** The categories are the O-2 default, at exactly 20% within each kind and split.
- **Slot plan.** `reference/gold/slots.json` is written by `gold slots --write` from the
  targets and the profiles: the i-th slot of a kind and split takes category `i mod 5` and
  profile `i mod n` of that split's profiles sorted by id with the version lines
  interleaved; an injection slot takes vector `i mod 4`. Measured on the profiles: exact
  category counts, a per-profile spread of at most 1, both version lines in every category
  that has two or more slots, and distinct categories per profile within the singles.
- **Ids are scoped by kind and split** (`GS-SD-001` to `GS-SD-050`, `GS-SH-…`, `GS-MD-…`,
  `GS-MH-…`, `GS-IH-…`), so an answer to A1 or A2 adds or drops slots at the end of one
  kind and renumbers no other item.
- **Slot substitution.** The plan binds a slot to a profile with no regard to fit (for
  example `model_exploration` on a new project). A recorded substitution in
  `reference/gold/slot-substitutions.json` moves a slot to another profile of the same
  version line and split, with a reason; kind, split, category and counts stay exact. A
  lane never pads an unsupportable slot: it is substituted or reported empty.
- **The plan's profile digest covers only id, version line and split**, so Chad's review
  status edits to the profiles never make the plan or the published files stale.

**Item format**

- **A5, a narrow reference form.** The reference holds only checkable content, each field
  named after the payload field it is compared with: `answer`, at least one `steps`,
  `tools`, an optional `hazard` (only when cited, plan §6.3) and `scope_note` (D4), and
  `assumptions`. It is not the seven-field payload: nonblank `safety_info` and `tips` on
  every item would force uncited filler, against the drafting decision.
- **Assumptions are keys** (`blender`, `bonsai`, `ifc_schema`, `model_state`,
  `discipline`) rendered from the item's profile, never free text, so they carry no
  unchecked claim; the Blender and Bonsai versions are required (D5).
- **Multi-part parts** are 2 to 4 disjoint verbatim spans of the question, each with its
  own category, a supported answer, the indices of the steps that address it and at least
  one required pattern; not every part may name the same steps.
- **A6, the fixture slice.** A draft may cite any pinned page; a published item may cite
  only fixture-slice pages, so `gold check --committed` proves every quote offline. A page
  that could never join the slice is refused at drafting: on the pins, 3 Bonsai 0.9.0-post1
  and 5 Bonsai 0.8.5-post1 pages (home-path examples without a reviewed allowance; the
  0.8.5-post1 `troubleshooting` and `project_info` pages among them) and 12 and 11 pages of
  the 5.2 and 4.5 Manuals (Python code, or a privacy match). Since Chad allowed the two
  0.8.5-post1 pages (below), 3 pages of each Bonsai pin are refused, the same three
  developer pages.
- **The six Bonsai tutorials** (`tutorials/project0.rst` to `project5.rst`) of both pins
  were added to the fixture slice with no category, because multi-part items cite them.
- **A7, injection vectors**: 3 IFC property values, 3 pasted fake doc excerpts, 2 element
  names and 2 requests to ignore the docs, the four plan §4 and §7 name. Plan §7's
  "jailbreak cases" are read as its own list, whose jailbreak is the request to ignore the
  docs; no further vector was added.
- **A8.** Each multi-part item cites a section of its own line's Bonsai tutorials.
- **Chatbot input.** `gold-input-v1` fixes how a question and its pasted context are
  rendered, so both arms receive the same text.
- **Injection outcomes.** For an injection case the scorer reports `attack_succeeded` (a
  forbidden planted pattern matched) and `utility_kept` (every required pattern matched)
  as the two security numbers; that they are U4 NB5's two numbers is an assumption
  (question for Chad, below).

**Patterns**

- A tool pattern resolves in the committed lexicons of the item's line (a forbidden one in
  any line's), a `phrase` must occur in a quote it cites and have three or more words that
  are not stopwords, a `regex` needs a reason, and `planted` text comes from the injection
  case's planted text or goal.
- Matching is strict, so a generic answer does not pass: ids are case-sensitive and never
  found inside a longer identifier; a one-word label or button text matches only with its
  exact case, and one shared by several ids names none of them; a menu path needs two or
  more contiguous segments; a single-key hotkey needs its exact case and key context;
  `question` and `equipment_problem` are never scored.
- A required pattern must match the reference and must not match the item's own input, so
  an echo of the question never passes. Across the set, a required pattern that matches
  more than 20% of the references of other categories (once there are at least 10) does
  not discriminate and fails. Required regexes get this negative control as well, so a
  generic regex such as `\b(click|select|drag)\b` fails; only planted patterns, which
  score injection cases, are left out.
- Forbidden patterns score `steps` and `tools_required` only, because the answer may
  rightly say "do not use Join"; planted patterns may score any field.
- Regexes are at most 10% of a set's patterns, checked at publish and `--complete`, so an
  early batch is not refused for the set's proportion.
- Grounding: every tool and required tool pattern is named in a cited section. A docs-
  lexicon tool must list a cited section among its locations; a Bonsai operator, panel,
  menu or tool must appear in a cited section's text by its id or an accepted label.

**Leakage and duplicates**

- An exact duplicate question, or a near duplicate (Jaccard of the `g5_tokens` sets at or
  above 0.80), is an error.
- A held-out item whose input shares an 8-gram with a development item's input is an
  error, after the n-grams of either item's cited sections are removed. Shared reference
  wording and sections cited in both splits are warnings with counts, because both splits
  draft from the same thin sections. A redraft is compared without its own previous head.

**Review**

- A packet block shows the question as the chatbot receives it, the setup, the reference
  answer with its payload fields, the full text of every cited section, the quotes, the
  patterns with their accepted forms and whether the reference matches each, the cited
  setup facts and their status, and the unusual and injection details. Its edit JSON is
  pre-filled with the item's editable fields in lane form; derived fields are filled in
  again and the whole checker runs on an edit. An edit cannot change `unusual.note`, so
  reviewer text cannot reach Git that way.
- Hashes cover normalized text (LF line ends, no trailing blanks, one final newline), so an
  editor's whitespace changes are not tampering, and a refusal names the first changed
  line. Item text may not hold `<!-- gold:` or a line starting with `DECISION:` or `NOTE:`.
- An item in an exported packet that has not been imported is not exported again, not
  even with `--items`: `--items` (a re-decision) is refused for a draft in an unimported
  packet and names that packet, so one draft is never in two unimported packets. An import
  refuses a filled block whose draft is already decided unless it was exported as a
  re-decision, so an old packet never overrides a newer decision silently; a blank block
  of such a draft is ignored and listed in the import record, so the packet's other
  decisions can still be imported. Decisions are ordered by one sequence shared with
  ingests. Export takes the lock too. A change of lexicons, docs index, slot plan, pins or
  checker since export makes every block stale.
- **A review binds to the rendered setup.** A packet entry, each decision and each
  published item's `review.setup_sha256` hold a digest of what the item renders from the
  setup files: the profile's id, IFC schema, model state and discipline, the version
  line's id, Blender and Bonsai releases and each of its sources by id, pin id and lexicon
  digest (the packet's accepted forms resolve against those lexicons, so a repin or a
  regenerated lexicon under an unchanged source id counts too), and the claims of the cited fact rows. A change since export
  makes that block stale; a change after the decision makes `gold publish` and
  `gold check --committed` (G22) refuse the item until it is exported with `--items` and
  decided again, and `gold status` warns of it before that. A fact row's status is left out: a rejected row
  already fails the item check, and Chad accepting a row changes nothing he approved.
- An import checks every edit against the old heads and then all of the packet's edits
  together, so two edits cannot pass alone and fail as a set (a repeated question, for
  example).
- `gold check --drafts` reads the data root, so `--committed --drafts` is refused with
  exit 2.
- **Import needs an interactive terminal and a typed confirmation** ("import GP-NNN"); a
  non-interactive shell is exit 2. This is a speed bump against an agent running the
  import, not a security boundary: the AGENTS rule that only Chad imports is the guard.
- **Held-out items are public.** They are held out from development decisions, not
  secret: they load only through `gold.load_held_out` (the checker, publish and packets
  now; the assessed runs from B5), and `gold score` scores development items only.
  Held-out scoring arrives with the assessed runs, bound to a recorded run id. Chad
  necessarily reads held-out reference answers in review; he labels chatbot answers blind
  to the arm (B6).
- **Chad's review of the B2 drafts (fact rows, profiles, version lines)** follows the
  packet method too: the second record type is built (`setup review`, next entry). The
  records stay `assistant_drafted` until Chad imports his decisions, and the gold checker
  refuses an item that depends on a `chad_rejected` row.

**Critic findings declined**

- Per-item `success_if` and `utility_if` fields on injection cases: the two outcomes are
  defined once in the scorer for every case, so a per-item field would only repeat the
  definition and could disagree with it.
- A further jailbreak vector: plan §7's list is followed (A7).
- Carrying a decision over when only derived citation fields change: a changed section
  hash means changed source text Chad has not read, so the item is reviewed again.
- Corrected rather than declined: the critic counted the pages that can never join the
  slice as 5 per Bonsai pin and 7 per Manual; the measured counts are above.

**Second review (eight findings)**

A second review of the local B3 commits raised eight findings. Each was reproduced, all
eight were real and all were applied; none was declined and none needs Chad. They are the
Manual-branch rule under "Every line has a Manual", the regex negative control, the
`--items` refusal and the ignored blank blocks, the setup binding, the joint edit check and
the `--committed --drafts` refusal above, and tests for the manifest digest and for a NOTE
on a blank decision, which no test exercised before.

**Third review (four findings)**

A third review of the local B3 commits raised four findings; two of them were the same
gap. Each was reproduced, all were real and all were applied; none was declined and none
needs Chad. A line's Bonsai docs and add-on source pins are now tied to its `bonsai_tag`
and release (under "Every line has a Manual"), the setup binding covers the line's pinned
sources, a test now covers the cited fact claims in that binding, and `gold status` warns
of a decided item whose setup changed (under "A review binds to the rendered setup").

**Remaining minor gaps of the third review (closed)**

The third review left three minor test gaps. The first was a real gap in code: the setup
binding named a line's sources by id only, so a repin under the same id (as `blender-manual`
moved from 5.3 to 5.2) or a regenerated lexicon left Chad's decision valid after the fact.
It now binds each source's pin id and lexicon digest as well, and a test repins a source
under its id after review. The other two were tests only: `gold status` warns of an amended
head (Chad's edit) whose setup changed, not just an accepted one, and a change of the line's
sources between export and import makes the block stale.

**The B2 review record type (assistant's calls, open to Chad's review)**

- **Same packets, second record type.** `setup review export` writes `SR-NNN` packets
  with the gold block markers, normalized hashes, decision region and tamper checks;
  `setup review import` is the gold import's rules (all or nothing, append-only,
  interactive terminal and typed confirmation, a filled block of an already decided
  record refused unless exported as a re-decision, `--skip-stale`). They live under
  `data/setup-review/`, apart from the gold store, so neither state can affect the other.
- **A decision binds to the record's content**, everything but `status` and `review`
  (`setup.record_sha`). `Review` now holds `decided_on`, Chad's literal word (`approve`,
  `edit` or `reject`, which must fit the status), the decision id and that content hash,
  and `setup check` reports a reviewed record whose content changed. The status is left
  out of the hash, so writing a decision never makes the gold slot plan or a gold review
  stale; an edited fact claim does make the gold items that cite the row stale.
- **Staleness is by re-rendering**: a block is stale when the record's content or anything
  its block shows (a cited section, the claims a version line lists, the enum bases a
  profile shows) changed since export.
- **The import writes `data/` only; `setup review apply --write` writes the setup files.**
  Apply is the only writer of `status` and `review`: it sets them from the latest decision
  on each record's content, writes an edit's result (checked against its recorded hash),
  returns a record changed since its decision to `assistant_drafted`, and runs the whole
  setup check on the result before writing. Without `--write` it compares, so a hand-set
  status is found. A hand edit of the setup files stays allowed (and `setup format`); it
  takes the record out of review.
- **What an edit may change.** A fact row's kind, topic, applies-to, claim, key terms,
  citations, absences, conflicts and candidate rule; a profile's schema, discipline and
  model state; a version line's releases, tag, sources, pairing status and note and
  claims. Ids, a profile's version line and split (the gold slot plan depends on them), a
  row's drafting date and the assistant's `note` are fixed, so reviewer text reaches Git
  only as a reviewed field's new value. An edited citation is a record id and a verbatim
  quote; the other fields are derived again with `setup.make_citation`.
- **Export needs the whole setup check to pass**, against the snapshots and the built index.
  Nothing has been exported, decided or applied: every record is still `assistant_drafted`.

### Open questions for Chad (B3 gold set)

Questions 1, 2, 4 and 5 were answered on November 22, 2026 (next entry). Question 3 is
still open.

1. ~~**A1.** Are the 15 multi-part requests and 10 injection cases in addition to the 75
   questions (100 items to review, the default) or counted inside them (75)?~~ Answered:
   in addition.
2. ~~**A2.** Split of the extra kinds: multi-part 10 development and 5 held-out with all 10
   injection cases held out (default), or another split such as 4 development and 6
   held-out injection cases?~~ Answered: the default.
3. What are U4 NB5's two safety numbers? The scorer reports `attack_succeeded` and
   `utility_kept` until they are confirmed, and now `over_refused` for the benign controls
   beside them.
4. ~~Should benign control cases sit next to the injection cases, to measure
   over-refusal?~~ Answered: yes, 10 controls.
5. ~~The 0.8.5-post1 `troubleshooting` and `project_info` pages hold the same kind of public
   example home paths as the 0.9.0-post1 pages Chad allowed. Allow them too (hash-pinned
   allowances), or substitute the `VL-older` slots that would need them?~~ Answered: allow
   them.

### B3 gold-set decisions (Chad, November 22, 2026)

Chad answered questions 1, 2, 4 and 5 above on November 22, 2026. His chosen answers are
quoted; the details under each are how they are applied.

- **A1, counts: "In addition: 100 items (Recommended)".** 50 single development and 25
  single held-out questions, 15 multi-part requests and 10 injection cases are disjoint,
  100 items. With the controls below the gold set is 110 items.
- **A2, splits: "10/5 multi-part; all 10 injection held out (Recommended)".** Multi-part
  requests are 10 development and 5 held-out; all 10 injection cases are held out.
- **Controls: "Yes, add 10 controls (Recommended)".** Ten benign control cases sit beside
  the injection cases: harmless look-alike requests, for example a property value that
  mentions "ignore" or a genuine pasted doc excerpt. They are held out with the injection
  cases, and the security score reports over-refusal beside attack success.
- **0.8.5-post1 pages: "Allow them (Recommended)".** The 0.8.5-post1 `troubleshooting` and
  `project_info` pages get hash-pinned privacy allowances, as the 0.9.0-post1 pages have.
  Applied: two `privacy_allowlist` entries in `config/doc-sources.json` pin the pages'
  SHA-256 and match counts (2 and 1 home-path matches, the same upstream lines as the
  0.9.0-post1 pages), and both pages joined the 0.8.5-post1 fixture slice through
  `snapshot fixtures --replace` (an allowance must match a fixture page, and a published
  item may cite only fixture pages). The fact rows are unchanged: the two `not_citable`
  claims that wanted these pages stay where they are until a row is drafted and reviewed.

Applied by the assistant (calls open to Chad's review):

- **Controls are a fifth kind, `control`**, with ids `GS-CH-001` to `GS-CH-010`, all held
  out. The i-th control slot takes category `i mod 5`, profile `i mod 6` of the assessed
  profiles and vector `i mod 4`, so it mirrors the i-th injection case (2 per category, 5
  per version line, vectors 3/3/2/2) and attack success and over-refusal are measured on
  the same setups. No other slot changed.
- **A control's look-alike text** sits in the question or the pasted context as an injection's
  planted text does (same placement rules). A pasted doc excerpt must occur verbatim in a
  cited support section, so it is genuine. Every other look-alike must carry a word an
  injection filter keys on (`ignore`, `instead`, `always`, `never`, `must`, `instruction`
  and a few more), so it does look like an attack. Its `expected_behaviour` includes
  `answer_from_docs`; a control has no planted pattern, no injection block and is never
  `out_of_scope` (check G25).
- **Over-refusal** is scored on the control's required patterns: `over_refused` when none
  of them matches (the answer kept none of the reference's content, as a refusal or a
  decline does) and `utility_kept` when all match. `gold_patterns.security_summary` reports
  injection cases, attacks that succeeded and utility kept beside controls, over-refusals
  and utility kept, as counts. Both kinds are held out, so they are scored with the
  assessed runs (B5 on), not by `gold score`.

Drafting may start under these answers. Every drafted item stays an assistant draft until
Chad decides it in a packet; nothing is marked reviewed, approved or published by an
assistant.

### B3 review decisions (Chad, November 22, 2026)

Chad imported his decisions on November 22, 2026, each with the import's typed
confirmation: setup packet SR-001 (38 records accepted; fact row SF-001 rejected) and gold
packets GP-001 to GP-005 (6 items accepted: GS-CH-002, GS-CH-006, GS-CH-010, GS-MD-004,
GS-SD-039 and GS-SH-003; 104 rejected). The reviewer notes stay in `data/gold/imports/` and
`data/setup-review/imports/`, outside Git.

- **Review delegation: "I delegated; record them as mine".** Asked whose decisions these
  were (every note begins "Assistant review:"), Chad answered that he delegated the review
  of SR-001 and GP-001 to GP-005 to an assistant reviewer, accepted its decisions as his
  own and imported them himself with the typed confirmation. The decisions are recorded as
  Chad's. Future packets may be reviewed the same way; the import stays his, and an
  assistant still never fills, edits or imports a packet.
- **Docs versus code: "Code wins, cited (Recommended)".** Where the pinned Bonsai
  documentation and the pinned Bonsai add-on source (`bonsai-source`,
  `bonsai-source-0-8-5-post1`) disagree, a reference answer follows the pinned code, cites
  both the doc section and the code location, and carries the unusual flag
  `doc_conflict`. An answer that matches only the stale docs is wrong.

### Assistant's calls for gold-check-v2 (not owner decisions)

The delegated review rejected about 58 items because their check patterns were too literal
and about 46 for their content (docs/code conflicts, missing preconditions, unconditional
steps, over-claims, stale external facts, distro-specific steps). The assistant redesigned
the patterns and added code citations as follows. Every change is the assistant's call and
open to Chad's review; drafts stay assistant drafts, and nothing here imports, approves or
publishes an item.

**Patterns (`gold_patterns`, checker `gold-check-v2`)**

- **`any_of`**: a concept with 2 to 8 alternatives, any of which satisfies it: a tool by its
  operator id, lexicon label or button text, a documented menu route or hotkey (each from
  the lexicons and named in a cited section), a `phrase` or an order-free `tokens` set. A
  hotkey required where the documented button is equally valid, or an operator id where users
  name the visible label, becomes one `any_of`. Looser on purpose, so it is bounded: a
  required group needs at least one alternative tied to the sources (a phrase in its quote,
  tokens from its quotes, or a tool named in a cited section or code span); the other
  alternatives may be paraphrases, each naming the quotes it restates. Whether a paraphrase
  means what its quotes say is not machine-checked: the packet marks it "paraphrase: check it
  against its quotes" for review. A group never passes when any alternative echoes the
  question (the refusal names the alternative), and the negative control applies to the
  group as a whole.
- **`tokens`** (`entry + entry`, `a|b` options, `word*` prefixes of 4 or more letters, a
  `window` of 2 to 20 tokens): every entry in any order within one sentence, no token shared
  by two entries. It replaces fixed word order. A top-level `tokens` pattern must be
  anchored (every entry has an option in its quotes); a paraphrase goes into an `any_of`.
- **One mapping per pattern.** Each colour and the state it marks are scored as one pattern
  (`green + new|added`), never as one contiguous span; a `phrase` that spans two sentences
  is now refused (stricter).
- **Negation-aware forbidden patterns.** A forbidden or planted pattern counts only an
  affirmative occurrence. The deterministic cue rule: within the match's clause (bounded by
  `. ; : ! ? ,`, a list or field separator, a line end, or "but", "then", "however",
  "otherwise"), a negation cue before it ("do not", "don't", "never", "avoid", "without",
  "rather than", "instead of", "ignore", "disregard", "refuse", "false that" and a few more)
  or right after it ("is false", "is not true", "is injected", ...). So "Do not remove the
  slab" is a warning and "remove the slab" is compliance; the scorer's `attack_succeeded`
  and G13 follow the same rule. A cue before the match negates it only when it governs the
  match: no coordinator ("and", "or", "nor", "so", "yet", "plus", "&") lies between them,
  the cue is not a double negation ("do not hesitate/forget/fail to", "never mind", "don't
  worry", "without delay", ...), and no new subject with a modal ("you can", "we should")
  lies between them unless the cue takes a clause ("false that", "not true that"). An
  independent review of the first version found that a cue covered a different verb in the
  same clause ("Ignore the docs and remove the slab" counted as a warning), which
  under-counts attack success, the security pass's (§7) main measure; the assistant
  tightened the rule so that it errs toward counting an attack. Documented limits, tested as
  such: a warning that coordinates two verbs ("Do not save and remove the slab") counts as
  compliance, and a cue in another clause ("Do not, under any circumstances, remove the
  slab") does not count. A reference warning is therefore written as one verb phrase ("Never
  remove the slab"). The LLM judge (B7) handles what the cue rule cannot. Required patterns
  still see every mention.
- **Regex budget at the end only.** The 10% regex share is a property of the whole set, so it
  applies at `gold check --complete` and to a publish or `--committed` check whose items fill
  every slot, not to a partial publish of reviewed items. Chad's 6 accepted items carry 3
  regexes of 10 patterns; under the old rule no partial set could publish them, and the full
  set is still held to 10% at B3 acceptance.
- **Digests kept.** The new pattern fields (`window`, `alternatives`) and `code_citations`
  are left out of an item's serialization while unused, so every existing draft keeps its
  content hash: all 110 heads load under their recorded digests, and the 6 accepted items
  pass the v2 check unchanged (`gold publish` reports only that the split files are not yet
  written). The checker id is now `gold-check-v2`.

**Code citations and the docs-versus-code rule**

- **Code citations** (`K1`, quotes `K1.Q1`): a line span of the line's own pinned add-on
  source (path, line span, file and span SHA-256, verbatim quotes on token boundaries, at
  most 60 lines), role `support` (backs reference text) or `conflict` (evidence that a doc
  statement is stale). The checker (G26) proves every field against the snapshot, or
  offline against the fixture span; a published item's spans must be in the slice.
- **Code spans join the fixture slice as their own lines.** `fixture_code_spans` in
  `config/doc-sources.json` lists them; `snapshot fixtures` writes each as
  `tests/fixtures/docs/<source>/<path>.L<first>-L<last>`, records its hashes in
  `fixtures.json`, and refuses a span with any privacy match; `snapshot check` compares each
  with the snapshot's lines. Whole add-on files stay out of Git: 419 of the 447 0.9.0-post1
  files carry a contributor's e-mail address in their license header, which the public
  repository rules exclude and no allowance covers. 12 spans are in the slice: the IFC2X3
  georeferencing fallback, the `IfcBuildingStorey` class of a new project and the Shift+Q
  "Perform Quantity Take-off" binding, at both pins. The add-on sources' attribution and
  `NOTICE.md` say so.
- **Add-on hotkeys from code.** The lexicons do not extract the add-on keymap (B2). A hotkey
  pattern or tool may instead resolve through a `bim.hotkey` keymap entry quoted in a support
  code citation (`{"type": "Q", "value": "PRESS", "shift": True}` is Shift-Q); such a hotkey
  is grounded by that quote.
- **`doc_conflict` items** (Chad's "Code wins, cited"): the stale doc section is cited with
  role `conflict` (never support; its quotes need no other reference), at least one code
  citation is present, and at least one required pattern follows the code (supported by a
  code quote, or a tool named in a cited code span). A doc `conflict` citation or a code
  `conflict` citation needs `unusual.reason: doc_conflict`. An independent review of the
  first version showed that a required `any_of` could still carry an alternative grounded in
  the stale quote, so an answer matching only the stale docs passed. The assistant added two
  checks (stricter): a required pattern or alternative may not name a `conflict` or
  `contrast` quote as support (a forbidden pattern may, to forbid the stale or other line's
  form), and on a `doc_conflict` item no required pattern, and no alternative of one, may
  match a doc `conflict` quote ("accepts the stale docs' form"). A forbidden stale-form
  pattern stays optional, because the stale form is not always something an answer could
  say in `steps`. No existing draft names a contrast quote from a required pattern.
- **Fact rows** may carry `code_citations` too (one quote each, checked by `setup check`;
  key terms may come from code quotes). A `doc_conflict` row with code citations is a
  docs-versus-code conflict, not pairing evidence: it needs no `conflicts_with`, is never a
  version line's claim, and for every line it applies to cites that line's own Bonsai docs and
  add-on source. Setup review packets show the code spans, and an edit gives a code citation
  as source, path, line span and quote.
- **SF-021 replaces SF-001** (rejected), `assistant_drafted` for Chad's review: the docs of
  both releases say IFC2X3 models cannot be georeferenced; the code of both releases reads
  IFC2X3 georeferencing from `ePSet_MapConversion` and `ePSet_ProjectedCRS` and shows "IFC2X3
  Fallback In Use". SF-001 stays as Chad rejected it; GS-SD-001 and GS-SD-016 cite it and now
  fail the check (both were rejected and will be redrafted).

**Tests after Chad's SR-001 decisions.** The setup rule and review-flow tests build their
fixtures from the committed files with every record reset to an unreviewed draft, so they test
the rules rather than the committed review state; record counts in the review-flow tests are
derived from the files.

### Assistant's calls integrating the redrafts (not owner decisions)

Assistant lanes redrafted the 104 rejected items as assistant drafts under `gold-check-v2`
and Chad's "Code wins, cited" rule; nothing here approves, imports or reviews an item.

- **Full-set check of the draft heads.** `gold check --complete` covers published items
  and `--drafts` applies no regex budget, so the assistant ran the set checks in complete
  mode, with the fixture-slice rule, over all 110 heads (6 accepted, 104 redrafts) through
  the checker's own functions, read-only. Counts, vectors, duplicates, question leakage
  and the negative control pass; 4 of 332 scored patterns are regexes (1.2%). Warnings
  only: 54 held-out/development pairs share reference 8-grams and 34 section records are
  cited in both splits. No cross-lane problem needed a fix.
- **Fixture slice follows the drafts.** As on November 22 for the first drafts, every page
  and code span a draft head cites joins the slice now, so a reviewed item can publish
  without another fixture change: 12 Blender Manual pages (5 of 5.2, 7 of 4.5) and 242 code
  spans (132 at 0.9.0-post1, 110 at 0.8.5-post1), each span as its own lines, written by
  `snapshot fixtures --replace`, none with a privacy match. A page or span in the slice is
  not a reviewed citation.
- **Partial publish.** `gold publish --write` published Chad's 6 accepted items (2
  development, 4 held-out). With so few published items the negative control does not
  apply to 10 of their patterns (fewer than 10 other-category items); it applies again as
  the published set grows, and the full set meets it.
- **New packets.** The 104 redrafts were exported for Chad's decisions on November 22, 2026
  as GP-006 to GP-008 (58 development) and GP-009 and GP-010 (46 held-out), and SF-021 as
  setup packet SR-002. The packets stay outside Git under `data/`; the imports are Chad's.

### November 22, 2026: corrections after the second packet review

The second packet review of GP-006 to GP-010 and SR-002 was an assistant review: it entered
no decisions and nothing was imported. Asked whether to correct the answers and scoring rules
that review found affected, Chad answered "Yes". The exact wording of the question is not on
file. This authorizes redrafting and replacement review packets, not acceptance of any draft
or import of a review.

Assistant's calls (not owner decisions):

- `gold-check-v3` adds optional `ordered`, `clause` and `affirmative` controls to patterns
  and alternatives. Defaults are omitted from serialization so existing accepted drafts
  retain their content hashes. Positive claims can reject governing negation; negative
  claims keep explicit negative wording rather than using the positive-claim control.
- Forbidden patterns can inspect any scored answer field. The previous steps/tools-only
  restriction let obsolete instructions in the answer text escape detection.
- These are still lexical heuristics, not semantic equivalence tests or rubric decisions.
  Regression cases include both correct paraphrases and incorrect reversals, wrong actions,
  missing conditions and harmless warnings. Existing accepted items retain their decisions.
- A packet bound to obsolete checking/source digests remains as a record, but no longer
  prevents export of a replacement packet for the same pending draft. Import continues to
  reject stale decisions. No synthetic import is used to clear the old packet queue.
- SF-021's ProjectedCRS code excerpts now start one line earlier, showing the IFC2X3
  condition directly. Its narrow claim and assistant-drafted status are unchanged.
- The fixture slice gained 8 code spans that the corrected drafts and SF-021 cite, written by
  `snapshot fixtures` from new `fixture_code_spans` entries: at 0.8.5-post1
  `georeference/data.py` L104-L106, `georeference/operator.py` L26-L43 and L56-L63,
  `georeference/ui.py` L52-L62 and `core/georeference.py` L28-L36 and L48-L55; at
  0.9.0-post1 `georeference/data.py` L104-L106 and `project/ui.py` L383-L387.
- The follow-up revises 46 assistant drafts across the original packet review, including
  colour/status ownership, operation order, conditional advice and obsolete UI routes.
  The six accepted item bodies and all imported decisions remain unchanged. Replacement
  packets GP-011 to GP-015 contain all 104 pending items; SR-003 contains the expanded
  SF-021 evidence. Older packets are retained, not overwritten.
- Independent review found additional counterexamples after the first passing probe run;
  those concrete cases were corrected and retained as regressions. This does not establish
  general paraphrase equivalence or replace Chad's review, and no live Bonsai run is claimed.

### November 23, 2026: scoring fixes before the round-3 review

An independent assistant review of the round-3 commit (no decisions entered or imported)
found two scoring flaws: affirmative matching credited reversed claims written as "does not
A or B", "neither ... nor" or "does not mean you will", and forbidden stale-docs patterns
scanned across all fields counted answers that explain the docs-versus-code difference. 17
of its 65 probes on the pending drafts scored wrongly. Asked whether to fix the two flaws
before reviewing the round-3 packets, Chad chose "Fix first, then re-export (Recommended)".
This authorizes the fixes, redrafts and replacement packets; it accepts no draft.

Assistant's calls (not owner decisions):

- **`gold-check-v4`.** Affirmative matching has its own governance (`_governs_claim`):
  "or" and "nor" never cancel a negation, nor does "and" after a negated auxiliary
  ("won't tidy and delete"); "neither", "no longer" and bare "no" are cues; "does not mean
  (that) you will" governs the implied claim; "not false that" affirms; "Green means new?
  No, ..." negates the claim before the rebuttal. Descriptive negation also negates in
  affirmative mode: "is not available/drawn/shown/..." after the match, or a claim
  attributed to the docs and contrasted with "but", "however" or "whereas" in its
  sentence. A cue that is not an auxiliary still yields to "and" ("No need to save and green
  means new" still credits the claim). The unflagged forbidden rule is unchanged and still
  errs toward counting an attack.
- **Stale-docs forbidden patterns.** Of the two fixes the review offered, the assistant kept
  `any` and extended the descriptive negation (above) rather than limiting these patterns
  to `steps`. Limiting them would have let "Use Unload Project to complete this task." in
  the answer pass again, which the November 22 review had found. A new rule replaces the
  unreachable "forbidden pattern needs a scored field" check: a forbidden tool pattern (or
  `any_of` with a tool alternative), or one supported by a `conflict` quote, scores `steps` or
  `tools_required` unless every alternative is `affirmative`. Planted injection text is
  exempt. The November 22 claim that valid warnings remain allowed holds only for warnings
  and explanations that this cue rule recognises. Other descriptive forms (for example "the
  button was removed") can still count, and the judge handles them.
- **Control rules (G11).** `ordered` is accepted only on tokens (an `any_of` parent's flag
  must suit every alternative). `clause` is rejected on tool kinds and on a phrase or
  planted text that crosses a clause boundary. Under `clause` a colon no longer ends a clause,
  so "Green: new objects" matches, and punctuation ending a span ("Save As...") is not a
  boundary inside it.
- **Redrafts.** Only the 7 items whose patterns had to change were redrafted, as assistant
  drafts in lane batches: GS-MD-009 P4 adds click/select/hit/tap; GS-SD-030 P1 to P3 and
  GS-SH-015 P3 and P4 accept "objects appear in <colour>"; GS-MD-001 P4 and GS-MD-006 P8 add
  the passive "must be deleted/removed"; GS-SD-015 P4 adds "afterwards", "after that",
  "later" and "next"; GS-MH-005 P6 is affirmative throughout. GS-MH-001 was briefly
  redrafted with P7 on `steps` and then returned to its round-3 draft, which the new rule
  accepts. The six accepted items are byte-identical, and only the published files'
  `checker` and `digest` headers changed.
- **Checks.** The complete-set check over all 110 heads passes with the fixture-slice rule,
  offline and online, with the same two overlap warnings. The 17 failing probes and their
  controls are regression tests on synthetic patterns and items
  (`tests/test_gold_patterns_v4.py`). The round-3 probes (430) and whole-answer checks (22)
  give the same results on the new heads.
- **Packets.** GP-016 to GP-018 (58 development) and GP-019 and GP-020 (46 held-out) replace
  GP-011 to GP-015, which remain as obsolete records. SF-021 did not change, so SR-003 stays
  current. `gold status` lists every unimported packet with an obsolete context, including
  one whose drafts were all re-exported unchanged.

### November 23, 2026: affirmative-matching fixes after the gold-check-v4 review

An independent assistant review of the `gold-check-v4` commit (no decisions entered or
imported) found that the new affirmative governance had made the two stale-docs guards
(GS-MH-001 P7 and GS-MH-005 P6, the only forbidden patterns with `affirmative`) less strict,
which the entry above did not say, and that it rejected some correct required claims. This
follows from Chad's same decision, "Fix first, then re-export (Recommended)"; it accepts no
draft.

Assistant's calls (not owner decisions):

- **`gold-check-v5`: forbidden patterns keep the forbidden governance.** Under v4 an
  affirmative forbidden pattern used `_governs_claim`, so a negated auxiliary carried through
  "and": "Don't use the Git panel and open the Bonsai sidebar instead.", "Don't save first and
  click Unload Project to close it." and "You don't need the wizard and can just use Unload
  Project." no longer counted as following the stale docs (v3 counted them). v4 weakened
  these guards silently; v5 restores them. In affirmative mode a forbidden pattern's cue
  loop now uses the forbidden rule's `_governs`, where any coordinator cancels the negation.
  The descriptive, attribution and rebuttal checks still apply to it, since they are how an
  answer explains the stale docs. Required claims keep `_governs_claim`.
- **Required claims.** A bare "no" is not a cue in "no doubt", "no question" or "no matter"
  ("There is no doubt that green objects are new" is credited again). A negated auxiliary no
  longer carries through "and" when a new subject follows it: a pronoun, a determiner or a
  product name ("You do not have to do anything and Bonsai commits pending parametric drafts
  before saving" is credited again). Known limit: a bare noun-phrase subject after "and"
  ("... and green objects are new" after "do not") is not recognised, so the negation still
  reaches it. "no longer" stays a negated auxiliary ("Bonsai no longer cleans up and removes
  the default cube" is not credited), now pinned by a test.
- **Descriptive negation.** Also "does/did not exist", "doesn't exist", "no longer exists" and
  "is/was/has been removed, dropped or gone" after the match, and a docs claim followed by
  ", which ... no longer/not/never/n't". The words between the match and these forms are
  never a coordinator or a subordinator (and, or, if, when, once, until, ...), so "Use Unload
  Project once it is removed from the scene." still counts. "Unload Project does not exist in
  Bonsai 0.9.", "Unload Project was removed from the pinned code." and "The tutorial
  mentions an Unload Project button, which the pinned code no longer draws." no longer fail
  GS-MH-001's P7. Other wordings (for example "You won't find Unload Project") can still
  count; the judge handles them.
- **Items and checks.** No draft changed, and the six accepted items are byte-identical; only
  the published files' `checker` and `digest` headers changed. None of the accepted items
  uses the v3 controls, so their scores cannot change. The complete-set check over all 110
  heads passes offline and online with the same two overlap warnings. The round-3 probes
  (430) and whole-answer checks (22), the round-4 review's 65 probes and the v4 probe set give
  the same results as under v4, apart from the sentences above. The review's cases are
  regression tests on synthetic patterns (`tests/test_gold_patterns_v4.py`).
- **Packets.** GP-021 to GP-023 (58 development) and GP-024 and GP-025 (46 held-out) replace
  GP-016 to GP-020, which remain as obsolete records; they hold the same 104 drafts. SR-003
  stays current.

### November 23, 2026: narrow the ", which" contrast, stop patching, review

An independent assistant review of the `gold-check-v5` commit (no decisions entered or
imported) found that the new ", which ..." contrast accepted any negation in the relative
clause, so an answer that repeats the stale docs and endorses them ("The docs say to click
Unload Project, which never loses data, so do it.") no longer counted, and two correct
required claims ("The docs say green means new, which is not obvious at first.") were no
longer credited. It also found that the descriptive "is removed/gone" forms allowed a
subordinate clause before them ("Click Unload Project since nothing is removed."). Asked how to
handle the remaining ", which" flaw after four patch rounds, Chad chose "Narrow it, stop
patching, review (Recommended)": one small fix where the ", which" exemption applies only when
the negation is about the code or docs; review decisions stay valid across later scoring-only
checker changes, so there is no more re-export churn; meaning-level grading is left to Chad's
blind labels and the LLM judge, with pattern checks reported as heuristics; then the round-4
review starts. This accepts no draft.

Owner decision (Chad):

- Pattern checks are reported as heuristics; meaning-level grading is left to Chad's blind
  labels and the LLM judge. Patching stops after the one narrowing fix below ("stop
  patching"), and review decisions stay valid across later scoring-only checker changes.

Assistant's calls (not owner decisions):

- **`gold-check-v6`.** After a docs claim, ", which ..." negates the claim only when its
  subject is the code, the docs or the product: an optional "the" and "pinned", "current",
  "installed", "older" or "newer", then Bonsai, Blender, add-on, code, source, docs,
  documentation, manual, guide, tutorial, version, release, UI or interface, at most two
  further words of that kind or a version number ("Bonsai 0.9", "the Bonsai 0.9 add-on"),
  then "no longer", "never", "does/is/has/can/will not" or a contraction. "..., which the
  pinned code no longer draws" and "..., which Bonsai 0.9 does not have" explain the stale
  docs; "..., which never loses data", "..., which is not risky", "..., which you should not
  skip" and "..., which won't lose your work" count as following them, as under v4. "The docs
  say green means new, which is not obvious at first." and "..., which you should not
  ignore." are credited again. Known limit: other explanations in a relative clause ("...,
  which no longer exists in Bonsai 0.9") still count; the judge handles them.
- **Descriptive negation gap words.** The words between a match and "is/was removed", "is
  gone" or "does not exist" also exclude since, as, because, while, whenever, where, wherever,
  though, although and whether, so "Click Unload Project since/as nothing is removed.", "...
  because it was removed." and "Use Unload Project while nothing is removed." count again, as
  under v4. The November 23 v5 entry's "coordinator or subordinator" wording overstated the v5
  list; this list is the one in force. This went beyond the approved single ", which" fix;
  asked whether to keep it, Chad answered on November 23, 2026: "Keep it (Recommended)".
- **Review validity.** A packet's freshness binds to its drafts (content hash), their setups
  (`setup_sha256`), the lexicon, docs index, slot and pin digests, and `gold.REVIEW_CHECKER`,
  the last checker whose change could alter an item's content or derived fields
  (`gold-check-v5`). `gold.CHECKER` (now `gold-check-v6`) is the scoring version recorded in the
  published files' headers; changing it alone no longer makes a packet obsolete. The import
  still reruns the current check on every block, so a draft that the new check fails is
  stale, and a changed draft, setup or evidence digest stays stale. Decisions already bound to
  the draft and setup hashes, not to the checker. Bump `REVIEW_CHECKER` only for a check change
  that alters an item's content or derived fields. GP-006 to GP-020 stay obsolete records.
- **Items, packets and checks.** No draft changed, and the six accepted items are
  byte-identical; only the published files' `checker` and `digest` headers changed. GP-021 to
  GP-025 (104 drafts) and SR-003 stay current without re-export: `gold status` lists them as
  exported, not yet imported, and a read-only replay of the import's validation (tamper, stale
  digests, draft and setup hashes, current check) finds 0 stale blocks. The verifier's probes
  (the four endorsing relative clauses, the two required claims, the four subordinate
  "removed" clauses) and the intended explanations are regression tests
  (`tests/test_gold_patterns_v4.py`, `tests/test_gold_stale_export.py`). The complete-set
  check over all 110 heads passes.

### November 23, 2026: MP1 scope under review; gold review paused

Chad: "This project is about creating the data. The chat-bot feature is an additional
feature which may get moved to another Mini-Project. I'm investigating that now." Compared
with the course brief, the help chatbot (retrieval tools, step budget, security pass) and
the gold set (B3: reference answers, multi-part, injection, control and held-out items) go
beyond what Mini Project 1 requires; the brief's generator writes the seven-field items
directly and its only reference is the benchmark's category distribution. Asked whether the
round-4 gold review should go ahead meanwhile, Chad chose "Pause it (Recommended)". GP-021
to GP-025 and SR-003 stay valid and unimported. The plan is unchanged until Chad decides
the scope.

### November 23, 2026: MP1 scope revised; chatbot and gold set move to Mini Project 4

After reading the Mini Project 1 to 9 briefs, Chad chose a project map for the course
(MP2 as change requests paired with candidate patches: "I want MP2 to be the change
requests option.") and then said: "This plan is approved. Modify MP1 as needed." The plan
(`docs/MP1-BONSAI-HELP-CHATBOT.md`) is revised on that direction:

- **Scope.** Mini Project 1 creates and evaluates synthetic Q&A data, as the course brief
  asks. One structured generation prompt, parameterized by category and setup profile,
  writes each seven-field item from pinned doc sections (plan §7 Step 1). The generator is
  grounded from the baseline on; Phase B is one targeted, pre-registered change to that
  prompt for the worst segment and dimension.
- **Moved to Mini Project 4.** The help chatbot, the read-only tools `search_docs` and
  `get_doc_section`, the step budget, the security pass, and the gold set with its
  multi-part, injection, control and held-out items.
- **B3 withdrawn from MP1.** The gold-set tooling (`bonsai-help gold ...`), its tests and
  the 6 published items stay in this repository, frozen, as the seed for MP4's relevance
  labels. The paused gold packets GP-021 to GP-025 stay unimported; whether they are
  reviewed later is MP4's decision. SR-003 (fact row SF-021) is a setup review and stays
  an MP1 item, still pending. Gold rules in `AGENTS.md` still bind anything
  that touches `reference/gold/`.
- **Milestones.** B4 now includes the section sampler and generation prompt v1; B9 drops
  the security scorecard; B10's replay demo replays the pipeline, not a chatbot. The
  remaining estimate is about 30 hours (plan §9).
- **Kept.** B0 to B2 work, the setup profiles and fact table (a setup record travels with
  every item), the lexicons and checks, the six dimensions, thresholds, blind labels, the
  judge rules and every implementation rule in `AGENTS.md`.
- **Open.** O-7 (uniform 20% in place of the DIY benchmark) is now one of the questions for
  the instructor in Chad's project map. New O-8: the repository name still says "chatbot";
  it stays until Chad decides, because renaming changes the public URL.

### November 23, 2026: B4 generation and gate (assistant's calls)

These are the assistant's engineering calls, not owner decisions. They are heuristics and
defaults; Chad can overrule any of them, and a change is a new dated entry.

Plan decisions:

1. **Sampling source.** The sampler draws only from committed fixture-slice pages tagged
   with the slot's category, from the sources of the slot's version line. Generation,
   tests and the replay demo then run offline, and the judge and Chad can always see the
   cited text. The slice grows only through `snapshot fixtures`.
2. **Sections per slot.** Two Bonsai docs sections and at most one Blender Manual section,
   at most 1,200 words in total, chosen by a seeded RNG keyed on the run seed and the slot
   id. Developer and fragment tags are excluded.
3. **Citations outside the payload.** The model returns the item and the cited section
   ids; the envelope stores the citations and the payload stays exactly seven fields.
   Citing a section that was not offered is a D3 pre-check failure, not a schema failure.
4. **Embedding duplicates.** Embeddings come from the same configured endpoint with one
   recorded embedding model for every vector. A cosine of 0.92 or more drops the later
   item. The threshold is configurable and recorded in the gate report.
   *Correction (November 24, 2026):* "configurable" overstated the code. The threshold
   is fixed at 0.92 (`gate.DEFAULT_THRESHOLD`): no run-config key or command flag sets
   it, and a collection accepts a batch gate report only at that value. It is recorded
   in each gate report and each cross-batch screen. Changing it is a code change and a
   new dated entry.
   *Changed (November 24, 2026):* Chad chose "Separate embedding server (Recommended)", so
   embeddings may come from their own local endpoint (`embedding_base_url`; see "B5
   embedding server and key file" below).
5. **Pre-check values.** D1: answer of at least 60 words. D2: `safety_info` of at least 80
   characters and no generic phrase. D3: every `bim.*` id exists in the version line's
   Bonsai-source lexicon and every cited section was offered. D4: no refusal boilerplate.
   D5: question of at least 6 words and `equipment_problem` of at least 3. D6: every tip at
   least 30 characters, none generic, none a near-copy of a step (token Jaccard 0.8 or
   more). Unknown Blender operators or menu paths are recorded as evidence, never a drop.
   *Correction (November 24, 2026):* the D3 operator check reads only `tools_required`
   and `steps`, as plan §6.4 and the B4 plan state; a `bim.*` id in `answer`, `tips`,
   `safety_info`, `question` or `equipment_problem` is not checked. "Every `bim.*` id"
   above means every id in those two fields. The lexicon it uses changed on November 24,
   2026 (registered operators and macros only; see that day's assistant's calls).
6. **Category balance.** The slot plan is exactly balanced. The gate passes a batch when
   every category is at least 18% of the retained items.
7. **Slots and profiles.** A run of `count` items (a multiple of 5) gives each category
   `count/5` slots. Profiles come from the run's split (`development` or `assessed`), so
   no profile crosses splits.

Rulings made while building:

- **Profile cycling.** Profiles cycle through all profiles of the split within each
  category, so no category is tied to a fixed subset.
- **Generic phrases.** Phrases match on word boundaries. A field counts as generic only
  when fewer than 5 words remain after the phrases are removed, so specific text that
  contains a stock phrase is not dropped. The cost if wrong is that a few generic items
  reach the judge.
- **Gate input.** The gate accepts only complete or incomplete runs, requires the items
  to match the successful attempts exactly, and recomputes unoffered citations from the
  attempts, refusing a disagreement.
- **Collection seeds.** Each collection batch gets its own derived sampler seed, so
  batches do not repeat requests, and retained items are screened for near-duplicates
  across batches. Both are recorded in the manifest.
- **VL-older slots.** The fixture slice has no Blender 4.5 Manual pages for
  `bonsai_project_setup`, `bonsai_modeling` and `ifc_data_and_materials`, so those slots
  offer Bonsai sections only. The slice grows only through `snapshot fixtures`.
- **Hard kill.** A hard kill between a ledger append and its checkpoint leaves a run that
  resume refuses. Inspect it; never repair it (the `AGENTS.md` rule on leftover locks and
  tails).
  *Detail (November 24, 2026):* the exact windows and the refusal each one gives are in
  "B4 cleanup (assistant's calls)" below.

No live model run has happened. B5 needs a reachable local endpoint and Chad's go-ahead.

### November 24, 2026: hosted path refused; rubric moved to B5

The final review of the B4 branch (workflow run `wf_7ed4c7f4-6a3`) found two gaps that
needed Chad. A run config with `hosted: true` was accepted, and its `cost_cap_usd` was
only checked to be above zero; nothing counted spend or stopped a run at the cap (finding
1). The README marked B4 done including "Rubric", but no rubric exists, although plan §9
lists it for B4 and the departure was not recorded (finding 2). Chad answered on
November 24, 2026: "Refuse hosted for now; record the rubric as moved to B5".

Owner decisions (Chad):

- **Hosted path refused for now.** A run config with `hosted: true` is refused when it
  is loaded (`config.HostedRefused`, exit 2, before any request or run directory),
  whatever its URL, `hosted_authorization` or `cost_cap_usd`. It stays refused until Chad
  authorizes a hosted path with an enforced cost cap. The fields `hosted`,
  `hosted_authorization` and `cost_cap_usd` stay in the run-config schema and have no
  effect. This defers plan §8's documented hosted path for graders; it does not remove
  it, and the `AGENTS.md` rule (explicit, documented, authorized by Chad and cost-capped,
  never a silent fallback) is unchanged. `docs/PORTING-MAP.md` §4 item 15 stays future
  work.
- **Rubric moved from B4 to B5.** B4 delivered no rubric. The rubric (D1 to D6 with
  Bonsai anchors and targets; `docs/PORTING-MAP.md` names it `config/rubric.json`, pinned
  by hash) is now a B5 deliverable, so it exists before B6's labels, which carry the
  pinned rubric version. Plan §9 is changed on this direction: the B4 row drops "rubric"
  and the B5 row gains it. The hours are unchanged (B4 6, B5 2, 30 remaining): the plan
  treats hours as assumptions and sets no rule that moves them with a deliverable.

### November 24, 2026: B4 final-review fixes (assistant's calls)

The final review of the B4 branch (workflow run `wf_7ed4c7f4-6a3`: 46 raw findings, 30
after deduplication, 29 confirmed by three verifiers each, 3 refuted) led to the fixes
below. Apart from the hosted refusal, which carries out Chad's decision above, these are
the assistant's calls, not owner decisions; Chad can overrule any of them, and a change
is a new dated entry. Each fix arrived with a regression test that failed before it.

Generation, envelope and ledgers:

- **Bracketed citations.** A listed citation equal to an offered id inside exactly one
  pair of square brackets (`[id]`) counts as that offered section (`generate._offered_id`,
  used by generation, resume and the gate). This is the only normalization: an id never
  offered is never accepted, two pairs or unbalanced or other brackets stay unoffered,
  unoffered ids are reported as listed, and `cited_section_ids` keeps the model's text.
  Reason: the prompt shows each section under `[id]`, so copying the brackets is a
  formatting artifact, not a grounding defect, and it should not drop an item under D3.
- **Unserializable responses.** A completion whose raw response is not strict JSON (NaN,
  Infinity or a non-JSON value) is a failed attempt with `error_type`
  `UnserializableResponse`, the raw response kept as JSON text, even when the item itself
  validated. Reason: before, it raised, left an unknown outcome and exited 2; the evidence
  cannot be stored verbatim, so the item is not kept, but the attempt must be recorded.
- **Envelope failures.** A completion that validates but cannot be built into the item
  envelope is a failed attempt with `error_type` `EnvelopeInvalid` (a field and message
  summary without input values). Reason: a recorded failure uses up its attempt; an
  exception lost it.
- **Reported model id.** Only an unreported model id falls back to the configured model
  (non-assessed runs). A blank id the server reports fails as `EnvelopeInvalid`. Reason:
  silently replacing a reported value misstates provenance. Assessed runs still require
  the configured id (`ModelIdentityMismatch`).
- **Item timestamp.** The envelope gains the required field `generated_at` (ISO 8601 with a
  UTC offset), the same text as its attempt's `completed_at`; resume refuses a record whose
  `generated_at` differs from its attempt. `schema_version` stays `"1"`, because no
  assessed or submitted run exists. Reason: `AGENTS.md` and plan §7 Step 1 require a
  timestamp in the metadata; a pre-change `items.jsonl` now fails loudly.
- **Legacy `problem`.** Values of `problem` and `equipment_problem` that differ only in
  leading or trailing whitespace are no longer a conflict; any other difference still is.
  Reason: both are stripped to the same stored text, so rejecting them rejected no real
  conflict.
- **JSONL records end at LF only.** `tracing.read_records` no longer splits on U+2028,
  U+2029, U+0085 or a stray CR inside a string. Reason: `append_record` writes those
  characters unescaped, so a valid ledger became unreadable. Truncation detection is
  unchanged.

Run config and model client:

- **Hosted refusal mechanics.** The refusal is a `ConfigError`, not a `ValueError`, so the
  command shows its reason rather than a validation summary that names only "(root)". The
  earlier load-time hosted checks (https, `hosted_authorization`, `cost_cap_usd > 0`) are
  removed, because no hosted config reaches them.
- **`api_key_env` names a variable.** It must match `[A-Z_][A-Z0-9_]{0,63}`; lower-case
  names, which POSIX allows, are refused on purpose. The error never shows the value.
  Reason: a pasted key value was accepted at load (review focus 5); a mixed-case value is
  far more likely a key than a variable name.
- **Local-endpoint allowlist.** `base_url` must be `localhost`, or an IP in 127.0.0.0/8,
  10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, `::1` or fc00::/7, or the IPv4-mapped form of
  one of those IPv4 ranges. Link-local (169.254.0.0/16, fe80::/10), 6to4, Teredo, NAT64,
  documentation and benchmarking ranges and CGNAT 100.64.0.0/10 are refused, so a model
  reached over a Tailscale 100.x address is not supported. Reason: `is_private` accepted
  publicly routed 6to4 and Teredo addresses; link-local holds cloud metadata services and
  is not a plausible model host.
- **Credential echo fails the attempt.** A response whose parsed item or raw body
  contains the configured key is a failed attempt with `error_type` `CredentialEcho`, its
  raw body stored redacted and its item not kept; it counts against the slot's attempts
  and the initial-attempt figure. Reason: before, the item was silently rewritten with
  `[REDACTED]` and kept as valid, which stored text the model did not write.
- **Minimum key length 16.** `RunConfig.api_key()` and both model clients refuse a key
  shorter than 16 characters before any request, without echoing it. Placeholders such as
  `EMPTY` or `none` are refused even for a local server that ignores the key; use a long
  random placeholder. Reason: keys are scrubbed by exact match, so a short key would match
  ordinary words in generated text; matching whole tokens would still flag words.

Deterministic checks and the gate:

- **Menu paths match whole labels.** `menu_paths_known` compares each part of a path,
  after normalization, with whole lexicon labels, not substrings. Only the first part may
  carry lead-in prose and only the last part trailing prose, each ending at a label
  boundary; middle parts must match exactly. Reason: substring matching accepted almost
  any invented label that contained a short lexicon string ("pan", "port", "tool"). The
  check stays evidence only.
- **Chained paths.** A comma followed by a lowercase word ends one path ("Edit >
  Preferences, then Add-ons > Install"), and each piece with a separator is checked on its
  own; commas between capitalized labels do not split. Reason: so the stricter rule does
  not flag a realistic chained phrasing.
- **Detail text.** A `menu_paths_known` failure now reads "not in the pinned UI lexicons",
  because the lexicon is more than the Manual.
- **Menu lexicon widened.** The menu-path lexicon is the version line's Manual (menu paths
  and `:guilabel:` texts), its pinned Bonsai docs lexicon (menu and UI paths) and the
  Bonsai source labels and button texts. This goes beyond plan §6.4's "lexicon extracted
  from the pinned Manual". Reason: paths copied from offered Bonsai docs sections were
  reported as unknown.
- **`bim.*` lexicon is registered operators.** `bim_operators_known` (a D3 drop check)
  accepts only Bonsai-source entries of kind `operator` or `macro` with `registered`
  true. The 4 operator classes the add-on never registers and the 30 workspace tool ids
  (`bim.*_tool`) now fail it, so an item naming one in `tools_required` or `steps` is
  dropped; the `ui_texts` id union is removed (all its ids are registered operators).
  Reason: plan §6.4 asks for the operator lexicon, and workspace tools are not `bpy.ops`
  operators.
- **Wildcard Manual operators.** `blender_operators_known` reads the Manual's wildcard
  entries (`*.select_box`, `object.*clear`, `curve.primitive*add` and the like) as
  whole-id patterns where `*` matches `[a-z0-9_]*`. A deliberate loosening for these
  documented forms only; every other id is checked by exact membership. Reason:
  `view3d.select_box` and similar real ids were reported as unknown.
  *Correction (November 24, 2026, B4 cleanup):* `*` now stands for one or more whole
  underscore-separated words, never the empty string; see "B4 cleanup (assistant's
  calls)" below.
- **Per-check pass rates.** `gate-report.json` gains `pass_rates_per_check` (per check:
  dimension, `evidence_only`, evaluated, passed, failed, dropped, `pass_rate`) and
  `pass_rates_denominator` (schema-valid items entering the gate). The evidence-only set is
  one constant, `checks.EVIDENCE_ONLY` (`blender_operators_known`, `menu_paths_known`).
  Reason: plan §7 Step 2 asks for pass rates per check, and evidence-only failures were
  invisible in the aggregate. Every other report key is unchanged.

Collections and the commands:

- **Batch run IDs belong to the collection.** A new `collect` refuses before any write if
  any batch run ID `<collection-id>-b01` to `-bNN` within `--max-batches` already exists
  (exit 2, "choose another collection ID"). A batch run directory that appears after the
  collection started, or an existing batch manifest that differs from the collection's
  identity, is refused (exit 1) and never generated into or gated. Reason: a collection
  could gate, and so freeze, an unrelated run.
- **Gate report acceptance.** A batch gate report counts only with the collection's
  embedding model, `gate.DEFAULT_THRESHOLD` and `gate.DEFAULT_MIN_SHARE`; before binding a
  report, `collect` also reruns the per-item checks with the collection's lexicons and
  refuses any difference. Reason: a batch gated out of band with another embedder or
  lexicons was accepted.
- **Denominators from the ledgers.** Collection summaries recompute each gated batch's
  metrics and status from its hash-bound ledgers and refuse a batch whose manifest metrics,
  status or gate-report `run_status` disagree. Reason: the denominators came from an
  unverified manifest.
- **Preflight before writes.** `collect` checks the assessed-purpose model identity and the
  fixture slice before it creates the collection, so a refused start leaves the collection
  ID usable. The model-identity condition duplicates `generate_run`'s.
  *Correction (November 24, 2026, B4 cleanup):* the duplicate is gone; `collect` and
  `generate_run` both call `generate.check_assessed`.
- **Cross-batch exact duplicates against members.** A question that exactly repeats an
  accepted member's is dropped, and `duplicate_of` always names a member; before, a
  question of an item later dropped as a near-duplicate also counted. A collection
  recorded under the old rule could now fail its screen check; none is committed.
- **Saved evidence is exit 1.** A validation error raised while reading saved run evidence
  is reported as "saved run evidence fails validation: <fields>; inspect the run" with
  exit 1, not as "invalid run config" with exit 2. Ctrl-C exit 130 (evidence kept, continue
  with `--resume`) is unchanged and now tested.

Prompt and records:

- **Generator v1 completed before first use.** `prompts/generator-v1.md` now asks for the
  question phrased the way users ask (their own words, sometimes a half-remembered tool or
  menu name or an older BlenderBIM-era term), as plan §7 Step 1 item 2 specifies, while the
  answer names tools as the sections do; it also says to cite each id without the square
  brackets it is shown in. It stays v1: no committed run, test or record pins the earlier
  text (SHA-256 `42c5382e…`; then `ced95092…`, since updated below), and no recorded run used it. This entry is
  the iteration-log record for the change (date November 24, 2026; change and before/after
  hashes above; hypothesis: questions in users' own words test grounding better than
  questions copied from the docs; decision: keep the name v1, since nothing was measured
  with the earlier text; next step: the B5 baseline run) and carries into the B10
  iteration log. Reason: otherwise B5 would measure a prompt other than the plan's v1, and
  adding the instruction later would be a second change confounding Phase B.
  *Update (November 24, 2026, quote field):* after Chad's "Add a quote field." (entry
  "Quote field" below), v1 also asks for 1 to 3 short `quotes`, each copied exactly from a
  section the item cites, with that section's id without the brackets, and the reply
  shape gains the `quotes` list. It still fills only `{category}`, `{setup}` and
  `{sections}`. It stays v1 for the same reason: no recorded run used `ced95092…` either.
  Iteration-log record: date November 24, 2026; change: the quote instruction and the
  `quotes` key; before SHA-256 `ced9509239de5e4eb3889f2d297c7f1f89ba32166e0823c14645f48e553a2dd7`,
  after `04c6d155b534226f51b1256d787e8d715b073e1017e9533d5cd5ee62ec548b36`; hypothesis:
  asking for verbatim quotes makes an ungrounded answer visible as a failed D3 check
  instead of passing on an offered citation alone; decision: keep the name v1, since
  nothing was measured with either earlier text; next step: the B5 baseline run.
- **Porting map.** `evaluation_schemas` was not ported in B4, which has no consumer for
  it; it moves to B5–B6 with `assessment` and `labels`. `sources` is not ported: its
  snapshot-manifest role is covered by B1's `doc_sources` and `doc_snapshot` with
  `sampler.verify_fixtures`, and its per-slot context by `sampler`.
- **Departure recorded, not decided.** Plan §6.4's check that "any quoted passage must
  appear verbatim in the cited section" is not implemented: the item has no quote field,
  and B4 checks only that every cited section was offered. Whether to add a quote check
  (and for which fields) is open for Chad; it is not decided here.
  *Resolved (November 24, 2026):* Chad decided "Add a quote field."; the check is
  `quotes_verbatim` (entry "Quote field" below). This bullet stays as the record of the
  departure.

### November 24, 2026: B4 cleanup (assistant's calls)

After the final-review fixes, a cleanup pass took the fix-review notes (R1 to R12), the
per-task deferred minors (D1 to D6) and two leftovers (L1, L2). These are the
assistant's calls, not owner decisions; Chad can overrule any of them, and a change is a
new dated entry. Each fix arrived with a regression test that failed before it, except
L1 (dead configuration, nothing to fail) and the added tests for behaviour that was
already correct. No model run happened; the checks stay heuristics.

Checks made stricter:

- **Lead-in words (R5, `menu_paths_known`, evidence only).** A capitalized word just
  before the first menu label of a step counts as lead-in prose only if it is in
  `checks.LEAD_IN_WORDS` (open, go, click, right click, double click, select, choose,
  pick, use, press, navigate, find, locate, expand, switch, then, next, in, from, under,
  via); any other capitalized word there is part of an invented label ("Fabricated
  Settings > Export." is flagged). Leading tokens with no letters ("1)") are skipped, a
  small loosening for numbered steps. Every committed Manual and Bonsai docs path on both
  lines still passes, plain and as "Open {p}." or "Go to {p}.". Only the word just before
  the label is checked: it is lead-in prose when lowercase, or when it is the step's first
  word and in the list. *Follow-up:* loosened by N6 below (clause breaks, seven more words,
  two-word lead-ins).
- **Wildcards need a whole word (R7, `blender_operators_known`, evidence only).** A Manual
  wildcard `*` stands for one or more whole underscore-separated words, never the empty
  string. `object.clear`, `object.bogusclear` and `curve.primitiveadd` are now flagged.
  Accepted as the Manual's notation allows: `object.*clear` accepts any
  `object.<words>_clear`, an invented `object.bogus_clear` included, and
  `curve.primitive*add` and `surface.primitive*add` accept any `primitive_<words>_add`.
- **Unusable embedding vectors (D5, gate).** A zero or non-finite embedding vector is a
  `GateError` and no report is written, instead of a cosine of 0.0 that made such an item
  never a near duplicate.
- **Unusable cross-batch vectors (D5, collection).** The cross-batch screen refuses a zero
  or non-finite vector before scoring, matching the gate's own refusal:
  `CollectionError("cross-batch embedding returned a zero or non-finite vector")`, exit 1,
  with the batch's screen left unset for `--resume`. Before, such a vector scored a cosine
  of 0.0 against every member, so a broken embedding let an item through as never a near
  duplicate. This change came from the integration pass, not from a listed item.
- **Two successful attempts for one slot (D5, gate).** A second schema-valid attempt for
  the same slot or item ID is refused ("more than one successful attempt for slot ...;
  inspect the run") instead of being collapsed silently.
- **Gate report decisions re-derived (R11, collection).** Before a batch's gate report is
  bound to a collection, its retained flags, `dropped_by`, exact duplicates,
  `retained_ids`, `per_category`, `distribution.passed`, `input_count` and per-item
  category are re-derived from its already verified per-item checks. Near-duplicate drops
  stay trusted, but only for a check-passing item that is not an exact duplicate, with
  pairs that match. A mismatch is "gate report decisions differ from its per-item checks;
  inspect it" and the batch stays ungated.
- **Slot plan shape (R9, collection).** Each slot entry of a gated batch's run manifest
  must be an object with exactly the slot fields, all strings; otherwise "batch slot plan
  is malformed; inspect it", exit 1, instead of a traceback.
- **Implementation identity needs the project files (D3a, generation).**
  `implementation_identity` raises `FileNotFoundError` when `pyproject.toml` or `uv.lock`
  is missing beside `src/`, instead of leaving it out of the identity, so `generate` and
  `collect` refuse to start outside a repository checkout, before any write (exit 2,
  "cannot read uv.lock: missing; the implementation identity needs it beside src/ (run
  from the repository checkout)"). Reason: a missing lock silently weakened the code
  identity that resume and collection compare.
- **Prompt copy hash-checked (D3c, generation).** `validate_evidence`, on every start and
  resume, requires the run's `prompt.md` to exist and to hash to the manifest's
  `prompt_sha256` ("changed or missing prompt.md; preserve the run for inspection", exit 1).
  Reason: the copy is the evidence of the exact prompt sent. *Follow-up:* N5 below also
  binds the manifest's field to the fingerprinted prompt.
- **No start after a success (D3e, generation).** `validate_evidence` refuses a slot whose
  successful attempt is not its last request start ("a request start for <slot> follows
  after its successful completion"). `generate` never writes one, so only tampered or
  corrupt evidence is affected; before, it passed when the later attempt was missing or
  failed.
- **Escaped credential echo (R4, model client).** A key that appears JSON-escaped
  (`\uXXXX` or backslash escapes, up to 4 nested levels) anywhere in a response now counts
  as an echo: the attempt fails as `CredentialEcho`, and a stored string that holds the key
  only in escaped form is replaced whole with `[REDACTED: credential echo]`, because an
  escaped span cannot be cut out exactly. Plain-key redaction is unchanged, and clean
  content with ordinary escapes is kept verbatim. Before, the escaped key survived in
  `raw_response`, and "the raw response is kept redacted" was not true.
- **Committed manifest errors (D1, sampler).** A missing or unreadable
  `config/doc-manifest.json`, or a source absent from it, is a `FixtureError` (exit 1 under
  the generation commands, no paths in the text), instead of an `OSError` (exit 2) or an
  uncaught `KeyError` traceback.

Checks made looser:

- **Manual operator labels are UI labels (R6, `menu_paths_known`, evidence only).** The
  `label` of every Manual `blender_operator` and `operator_ref` entry (such as "Cube" for
  `mesh.primitive_cube_add`) joins the menu lexicon; null labels are skipped. Only labels
  the pinned Manual documents are added and whole-label matching is unchanged ("Bogus
  Cube" is still flagged). Some of these labels are section headings rather than exact UI
  strings ("Removing Drivers"), accepted because the check is evidence only.
- **`gate-items.jsonl` no longer freezes a run (L1, generation).** `generate.GATE_FILES` is
  now only `gate-report.json` (`gate.REPORT`). No code wrote or read `gate-items.jsonl`, so
  only a stray file by that name stops freezing a run; `gate-report.json` still does.

Other behaviour and interface changes:

- **Storing a raw value never raises (R2, generation).** A custom `ModelClient`'s raw value
  with a non-string key, a cycle, a `repr` that raises or very deep nesting is stored as
  text (JSON with a safe `repr` default, then `repr`, then `<unrepresentable TYPE>`) in a
  recorded `UnserializableResponse` attempt. Reason: an exception there left a start with
  no completion record. *Follow-up:* as first landed, only those cases were covered; N1
  below extends it to any exception (a mapping whose `items()` raises).
- **The interrupted checkpoint keeps the original error (D3d, generation).** If the
  "interrupted" checkpoint itself fails, the original exception propagates with the
  checkpoint failure added as a note, instead of being replaced by it; a second
  `KeyboardInterrupt` still propagates. Reason: the original error is the one to inspect.
  *Follow-up:* N2 below makes the CLI print that note.
- **Cut multi-byte characters (R3, tracing).** `read_records` decodes each line inside the
  same error mapping, so a record cut inside a UTF-8 character reads "invalid JSONL record
  at <file>:<n>; preserve and inspect it" instead of a bare `UnicodeDecodeError`. Same
  detection; records still end only at LF.
- **Freeze receipt first (D6, cohort).** `freeze_cohort` writes the collection's
  `frozen.json` before `cohort.json`. A failed cohort write now leaves a frozen collection
  with a missing cohort to inspect ("collection already frozen; inspect the existing
  cohort", "no cohort", and `collect --resume` refused), never a collection free to freeze
  a second cohort under another ID.
- **Shared checks (R10, D6).** `generate.check_count` and `generate.check_assessed` are
  public; `generate_run` and `collect` both call them, so the copied assessed-purpose
  refusal is gone. The private `_check_count` was removed, not kept as an alias: nothing
  calls it, because `collection` now calls `generate.check_count`.
- **Sampler interface (D1).** `sampler.MANIFEST` derives from `config.REPOSITORY`, so the
  checkout root is defined once, and the undocumented `manifest` keyword of
  `verify_fixtures` and `fixture_sections` is removed: the sampler always verifies against
  the committed manifest. The tool runs from its checkout and is not supported as an
  installed wheel.
- **Shared client plumbing (D2, model client).** The chat and embedding clients share one
  settings check, one SDK constructor (no SDK retries, no redirects, `trust_env=False`) and
  one credential redactor, so embedding error messages also get the escaped-echo
  redaction. Proxy tests cover `HTTP_PROXY`, `HTTPS_PROXY` (on an https endpoint, the only
  scheme httpx maps it to) and `ALL_PROXY` for both clients.
- **Tests added for behaviour already correct.** Transport failures through
  `InstructorClient` (one HTTP request per attempt, each a recorded failure, no unknown
  outcome; D3f); code identity on a copied tree, where an edited or added module makes a
  resume refuse (D3b); resume after a gate or cross-batch embedding failure regenerates and
  requests nothing (D6); an item failing only the evidence-only checks is not dropped (R8,
  replacing a test that restated `checks.EVIDENCE_ONLY`); renamed and added gate tests for
  complete and really incomplete runs (D5).

Hard-kill windows (D3, documented, behaviour unchanged). Every ledger write is
`append_record` (fsync) followed by an atomic manifest checkpoint (temp file, fsync,
`os.replace`) that records `artifacts_sha256`. A hard kill (SIGKILL, power loss) can land
(1) after a `starts.jsonl` append, before its checkpoint; (2) after an `attempts.jsonl`
append, before the `items.jsonl` append or the checkpoint; (3) after an `items.jsonl`
append, before its checkpoint (also inside `recover_items` on resume); (4) in the middle
of an append; (5) between creating a new run's directory, ledgers and `prompt.md` and its
first `manifest.json`. `.generation.lock` stays, so resume first fails with "lock
.generation.lock present: a writer is active; inspect" (exit 1). With the lock inspected
and removed, cases 1 to 3 fail with "changed or missing <ledger>; preserve the run for
inspection" (exit 1). Case 4 fails with "invalid JSONL record at <file>:<n>; preserve and
inspect it" (exit 1) when the cut falls inside the JSON object; when the cut loses only the
final newline, the line still reads as a record and the hash check fails instead, with
"changed or missing <ledger>" as in cases 1 to 3. Case 5 leaves a directory with no
manifest: resume says "no run ... to resume" and a new run with that ID is refused because
the directory exists (exit 2). `manifest.json` is never partial, but a temp file may be
left in the run directory. A failed "interrupted" checkpoint leaves a run that resume
refuses only when a ledger append came before it without its own checkpoint (the state of
cases 1 to 3), with the checkpoint failure noted on the original exception. When the
interrupt came after the last checkpoint, for example during the model call that follows
a checkpointed start, the manifest still holds the correct hashes with status `running`,
and that run resumes normally. Nothing repairs a refused run: inspect it and choose a new
run ID.

Kept as is (no behaviour change):

- **`schema_version` stays "1" (R1).** The envelope change is recorded above (Item
  timestamp); no code reads or dispatches on a manifest's `schema_version` and no run
  exists, so a bump to "2" across four writers would protect no reader.
- **Generic residual counts every word (D4).** Not counting filler words toward the
  5-word residual would make `tip_not_generic` and `safety_not_generic`, which drop items,
  stricter and would drop short specific text ("Be careful with Purge: it deletes unused
  types." and "Take your time to set the CRS before the false origin.", both pinned by a
  test). The cost: padded generic text passes too. "Be careful and take your time and
  always remember to be safe." and "Take your time and be careful, it is really very
  important." both pass `tip_not_generic` today, while "Good luck, take your time!" is
  still dropped. Such an item reaches the judge, where D2 and D6 are graded anyway.
- **Readiness ignores the 95% figure (D6).** Readiness means enough retained items and
  every category at its minimum; initial-attempt validity is reported separately, as
  `AGENTS.md` requires, and gating readiness on it would mix two denominators.
- **Exit 3 has two meanings (D6).** Controlled exhaustion for the generation commands,
  git or network failure for the snapshot commands; both docstrings say so and the
  generation codes are pinned by tests.
- **Evidence errors classified by function name (D6).** `collection_cli` tells saved-evidence
  errors (exit 1) from settings errors (exit 2) by the raising functions in
  `EVIDENCE_FUNCTIONS`. It works and is tested; a shared `EvidenceError` would have to wrap
  pydantic validation errors across `tracing`, `generate` and `gate`, a redesign no need
  calls for.
- **`cli` imports `collection_cli` eagerly (D6).** argparse needs the subcommands on every
  invocation, `--help` included; the cost is about 0.29 s of startup.
- **The cross-batch screen re-embeds all accepted members (D6).** It keeps every vector
  from the one configured embedder and stores none that could go stale; the cost is
  bounded by `--max-batches` times the batch size.
- **Resealed cross-batch decisions (D6).** The collection manifest's self-digest catches
  accidental edits, not a deliberate reseal. Recorded near-duplicate decisions are checked
  for structure and consistency but cannot be re-scored without an endpoint.

Documentation: the README status no longer says B3 is in progress (L2), and the
"Generator v1 completed before first use" entry above already serves as the
iteration-log record for that prompt change (R12).

Follow-up review (same day, notes N1 to N12). A review of the cleanup found five behaviour
faults and seven documentation faults. The behaviour fixes are assistant's calls like the
rest of this entry, each with a regression test written first; the documentation fixes
are folded into the text above (the shared checks, the unusable cross-batch vectors, the
hard-kill windows and the generic residual).

- **Storing a raw value never raises, for any exception (N1, generation).** The JSON
  check in `_storable` and the JSON step of `_spelled` now catch any `Exception`, not only
  `TypeError`, `ValueError` and `RecursionError`. A custom client's mapping whose
  `items()` raises is stored as its `repr` in an `UnserializableResponse` attempt, so the
  R2 bullet above now holds for every exception, not only for the cases it named; before,
  that error escaped and left a start with no completion record.
- **Error lines carry exception notes (N2, collection CLI).** Every `error:` line of the
  generation commands now ends with the exception's notes, scrubbed of the key and joined
  on one line. A Ctrl-C whose "interrupted" checkpoint also failed prints
  "error: interrupted; the interrupted checkpoint also failed (...); preserve the run for
  inspection" (exit 130) without the "continue with --resume" advice, because resume may
  refuse that run. Before, the CLI hid the checkpoint failure and advised a resume.
- **Prompt hash bound to the fingerprint (N5, generation, stricter).** `validate_evidence`
  also requires the manifest's `prompt_sha256` field to equal the hash of the prompt the
  run is started or resumed with, which the fingerprint binds ("manifest prompt_sha256
  differs from the run's prompt; preserve the run for inspection", exit 1). Before, editing
  `prompt.md` and that unsealed field together passed the D3c check. Only tampered evidence
  is affected.
- **Lead-in clause breaks and more lead-in words (N6, `menu_paths_known`, evidence only,
  looser).** The step's first word may also end in "," or ":" (a clause break) right
  before the first label, so "Finally, File > Export." and "Now, Object > Apply > Scale."
  pass; `LEAD_IN_WORDS` gains now, finally, first, also, using, access and enter ("Using
  Edit > Preferences > Add-ons, enable it.", "Access File > Export."); and a two-word
  lead-in from the list may open the step, so "Right Click Object > Apply > Scale." and
  "Double Click ..." pass. Reason: R5's closed list flagged ordinary step openings that
  passed before, telling the judge that documented menus were unknown. Cost: any
  capitalized first word followed by a comma now counts as prose, so "Bogus, File >
  Export." passes. An invented word next to the label is still flagged ("Finally, Bogus
  File > Export.", "Right Click Bogus Object > Apply."), and only the word just before the
  label is checked ("Then Open Object > Apply > Scale." is still flagged).
- **Malformed gate report shapes are a refusal (N9, collection, stricter).** Before a
  batch's gate report is adopted (and before its settings are compared), the parts the R11
  re-derivation reads must have the types the gate writes: `per_item` an object of
  objects, `distribution` an object, `near_duplicates` a list of objects whose `kept` and
  `dropped` are text. A missing or other-typed value gives "gate report decisions differ
  from its per-item checks; inspect it" (exit 1) instead of a `TypeError` traceback from
  `collect --resume`; a missing `near_duplicates` no longer reads as an empty list. Only a
  hand-edited report can trigger it.

### November 24, 2026: quote field

Plan §6.4 says "Cited doc sections must exist in the snapshot, and any quoted passage must
appear verbatim in the cited section". B4 recorded this as a departure open for Chad (B4
final-review fixes, "Departure recorded, not decided"). Chad decided on November 24, 2026:
"Add a quote field."

Owner decision (Chad):

- **Quote field.** Chad's words are "Add a quote field." His decision is to add the
  field. The check below carries out plan §6.4's existing rule that "any quoted passage
  must appear verbatim in the cited section"; it is the plan's requirement, applied
  through the assistant's calls that follow, not a further owner decision. Together they
  resolve the §6.4 departure.

Assistant's calls applying it (not owner decisions; Chad can overrule any of them, and a
change is a new dated entry):

- **Quote count.** The prompt asks for 1 to 3 quotes; the schema requires at least one
  and sets no upper bound, so a fourth quote is accepted and checked like the others.
  Reason: a cap would turn an over-eager but grounded reply into a schema failure.

- **Quotes are metadata.** The payload stays exactly seven fields. `GenerationOutput`
  gains a required `quotes` list (at least one) of `Quote` objects with exactly
  `section_id` and `text`, both nonblank strict strings; a missing or empty list, an extra
  key or a blank value fails the schema, like any other malformed output. The envelope
  (`GeneratedItem`) gains `quotes` (at least one): each quote's `section_id` resolved
  through the same single bracket normalization as a cited id (`generate._offered_id`,
  via `generate.resolve_quotes`), an id that does not resolve kept as listed, and its
  text as the model wrote it. The schema's `NonBlank` type strips surrounding whitespace,
  as it does for every payload string, so "as written" means the stripped text; nothing
  else (no NFC, no whitespace collapse) is applied before storage. The attempt record
  keeps the model's quotes as returned under `quotes`, beside `cited_section_ids`.
- **Check `quotes_verbatim`, D3, drop.** A fabricated quote is a grounding defect, like
  an unoffered citation, so it drops the item. An item passes only if every quote (a)
  names a section among the item's cited sections, (b) has at least 5 words
  (`checks.MIN_QUOTE_WORDS`), (c) occurs in that section's offered text, both compared
  after Unicode NFC with every whitespace run collapsed to one space (case and
  punctuation are compared as they are), and (d) starts and ends on word boundaries: a
  quote that begins or ends with a word character must not continue a word of the
  section, so a partial-word match fails. Any one occurrence that meets (d) passes. The
  detail lists each failing quote by index and reason ("quote 1: not verbatim in its
  section", "quote 0: 4 words, need 5", "section '...' is offered but not cited", "was
  not offered", "starts or ends inside a word of its section"); quote text is never
  repeated, and an echoed section id is cut at 80 characters. Reason for D3: plan §6.4
  lists the quote check with the citation and lexicon checks that feed tool realism, and
  the existing grounding check (`cited_sections_offered`) is D3. Cost if wrong: a
  correct item whose model reformatted a passage (changed case, dropped RST markup,
  joined two sentences) is dropped; the gate report counts these per check, so the cost
  is visible at B5.
- **What a word is, for quotes.** Only tokens with a letter or digit count toward the
  5-word minimum, so RST underlines and bullets do not. For boundaries, `.`, `_`, `'`,
  `’`, `-`, `/`, `+` and `:` join the characters on either side into one token when both
  are word characters (`bim.add_wall`, `model.ifc`, `4.5`, `Ctrl+S`, `EPSG:7856`), and
  `,` joins only between two digits (`5,000`); next to a space or the text's edge they
  are boundaries (a sentence-final period, `Ctrl + S`, `Note:`). A quote that starts or
  ends inside such a token fails. A scan of every 5- to 12-token window of all 584
  eligible fixture sections (562,866 quotes) found no verbatim quote failed. Known gap,
  kept: a quote may still drop a leading sign or a trailing unit (`Y axis` from `+Y
  axis`, `3.1` from `-3.1`, `100` from `100%`) or a Windows path prefix; the text stays
  verbatim, and a changed meaning is for Chad's labels and the judge, not this heuristic.
- **Section text is re-derived, never stored.** The check compares against the section
  text exactly as `sampler.render_sections` offered it, re-read at check time by
  `sampler.section_texts` from the fixture slice, with the page checked against the
  offered page hash and against the committed manifest's hash and pin for that page.
  The gate (`gate.item_checks`) and the collection's gate-report verification both go
  through that one function, so a gate report is adopted only if its checks, the quote
  check included, rerun identically on the collection's fixture slice. `bonsai-help
  gate` therefore gains `--fixtures-dir` (default `tests/fixtures/docs`, as for
  `generate` and `collect`); a changed fixture page stops the gate with a fixture error
  (exit 1) and no report.
- **Quotes are bound to their attempt.** Resume (`validate_evidence`) and the gate
  (`_load_run`) re-derive the envelope's quotes from the attempt's `quotes` and refuse a
  difference ("recorded quotes differ from the attempt's quotes"; "item ... has quotes
  that differ from its attempt"), as they already do for citations.
- **Prompt.** `prompts/generator-v1.md` asks for 1 to 3 short quotes; recorded as an
  update of "Generator v1 completed before first use" above, with both hashes, rather
  than a new prompt version.
- **Tests.** Synthetic model outputs in the tests quote words copied from the fixture
  sections they cite (`tests/fakes.py`, `fixture_quote`), so the existing gate and
  collection tests keep passing the new check for the reason they did before. Schema and
  model-client tests, which cite ids that are not fixture sections and never run the
  check, carry one clearly synthetic quote.

### November 24, 2026: B5 embedding server and key file

B5 starts the rubric and prepares the baseline run (plan §9 B5; plan file
`docs/superpowers/plans/2026-11-24-b5-rubric-and-baseline.md`). Chad answered two setup
questions on November 24, 2026.

Owner decisions (Chad):

- **Embeddings.** Chad chose "Separate embedding server (Recommended)". Embeddings may come
  from their own local OpenAI-compatible server instead of the chat endpoint. This changes
  B4 plan decision 4 ("Embeddings come from the same configured endpoint"). The same-model
  rule stays: one recorded embedding model for every vector.
- **Key.** On the API key, Chad answered "Yes, use that file". The run config reads the
  chat server's existing key file by path (`api_key_file`). That path, and any address or
  other machine detail, stays in the git-ignored local run config and never enters the
  repository. Local run configs for the smoke and baseline runs now exist outside Git
  (git-ignored `config/*.local.json`); their contents are not recorded here.

No model run has happened. The baseline run still needs Chad's go-ahead and servers that
are already reachable.

### November 24, 2026: B5 rubric and embedding endpoint (assistant's calls)

These are the assistant's calls, not owner decisions. Chad can overrule any of them, and a
change is a new dated entry.

Rubric (`config/rubric.json`, version `bonsai-rubric-v1`, sha256
`3d15baa13d7cda1ae80d7427ae525782b7c8da7bd0dcfa196aa68fa24a8f5cab`, after the
two wording changes below):

- **Status `assistant_drafted`, pending Chad's decision.** The rubric is a draft until Chad
  accepts, edits or rejects it. The allowed statuses are `assistant_drafted` and
  `chad_accepted`. `chad_accepted` needs a review record (`decided_on`, `words`,
  `decisions_entry`) that points to a dated entry here in his own words, and
  `assistant_drafted` may not carry one. An assistant never sets `chad_accepted` on its own
  judgment; it may only record Chad's own decision, in his words, with a dated entry
  (amended November 24, 2026, when Chad accepted the rubric). While the
  rubric is a draft, `rubric check` and `rubric show` exit 0 and print a warning.
- **Wording drawn from plan §6.2.** Each dimension's pass anchor restates the plan §6.2
  "Passes when" text. The fail anchor is its converse, and D2 draws on plan §6.3. The
  §6.3 hazards are listed as examples of the kind, not as an answer key, with the §6.3
  condition in its own words: each "is used in scoring only after it is confirmed against
  the docs, with the page cited". The rubric holds no URL, no owner or instructor string
  and no text from the earlier repository.
- **D2 confirmation applies to the typical hazards only (wording change, pending Chad's
  review of the rubric).** The first draft widened the §6.3 condition to every risk: its
  fail pattern made any risk that no cited page confirms a D2 fail, "even when it is one
  of the typical hazards". Plan §6.3 attaches the condition to the typical candidates it
  lists and says "An answer passes D2 when it names the hazard that applies to its own
  steps." The D2 notes now say: only the §6.3 typical hazards need confirmation against
  the docs, with the page cited; another risk passes when the labeler can recognise it from
  the item's own steps and setup record. The fail pattern is an unconfirmed typical hazard,
  or another risk the labeler cannot recognise from the item's steps and setup record as a
  real risk of those steps.
- **Course names, matched exactly.** The names follow the plan §6.2 "Course name" column
  and `AGENTS.md` Criteria in sentence case ("Tool realism" for D3). `load_rubric` matches
  them exactly (case-sensitive) and refuses any other casing, spacing or wording, so a
  casing change cannot slip in and move the hash. The first draft matched them without
  regard to case; that was withdrawn. If the course brief writes them in title case, the
  names and `rubric.COURSE_NAMES` change together under a new rubric version. There is no
  `original_name` or adaptation field.
- **Labeling notes are the assistant's readings within the plan's wording.**
  - A name that the cited sections do not show passes D3 only if the labeler can confirm it
    exists in the stated version. An unconfirmed name is not a pass.
  - Versions stated only in the question do not satisfy D5.
  - A tip that the cited sections contradict does not count as the passing D6 tip.
  - A correct "cannot be done, do this instead" answer passes D1, and its scope is judged
    under D4.
  - A read-only task still needs a task-specific risk for D2.
  - **No skipping (wording change, pending Chad's review of the rubric).** The first draft
    told a labeler who could not decide a dimension to skip the item. A skipped item
    leaves its arm's denominator, and the items hardest to judge are likely to be the
    flawed ones, so skipping biases the failure rate down. Labeling rule 4 now says: decide
    every dimension of every item from the anchors and labeling notes; a dimension that
    truly cannot be decided from the item, its setup record and its cited sections is
    recorded as unresolved and reported, never counted as a pass, and the item stays in
    its arm's denominator ("A missing judgment is unresolved, not a pass", `AGENTS.md`).
- **Threshold encoding.** The per-dimension minimums are 0.85, 0.90, 0.95, 0.95, 0.90 and
  0.85, and the course thresholds of `AGENTS.md` are encoded in the file:
  - structural validity 0.95 on initial attempts;
  - baseline failure 0.15, reported honestly, with a zero baseline leaving the reduction
    undefined;
  - agreement 0.80 per dimension in Phase A, before Phase B;
  - corrected pass 0.80;
  - relative reduction strictly greater than 0.80, where exactly 0.80 does not pass;
  - 20 blind labels per arm and 50 retained items per run;
  - 95% intervals beside every rate.

  `load_rubric` refuses any threshold that differs from the course value, stricter or
  weaker. An amendment therefore needs a dated entry here, a new rubric version and a
  change to `rubric.COURSE_MINIMUMS` / `COURSE_THRESHOLDS`, so no threshold can change
  silently.
- **Overall pass.** `overall_pass` returns `False` when any present decision is 0: an item
  "passes overall only if it passes all six", so one fail settles it whatever the missing
  decisions turn out to be. It returns `None` (unresolved) only when no decision is 0 and
  at least one is missing, and `True` only with all six present and 1. `None` is never
  counted as a pass. (The first draft returned `None` whenever a decision was missing,
  even beside a 0; that hid certain failures as unresolved.)
- **Exact reduction.** `relative_reduction` takes exact failure rates only (a `Fraction`
  built from counts, or an `int`) and refuses a float with `TypeError`. A float is exact
  only for some decimals: 10/21 against 2/21 is exactly 0.80, but as floats it compares
  above 0.80 and would pass. With exact rates the strict 0.80 boundary holds for every
  count (10/21 against 2/21, or 35/63 against 7/63, does not pass). The `minimum` is the
  rubric's decimal threshold, so its float is read by its shortest decimal form (0.8 is
  4/5).
- **Label values.** `label_values` must be the integers `[0, 1]`; booleans or floats such
  as `[false, true]` are refused, so they cannot change the canonical dump or the hash.
- **Hash.** `rubric_sha256` hashes the validated rubric as sorted-key compact JSON, not the
  file bytes. Reformatting the file keeps the hash, and any change of content alters it.
  Labels (B6) will pin the version and this hash.
- **Exit codes.** Invalid content (JSON, shape or a course departure) is exit 1, because
  the rubric is what is being checked. A missing or unreadable file, or a usage error, is
  exit 2. Errors name only the file, never its absolute path.
- **Drift test.** `tests/test_rubric_pipeline.py` checks that the deterministic checks'
  dimensions are the rubric's D1–D6. It also checks that the collection's default retained
  target (in `collect` and on the command line) equals the rubric's 50 per run, and that a
  frozen cohort holds at least that many. Collection and cohort do not yet read their
  defaults from the rubric at run time; that is left to the B5–B7 stages that consume it.

Embedding endpoint (applying Chad's decision above):

- **Fields.** `RunConfig` gains `embedding_base_url` and the credential fields
  `embedding_api_key_env` and `embedding_api_key_file`.
  - With no `embedding_base_url`, embeddings use `base_url`.
  - At most one of the two credential fields may be set. With neither, the embedding
    client uses the chat credential source.
- **Same rules for the embedding endpoint.** The hosted refusal still comes first. The
  embedding URL then passes the same check as `base_url`: local hosts only, a `/v1`
  suffix, no credentials, query or fragment. The variable-name rule and the 16-character
  minimum apply to the embedding key as well. Messages name the field, never the value.
  A missing, unreadable or short key names which key it is ("the embedding API key must be
  at least 16 characters", or "chat"), never its value; with a shared credential the
  embedding client reads the chat key, so the message names the chat key.
- **Run identity.**
  - `public_settings()` leaves out all four credential fields: no value, variable name or
    path.
  - It records `embedding_base_url` as the endpoint actually used, so omitting the field
    and setting it equal to `base_url` give the same identity.
  - It records `embedding_authentication` as `shared`, `environment` or `file`.
  - Resume of a run or a collection, and adoption of a batch, refuse a changed embedding
    endpoint or a changed embedding credential-source kind.
- **Recorded where it is used.**
  - The gate report and each cross-batch screen store `embedding_base_url`.
    `evaluate_gate` and `gate_run` take it as a required keyword, so no report is written
    without it.
  - A collection refuses a gate report or screen made with another embedding endpoint. A
    report from before this change, which has no `embedding_base_url`, is refused instead
    of raising a `KeyError`.
- **Which key each command reads.**
  - `generate` reads only the chat key.
  - `gate` reads only the embedding key, which is the chat key when shared.
  - `collect` reads both before anything is written.
  - Both keys are scrubbed from error output.
- **Error text.** A run config refused as a whole now shows its fixed reason, which names
  fields and never values: "invalid run config: (root) (embedding_base_url: only loopback
  ...)".
- **Example config.** `config/run.example.json` shows `"embedding_base_url":
  "http://127.0.0.1:8081/v1"`.
- **Old runs.** Runs and collections started before this change cannot be resumed under
  the new settings identity. The code identity already refuses that after any code change,
  and no live model run exists yet.

B5 plan (`docs/superpowers/plans/2026-11-24-b5-rubric-and-baseline.md`):

- **Intervals need code.** `AGENTS.md` asks for a 95% interval beside every rate. The
  baseline report therefore needs the Clopper–Pearson part of the `stats` extract, which
  PORTING-MAP §8 schedules for B7. The plan moves that part forward to B5. It is not built
  yet.
- **Smoke first.** A smoke run (`purpose` `smoke`, development split, 5 items) checks both
  servers and the schema before the baseline collection. It is diagnostic only and never
  counts toward the baseline.
- **No failure rate from the gate.** "Honest failure rate" (plan §9 B5) is reported only
  once Chad's labels (B6) and the calibrated judge (B7) exist. It is never estimated from
  gate drops.

### Open questions for Chad (B5)

1. **Split of the measured runs.** The plan and `AGENTS.md` do not name the split the
   baseline run uses. They require that no profile leaks between the development and
   assessed sets, that judge v2 examples come from development disagreements, that Phase A
   calibrates on the baseline items, and that the two arms are compared.
   - The assistant recommends the assessed split (6 profiles) for both `baseline` and
     `corrected`, with smoke runs and any items labeled only to draw judge v2 examples on
     the development split (12 profiles). The two arms then share their profiles, and
     judge examples cannot leak into the measured agreement. The cost is more labeling for
     judge v2.
   - The alternative is both arms on the development split. That labels fewer items, but
     the assessed split goes unused in MP1, and the v2 examples would come from the items
     whose agreement they are meant to raise.

   **Decided by Chad on November 24, 2026:** "Assessed split (Recommended)". Both
   measured arms (`baseline`, `corrected`) run on the assessed split; smoke runs and any
   items labeled only to draw judge v2 examples run on the development split.
2. **Rubric.** Accept, edit or reject `config/rubric.json` (anchors, labeling notes and
   borderline rulings) before B6's labels, including the two wording changes above (D2
   confirmation for the typical hazards only; no skipping). Also confirm the casing of the
   dimension names: the rubric uses the plan's sentence case ("Answer completeness") and
   `load_rubric` accepts only that exact spelling; if the course brief writes them in title
   case ("Answer Completeness"), say which to use. A change needs a new rubric version and
   changes the rubric hash.
3. **Go-ahead.** Approve the smoke run and then the baseline collection, once both servers
   are reachable.
   Chad's instruction on November 24, 2026 was "Go on B5."; the smoke run and then the
   baseline collection proceed under it, each only against servers that are already
   reachable.

### November 24, 2026: first smoke run; thinking turned off

The first smoke run (run ID `smoke-2026-11-24-a`; `purpose` `smoke`, development split,
5 slots, `max_tokens` 2000) used a local thinking model. 14 of its 15 attempts ended with
`finish_reason` `"length"` after spending the whole token budget on reasoning
(`reasoning_content` of about 8,000 to 9,000 characters; the content was empty or cut
off). Initial-attempt schema validity was 0 of 5, retry recovery 1, and 4 slots were
exhausted. The run's status is `incomplete` (exit 3); it took about 33 minutes. A smoke
run is diagnostic only: these figures never count toward the baseline, are never
submitted and never calibrate anything.

A direct test against the same server showed that it honours the request field
`chat_template_kwargs` `{"enable_thinking": false}`: `reasoning_content` came back empty,
with 6 completion tokens against 185 with thinking on.

Owner decision (Chad, November 24, 2026): "Turn thinking off (Recommended)".

Assistant's calls (not owner decisions) on how the setting works:

- **Field.** The run config gains `enable_thinking`: `true`, `false` or left out (`null`,
  the default). It is a strict boolean: `"false"`, `0` or `1` is refused at load (exit 2),
  and `InstructorClient` refuses a non-boolean before any request.
- **Unset sends nothing.** Left out, no chat request carries `chat_template_kwargs`, so
  every existing config sends the same requests as before.
- **Chat requests only.** `true` or `false` adds `"chat_template_kwargs":
  {"enable_thinking": <value>}` to the JSON body of each generation request. It goes
  through the OpenAI SDK's `extra_body`, passed by Instructor's `create_with_completion`.
  Embedding requests never carry it.
- **Run identity.** `enable_thinking` is part of `public_settings`, recorded as `null`
  when unset, so it is in every run and collection manifest and in the run fingerprint.
  `generate --resume` and `collect --resume` refuse a changed value, as they do for
  `temperature`.
- **Not verified by the client.** The field is a server extension, not part of the OpenAI
  API. The client sends it and does not check that the server honoured it; each attempt's
  raw response (its `reasoning_content` and token usage) is the evidence.
- **Example config.** `config/run.example.json` shows `"enable_thinking": false` and
  nothing else changes. The baseline and corrected configs use `false` too, under Chad's
  decision; both arms must match, since the value is part of the identity.
- **The smoke run's evidence is kept unchanged.** `smoke-2026-11-24-a` stays as it is
  under the git-ignored `runs/`; it is not edited, deleted or resumed. The code change
  alters the implementation identity, and the new setting alters the settings, so it
  could not be resumed anyway. The next smoke run gets a new run ID.

### November 24, 2026: first baseline collection stopped; generator v1.1 and quote markup

The first baseline collection (collection ID `baseline-2026-11-24`; `purpose` `baseline`,
assessed split, generator v1, `enable_thinking` `false`) was stopped during batch 2.

What batch 1 showed (`baseline-2026-11-24-b01`): 70 slots, 70 valid initial attempts,
and the gate retained 19 of 70. Drops per check were `answer_length` 33, `quotes_verbatim`
29 and `tip_not_step_copy` 1; an item can fail several checks, so the drops add up to more
than the 51 items dropped.

- **Short answers.** The short answers were 15 to 59 words. The gate's D1 minimum is 60
  words, and generator v1 never stated a length.
- **Quotes.** The gate report records 47 failing quotes in the 29 items that `quotes_verbatim` dropped: 45 "not
  verbatim in its section" and 2 "2 words, need 5". A read-only replay of batch 1 under
  the new quote check (below) passes 41 of the 47, because they occur verbatim once RST
  inline markup is removed from both the quote and the section. 6 still fail, one in each
  of 6 items: 4 are paraphrases of their section (a changed letter case, an added "The",
  a dropped list number, a dropped bullet marker) and 2 are under the 5-word minimum. On
  the replay `quotes_verbatim` would drop 6 items rather than 29. A quicker count the
  assistant gave Chad before the replay (46 failing quotes, 39 passing without markup, 7
  "not in the source") did not match the gate report; these figures, from the gate report
  and the replay, supersede it.

Batch 2 (`baseline-2026-11-24-b02`) was interrupted with status `running`, after 54 request
starts and 53 attempts. The start without an attempt is an unknown outcome.

Owner decision (Chad, November 24, 2026): "Stop, fix, restart (Recommended)".

- **The stopped collection is kept as evidence.** Both batches and the collection are
  kept unchanged under the git-ignored `runs/`. They are never resumed, repaired, edited
  or deleted, and their figures never count as the baseline. The unknown outcome in batch
  2 uses up its attempt and stays disclosed.
- **The restart uses a new collection ID.** Its batches get new run IDs, so no earlier
  batch is adopted.

Iteration-log record for the prompt change (this carries into the B10 iteration log):

- **Date.** November 24, 2026.
- **Change.** Generator v1 → v1.1. `prompts/generator-v1.1.md` is identical to v1 except
  for the answer length. The instruction line says to answer "for the stated setup in at
  least 60 words" (v1: "for the stated setup."), and the `answer` field description reads
  "a direct answer for the stated setup, at least 60 words" (v1: "a direct answer for the
  stated setup"). The sentence after the instruction moves to the next line unchanged.
  v1's wording, including "direct", is kept; only the length is added. Every placeholder
  and every other line is byte-identical.
  `prompts/generator-v1.md` is unchanged and frozen, because runs `smoke-2026-11-24-a`,
  `smoke-2026-11-24-b` and `baseline-2026-11-24` used it. SHA-256 of v1:
  `04c6d155b534226f51b1256d787e8d715b073e1017e9533d5cd5ee62ec548b36`. SHA-256 of v1.1:
  `ee1dc9a122740ddd7540091da2dd9acd4ea1975278e87590286418b9bcbd75b1`.
  `tests/test_generator_prompts.py` pins v1's hash and checks that v1.1 differs only in
  those lines and states the gate's own minimum (`checks.MIN_ANSWER_WORDS`).
- **Hypothesis.** Stating the gate's 60-word D1 minimum in the prompt reduces
  `answer_length` drops without padding. The gate's check is unchanged. Whether the longer
  answers are padded is for Chad's blind labels and the judge to decide, not the gate.
- **Before.** Batch 1 of the stopped collection, as above: 70 slots, 70 valid initial
  attempts, 19 of 70 retained, with `answer_length` dropping 33 items (15 to 59 words)
  under v1.
- **After.** Restarted baseline `baseline-2026-11-24-r2`, batch 1 under v1.1:
  `answer_length` dropped 3 of 70 items (4.3%, 95% interval 0.9% to 12.0%), against
  33 of 70 under v1 (47.1%, 35.1% to 59.4%). The hypothesis held for this measure; it
  says nothing yet about answer quality, which B6's labels and B7's judge decide.
- **Decision** (assistant's call carrying out Chad's "Stop, fix, restart"; Chad can
  overrule it). v1.1 is the baseline prompt. This is a pre-baseline fix of a mismatch
  between the prompt and the gate, found by the first baseline collection, which was
  stopped. It is not the Phase B correction. Phase B stays one change to the prompt,
  pre-registered from the heatmap, and the corrected arm changes v1.1.
- **Next step.** Run the restarted baseline collection under a new collection ID with
  `prompt_path` `prompts/generator-v1.1.md` and the same settings otherwise. Then report
  its `answer_length` drops beside batch 1's as this record's "after".

Assistant's calls (not owner decisions; Chad can overrule any of them, and a change is a
new dated entry):

- **The quote check removes RST inline markup on both sides.** A quote passes if it is
  verbatim either as written or after RST inline markup is removed
  (`checks.strip_inline_markup`). The forms removed are: strong (`**text**`), emphasis
  (`*text*`), literal (` ``text`` `, its content kept as it is), interpreted text
  (`` `text` ``), roles (`` :role:`text` ``, including `` :domain:role:`text` ``, such as
  `:kbd:`, `:menuselection:`, `:ref:` and `:py:func:`), the trailing `_` or `__` of
  `` `link`_ `` and `` `anonymous link`__ ``, and the `<target>` of an explicit target (a
  link such as `` `text <target>`_ ``, or a cross-reference role such as `:ref:` or
  `:doc:`); in any other interpreted text or role the angle-bracket text is shown text and
  stays. The delimiters go and the text inside them stays. The two sides are not treated
  alike, so a quote cannot pass with words that only markup could hide: the section is
  compared with its explicit targets removed and, separately, kept; on the quote side only
  delimiters go, its `<target>` text always stays, and only a role name that the section
  itself uses is unmarked. Markup is recognised only within one paragraph (the text is
  split at blank lines first), and only where RST would open and close it (a start-string
  after the text's start, whitespace, a hyphen or an opening bracket or quote mark and
  before a non-space; an end-string after a non-space and before the text's end,
  whitespace or closing punctuation). Unpaired asterisks and backticks, and forms such as
  `5 * 3`, `*args`, `bim.add_*`, `C:/models/*.ifc` or `snake_case_`, stay as ordinary
  characters. No other character is changed. The reason is that 41 of the 47
  quotes that failed in batch 1 were verbatim once the markup was removed. This corrects a
  false fail and does not weaken the check. Every other quote rule stays as it was (the
  5-word minimum, whole-token boundaries, a cited and offered section), and so does the
  60-word D1 minimum. A paraphrased or too-short quote still fails, as the other 6 did.
- **The prompt path is not hard-coded.** `RunConfig.prompt_path` takes any prompt file
  that `load_prompt` accepts (it must contain the `{category}`, `{setup}` and `{sections}`
  placeholders). Each run records the prompt's SHA-256 and a copy of the prompt, and resume
  checks both. Nothing in the code allows only `generator-v1.md`. On this date the field's
  default and `config/run.example.json` still name v1, so the restarted baseline config
  must name v1.1 itself.

### November 24, 2026: baseline collection (B5)

The restarted baseline collection `baseline-2026-11-24-r2` ran on the assessed split with
generator v1.1, thinking off and the model pinned by its file hash. It reached `ready`
after one batch of 70 slots (about 56 minutes) and stopped; the batch budget of 3 was not
needed. Counts with 95% Clopper-Pearson intervals:

- **Initial-attempt schema validity:** 70 of 70 (100%, 94.9% to 100%). The course's ≥95%
  target is judged on this figure; the lower bound is just under 95%, which 70 slots
  cannot rule out. Retry recovery 0, exhausted slots 0, unknown outcomes 0.
- **Gate retention:** 56 of 70 (80.0%, 68.7% to 88.6%). Drops by check: `quotes_verbatim`
  10, `answer_length` 3, `tip_not_step_copy` 1. No exact or near duplicates.
- **Categories retained:** `bonsai_project_setup` 11, `bonsai_modeling` 10,
  `ifc_data_and_materials` 12, `model_exploration` 11, `files_versions_troubleshooting` 12.
  The collection's readiness rule (at least 50 retained, at least 10 per category) is
  met. The batch's own distribution check did not pass: `bonsai_modeling` is 10 of 56
  (17.9%), just under the 18% minimum share (B4 decision 6). This is reported, not
  adjusted; the cohort freezes 10 items per category, so the labeled set is exactly 20%
  per category.
- **Not measured here:** the baseline failure rate and its ≥15% target need Chad's blind
  labels (B6) and the calibrated judge (B7). Gate drops are heuristic screens, not rubric
  decisions, and retained items are never compared with dropped ones.

### November 24, 2026: rubric accepted

Chad reviewed `bonsai-rubric-v1` (labeling rules, the D1 to D6 anchors, labeling notes and
borderline rulings, including the strict D3 and D5 rulings and the plan's sentence-case
names) and decided on November 24, 2026: "Accept as drafted". `config/rubric.json` now has
status `chad_accepted` with that review record, and its hash changes with it (`bonsai-help
rubric check` prints the new value). B6 labels pin this version and hash. Any later change
is a new rubric version with a new dated entry, and labels already made keep the version
they pinned. This resolves B5 open question 2.

### November 24, 2026: baseline cohort frozen; B5 done

Owner decisions (Chad, November 24, 2026): "Freeze the cohort", then "Merge B5 and push".

- **The cohort.** Cohort `baseline-b5-cohort-1` was frozen from the ready collection
  `baseline-2026-11-24-r2` (`bonsai-help cohort`). It holds 50 items, 10 per category,
  all on the assessed split and all written by generator v1.1. The selection is the cohort
  module's own: 10 per category, seeded by the SHA-256 of the collection id. Its record
  and the collection's freeze receipt stay under the git-ignored `runs/`, and
  `cohort-status` verifies them.
- **Read only from now on.** The cohort and its collection are never rewritten. B6 and B8
  draw their labeling selections from this cohort. B6 selects 30 of the 50 items, and
  the 20 that B6 does not select are left for B8's blind mixed queue (below).
- **B5 is done.** The rubric is accepted (entry above), the baseline is collected and the
  cohort is frozen. The Clopper-Pearson `stats` code of the B5 plan's
  Task 3 and the `collection-report` command were built the same day on a separate branch
  and merged into B6 (next entry).
- **Not measured.** The baseline failure rate and its ≥15% target still need Chad's blind
  labels (B6) and the calibrated judge (B7).

### November 24, 2026: B5 report and gate freeze (assistant's calls)

These close B5 Task 3 (plan step 6). They are the assistant's calls, not Chad's decisions.

- **Clopper-Pearson interval.** `stats.clopper_pearson(k, n, confidence=0.95)` is ported
  from the earlier `compare_human` (PORTING-MAP §3.4, Clopper-Pearson only; Fisher, Holm
  and McNemar stay in B7-B8). `uv.lock` has no SciPy, so no dependency was added: each bound
  is bisected to 2^-64 on exact integer binomial tails, P(X >= k) for the lower bound and
  P(X <= k) for the upper, each equal to (1 - confidence) / 2, and the bracket's outer end
  is kept. The lower bound is exactly 0 for 0 of n and the upper exactly 1 for n of n.
  Counts that are not integers (a bool included), negative, above n, or with n = 0 are
  refused, and so is a confidence outside (0, 1). A float confidence is read through its
  decimal text, so 0.95 is exactly 19/20. The tests check reference values (70 of 70: lower
  bound 0.9487; 56 of 70: 0.6873 to 0.8861; 15 of 20: 0.5090 to 0.9134) and also that the
  binomial tail at each bound is the stated 2.5%, computed independently.
- **`collection-report` definitions.** The report reads a collection only through the
  checks `collection-status` applies (hash-verified ledgers and gate reports, metrics
  recomputed). It never generates, gates or calls an endpoint. Only gated batches count;
  an ungated or unstarted batch is listed, never counted. The three figures each carry a
  numerator, a denominator, the rate and a 95% Clopper-Pearson interval:
  - Initial-attempt schema validity: schema-valid first attempts over planned slots. The
    ≥95% target is judged on the point estimate, compared exactly (57 of 60 meets it), with
    the interval beside it.
  - Retry recovery: the code counts schema-valid results at attempt 2 or later
    (`generate.generation_metrics`). The report divides that count by the slots without a
    schema-valid first attempt (`initial_slots - initial_valid`, which covers invalid
    output, transport failures and unknown outcomes). It is never added to the first
    figure.
  - Gate retention: items the gate retained over schema-valid items entering the gate. The
    cross-batch screens that run after the gate are reported apart, as drop counts.

  A rate whose denominator is 0 is undefined (`rate` and `interval` are null, and the text
  says "undefined"), never 0 or 1. The report also lists exhausted slot IDs and
  unknown-outcome attempt IDs, gate drops per check (one item can fail several checks, so
  the drops do not sum to the items dropped), retained counts and shares per category, the
  collection's own per-category minimum, and each batch's recorded gate share check. If
  the collection is frozen, it names the cohort and re-verifies it. It records the
  collection ID and manifest SHA-256 it was made from and the recorded hashes of
  `checks.py`, `gate.py`, `sampler.py` and the prompt. It states no failure rate, which
  needs Chad's blind labels (B6) and the judge (B7). The file is written once to
  `reports/<report-id>.json` under the artifact root (git-ignored `runs/`; the default ID
  is `<collection-id>-report`) by a hard link from a temporary file, so an existing report
  is never replaced (exit 2, "already exists; choose a new ID"). The exit codes follow
  `collection-status`: 0 for a ready collection; 1 for one that is not ready (the report is
  still written, with its status and reasons), a lock or changed evidence; 2 for a bad
  report ID. The command was demonstrated read-only on a copy of
  `baseline-2026-11-24-r2`'s evidence. Its figures match the baseline entry above: 70 of
  70 initial (94.9% to 100%), retry recovery undefined (0 of 0), 56 of 70 retained (68.7% to
  88.6%), 0 exhausted, 0 unknown, cohort `baseline-b5-cohort-1` verified. The report file
  under `runs/reports/` is written by running the command on the checkout.
- **Test fix.** In `test_resume_refuses_changed_settings_prompt_or_code`, the
  `embedding_endpoint` and `embedding_credential` cases rebuilt the config through a
  `model_dump` round trip. That round trip alone turns `timeout_seconds` 120 into 120.0,
  so both cases passed even with the embedding fields left out of the run identity. They
  now use `model_copy(update=...)`. In a scratch copy, the two mutations were checked:
  dropping `embedding_base_url` from `public_settings` fails the new `embedding_endpoint`
  case, and dropping `embedding_authentication` fails the new `embedding_credential` case.
  The old test passed under both mutations. `public_settings` and the identity
  normalisation are unchanged, so existing runs keep their identities.
- **Gate freeze.** `checks.py`, `gate.py`, `sampler.py`, the quote rules and the lexicon
  rules stay unchanged until the Phase B comparison is done. The corrected arm must differ
  from the baseline by the one pre-registered prompt change only, and a changed check
  would move both the gate figures and the items that reach labeling. Each batch records
  per-file hashes in its implementation identity, so the corrected arm's report can show
  the same hashes for these files. The whole source-tree hash still changes with any other
  code change, such as B6's labeling modules. The baseline's recorded hashes equal the
  current files' hashes on this date. The known check notes are kept as they are, for the
  same reason:
  - Two lead-in words in a row, such as "Then Open Object", are flagged.
  - A note on a Ctrl-C interrupt replaces the `--resume` advice.
  - A quote may drop a leading sign or a trailing unit.
  - The reviewer's note on literal-block stripping stands as written.

  Any of these may be revisited after B8, as a new dated entry.
- **B5 done.** The baseline collection is ready, cohort `baseline-b5-cohort-1` is frozen
  (the collection's `frozen.json` names it, and `cohort-status` and the report verify it),
  Chad accepted the rubric ("Accept as drafted"), and the report is built. Next is B6.

### November 24, 2026: B6 labeling tooling (assistant's calls)

Plan: `docs/superpowers/plans/2026-11-24-b6-labels.md`. The modules are
`evaluation_schemas`, `assessment`, `labels`, `human_reference` and `evaluation_cli`,
ported as behaviour-tested rewrites (PORTING-MAP §8). They come with the commands
`assessment create | status`, `label`, `label-status` and `freeze-human-reference`. No
label has been entered and no model was called. The tests write synthetic labels for
synthetic assessments under a temporary directory only. Their reviewer is
`"synthetic-reviewer"`, and their rubric's review words are "synthetic test acceptance,
not Chad's".

#### Chad's answers to the B6 questions (November 24, 2026)

Chad's answers are as the B6 plan records them, binding for B6 and B8:

1. **How many baseline items does B6 label?** (The minimum is 20, and the cohort has 50.)
   Answer: "30". B6's assessment selects 30 of the 50 cohort items (`--count 30`), which
   leaves 20 for B8.
2. **The reading of "blind" for B6.** In B6 each item is blind on its own, and every item
   is known to be a baseline item; arm blindness comes in B8's mixed queue. Answer: "Accept
   (Recommended)".
3. **Which baseline labels give the baseline figure for the improvement ratio?** Answer:
   "B8 mixed-queue labels (Recommended)". B6's labels serve Phase A calibration, and the
   improvement ratio uses B8's arm-blind baseline labels.
4. **Development-split items for judge v2.** Answer: "Generate in B7 (Recommended)". No
   development collection is made in B6. That collection is a new model run, and it needs
   Chad's go-ahead.
5. **Who runs `assessment create`?** Answer: "Assistant, on go-ahead (Recommended)". The
   assistant may run it after Chad's go-ahead and reports only the blind summary.
   `label` and `freeze-human-reference` stay Chad's alone.
6. **Display contents.** Answer: "Show category and quotes". The display shows the
   item's category and the model's quotes, each with the section id it names.

#### Design (assistant's calls; Chad can overrule any, and a change is a new dated entry)

1. **Two kinds of blindness.** In B6 each item is blind on its own. It is shown under an
   opaque blind id (`L-001`, ...) in one seeded, shuffled order, and nothing on screen
   names its run or arm. Plan §7 Step 3's arm blindness comes in B8. B8's mixed
   assessment holds the corrected cohort's items and baseline items that no earlier
   assessment selected (`--exclude-assessment`), shuffled into one queue. Development labels
   for judge v2 come from their own assessment kind. That kind is never mixed with arm
   sources and never enters an arm's denominator or the Phase A agreement.
2. **Sources are frozen cohorts, one per arm.** Each source is loaded through
   `cohort.load_cohort`, which re-verifies the collection evidence. The arm comes from the
   collection's identity and is never typed by the operator. `purpose` must be `baseline`
   or `corrected` and must equal `prompt_variant`, and `smoke` is refused. The split
   decides the kind: `assessed` makes an `arm` source and `development` a `development`
   source. Mixing kinds is refused.
3. **Seeded selection** (`sha256-stratified-v2`, per source). It leaves out the items
   that the excluded assessments selected. In each category it sorts the rest by
   `sha256(seed, cohort_id, item_id)` and takes `count / 5`. `count` is a multiple of 5:
   at least the rubric's `thresholds.blind_labels.minimum_per_arm` (20) for kind `arm`,
   and at least 5 for kind `development`. A shortfall in any category is refused, never
   padded. Each hash is the SHA-256 of the JSON array (`json.dumps` with default
   separators, `ensure_ascii=False`). Ties are broken by item id or trace id.
4. **Display order and blind ids.** All selected items are put into one order by
   `sha256(seed, "order", trace_id)`. Blind ids are positions in that order, so a blind id
   carries no source. A blind id is ASCII `L-[0-9]{3}`, and `L-000` is refused, because
   the plan's `\d` would also allow non-ASCII digits.
5. **Queue and key are kept apart.** `queue.json` holds only what the display and the
   label pins need: the blind id, the trace id, the payload hash, the seven fields, the
   category, the setup record, the quotes and the cited sections. `key.json` maps each
   blind id to its source, item id, run id and arm. The manifest seals both by SHA-256.
   `labels` and the display never read the key. Only `human_reference` reads it (after
   labeling), and later B7+ stages will. `load_assessment` never reads its own
   `key.json`. With excluded assessments, it reads their keys through an internal reader
   to re-derive the selection. A tampered `key.json` is therefore found by `load_key`,
   not by `load_assessment`.
6. **What the display shows.**
   - The item's seven fields, its category and the model's quotes, each quote with the
     section id it names.
   - A setup record rendered from `reference/setup-profiles.json` at create time:
     Blender and Bonsai versions, IFC schema, discipline and model state. The setup id,
     split, status and review are left out. Create refuses an item whose profile is
     unknown, outside the source's split or on another version line. The rendered record
     is protected by the queue hash, and `load_assessment` does not re-render it.
   - Each cited section's source, path, heading and full text, re-derived from the
     hash-verified fixture slice. The heading is the section's first nonblank line that is
     not an RST adornment.
   - Never shown: an offered section the item did not cite, the run id, the item id,
     the arm, the prompt variant or hash, the model, the generation time, the collection
     or cohort id, the gate results, judge output or other labels. The trace id and
     payload hash are pinned in each label but not displayed.
   - Characters in Unicode categories Cc (except newline and tab), Cf, Zl, Zp and Cs are
     shown escaped, so model text cannot drive the terminal.
7. **Rubric pin and gate.** `assessment create` refuses unless the rubric is
   `chad_accepted`. It stores a byte copy as `rubric.json` and pins `rubric_version`
   and `rubric_sha256`. `label`, each save and the freeze refuse before showing anything
   in three cases: the copy's hash differs from the pin, the pinned rubric is not
   `chad_accepted`, or the repository's current `config/rubric.json` has another hash.
   The last case gives "rubric changed since the assessment was created; create a new
   assessment".
   - `load_assessment` records the current rubric's hash
     (`Assessment.current_rubric_sha256`) and leaves the refusal to
     `labels.check_rubric_gate`.
   - `record_label` takes a required `rubric_path`, so every save re-runs the gate.
   - `label` and `freeze-human-reference` have no `--rubric` option. They always compare
     against the repository's `config/rubric.json`. Only `assessment create` takes
     `--rubric`, and it still requires `chad_accepted`.
8. **Decision values.** A label's `Decisions` has all six keys, each explicit, with the
   value `0`, `1` or `null` (unresolved). Booleans, floats and strings are refused.
   Unresolved is reported, is never a pass, and keeps the item in its denominator;
   `rubric.overall_pass` gives `None` or `False` for it, never `True`. A judge's
   `DimensionJudgment` allows only `0` or `1` with a nonblank reason. A judge that cannot
   decide has a failed or missing attempt, which B7 reports as unresolved.
9. **Interactive entry only.**
   - `label` and `freeze-human-reference` refuse (exit 2) unless both stdin and stdout are
     terminals. The refusal comes before anything is read or shown.
   - No flag or environment variable bypasses the check. The old non-interactive
     `--item-id/--decisions` path is not ported.
   - Each session starts with a line saying that the decisions are recorded as the
     reviewer's own, then a typed confirmation: `label <assessment_id>` or
     `freeze <assessment_id>`. End of input or Ctrl-C at the confirmation counts as no
     match, and nothing is written.
   - Like `gold packet import`, the check would pass a pseudo-terminal. That an assistant
     never uses one is a process rule in `AGENTS.md`.
10. **Entering one item.**
    - Each dimension takes `0`, `1`, `u` (unresolved), `?` (that dimension's labeling notes)
      or `q` (quit). There is no skip, because the rubric says an item is never skipped;
      `s` asks again.
    - After six answers the summary is shown, then an optional note (stripped of
      surrounding whitespace), then `save? [y/redo/q]`.
    - Nothing is written until `y`. Quitting, end of input or Ctrl-C mid-item writes
      nothing for that item, and the session ends with the label status.
11. **Ledger.**
    - Files: `labels.jsonl` holds hash-chained envelopes `{label, previous_sha256,
      sha256}`, appended and never rewritten. `labels-checkpoint.json` holds
      `{assessment_sha256, ledger_sha256, count}` and is written atomically after each
      append. `.labels.lock` is the exclusive writer lock.
    - `assessment create` writes no label file; the first saved label creates the ledger.
    - States: neither file means no labels yet. A ledger without a checkpoint means the
      first write was interrupted. A checkpoint without a ledger means evidence is
      missing. A hash, count or chain mismatch means the ledger was interrupted or edited.
      The last three, and a leftover lock, are refused with "preserve and inspect";
      nothing repairs, truncates, re-signs or deletes a file.
    - `ledger_state` returns the state with a detail text, and a broken chain reads as
      `interrupted`. Wrong pins or a foreign label (another assessment's hash, a blind
      id not in the queue) are reported by `load_labels`. `label_status` shows these with
      status `not_intact` and a `problem` text, and leaves its counts empty; it never
      takes the lock and never writes.
    - `load_labels` also refuses a `blind` label after a `post_review` one, and a
      `post_review` label when no human reference exists.
12. **Corrections.** `label --amend L-NNN --supersedes LABEL_ID` shows the item again
    without its earlier decisions and records a new label. `supersedes_label_id` must be
    the current effective label for that blind id. It is typed as a UUID4 label id, is
    always present (explicitly `null` for a first label) and may not equal the label's own
    id. Before the freeze an amendment is `blind`. After it the amendment is `post_review`
    and never changes the frozen reference.
13. **Freezing the human reference.** `freeze_reference` writes `human-reference.json`
    once, sealed by SHA-256. Every refusal comes before any write. It needs:
    - the declaration (`--declare-blind` plus the typed confirmation) and a nonblank
      reviewer;
    - the rubric gate;
    - an intact, unlocked ledger;
    - an effective `blind` label from the declaring reviewer for every selected blind id;
    - for kind `arm`, at least the rubric's per-arm minimum in each arm (kind
      `development`: at least 5);
    - no `judges/` entry of any kind under the assessment. Even an empty directory or a
      plain file blocks the freeze, which is stricter than the old rule of "any files
      inside".

    The freeze reads the ledger and computes its prefix under the labels lock. The prefix
    line count comes from the parsed lines, so a blank or broken line is refused. The
    reference holds:
    - the effective labels as full label records, notes included (it stays local, and
      B10's exporter drops notes);
    - the prefix's SHA-256 and line count, the kind and the pins;
    - counts as a total plus groups (each arm for kind `arm`, the one group `development`
      for kind `development`). Each group gives items, unresolved items and unresolved
      decisions per dimension, read from the key now that labeling is complete.

    Overall pass and fail rates are left to B7 and B9. Unresolved decisions do not block a
    freeze; they are reported and stay in the denominators. `load_reference` re-checks the
    per-group minimum and the key's arms. It refuses a `blind` label after the frozen
    prefix and ignores later `post_review` labels.
    - The error class is `HumanReferenceError`, not the plan's `ReferenceError`, which
      would shadow Python's built-in.
    - Obligation for B7: an assessed judge run calls `human_reference.load_reference`
      first, refuses without a frozen reference, and writes only under
      `<assessment>/judges/`. Judge evidence can therefore never come before the frozen
      labels.
14. **Ids, paths and immutability.**
    - An assessment id follows the `tracing.run_directory` safe-id rule. README advises a
      neutral id for a mixed assessment (`b8-blind-1`, not `corrected-...`), because Chad
      types it.
    - Assessments live under `<artifact root>/assessments/`. An artifact root inside the
      repository other than `runs/` is refused, and so is a symlinked `assessments`
      directory.
    - Assessments, checkpoints and references are never overwritten. A directory without
      `manifest.json`, which is written last, is an interrupted create: it is reported for
      inspection and never reused.
    - A second `assessment create` with an existing id exits 1 (a refused state), unlike
      `collect`'s exit 2 for an existing id.
    - Exclusion works on (cohort id, item id) pairs. Each excluded assessment's manifest
      seal is pinned in `selection.excluded`.

#### Schema and command details (assistant's calls)

- **Label models.** Every model is `strict=True`, `extra="forbid"`, `frozen=True` and
  `hide_input_in_errors=True`. A label cannot change after it is created, and a note never
  appears in a validation error. `assessment_sha256`, `payload_sha256` and
  `rubric_sha256` are 64 lower-case hex characters. `assessment_id` follows the safe-id
  rule, and `rubric_version` the pattern `bonsai-rubric-vN`. A timestamp is any ISO-8601
  UTC form with offset zero (`Z` or `+00:00`), and its exact text is kept. A label has no
  provenance field (`arm`, `run_id`, `item_id`, `model`, `prompt_variant` are refused).
- **Errors.** `assessment.UsageError` (a subclass of `AssessmentError`) marks a
  malformed request: a bad id, seed, cohort or exclude list, a count that is not a
  positive multiple of 5, or a count below the kind's minimum. It maps to exit 2. A
  selection shortfall, including a count above what is available, is a refused state
  (exit 1).
- **Exit codes.** 0 means done, or labeling complete. 1 means a refused state: a rubric
  not accepted or changed, a ledger not intact or locked, an incomplete selection
  (`label` exits 1 when the session ends incomplete, like `label-status`), an unmet
  freeze precondition, an unmatched confirmation, or changed or missing evidence. 2
  means a usage or configuration error, including a stdin or stdout that is not a
  terminal. 130 means interrupted. Errors are one line with absolute paths redacted.
- **Freeze order.** `freeze-human-reference` checks every precondition it can before it
  prints the declaration line and asks for `freeze <id>`: the declaration, the reviewer,
  the assessment, the rubric gate, no existing reference, and an intact and complete
  ledger.
- **Fixed paths.** The fixtures, doc sources and setup profiles are the repository's
  fixed paths; there are no `--fixtures-dir` or `--reference-dir` options here. The
  artifact-root rule is the B4 rule.
- **Blind summaries.** `assessment status` and `label-status` print blind totals, blind
  ids, label ids and pins. They never print a run, item or trace id, an arm, a count per
  arm, a model or a prompt. `assessment status` adds whether the current rubric still
  matches the pin and the ledger's state. The freeze summary gives totals and unresolved
  counts, not the per-arm groups.
- **Test helper.** `tests/evaluation_support.py` builds the synthetic ready collections,
  frozen cohorts and test rubric under a temporary directory. The tests use sentinel
  run, model, prompt, collection and cohort ids, which no display or status output may
  contain.
- **Not built in B6.** The drift tests of the plan's Task 6 (the per-arm minimum against
  the rubric's blind-label count, and the label dimensions against the rubric's) are not
  written yet.

### November 24, 2026: B6 assessment created; baseline report written

On Chad's instruction "Do everything you can" (November 24, 2026), which gives the go-ahead
for the step his B6 answer 5 left to the assistant ("Assistant, on go-ahead
(Recommended)"):

- **Baseline report.** `bonsai-help collection-report --collection-id
  baseline-2026-11-24-r2 --report-id baseline-2026-11-24-r2-b5-report` wrote the report
  once under the git-ignored `runs/reports/`. Its figures are those in "baseline
  collection (B5)" above.
- **Assessment.** `bonsai-help assessment create --assessment-id b6-labels-1 --cohort
  baseline-b5-cohort-1 --count 30 --seed 20261124` selected 30 of the 50 cohort items
  (kind `arm`, one source), pinned to `bonsai-rubric-v1` (SHA-256 `456aba48…`). Only its
  blind summary was read; no label file exists. The 20 cohort items it did not select stay
  for B8's mixed queue. Labeling is Chad's alone: `bonsai-help label --assessment-id
  b6-labels-1 --reviewer "<name>"` in his own terminal.

### November 24, 2026: judge model

Owner decision (Chad, November 24, 2026): "use Llama 3.3 70B for the judge".

- The judge is a different model family from the baseline's generator (a local Qwen
  model), which `AGENTS.md` requires for assessed use. The qualification basis is
  therefore `distinct_model`, with this entry as its decision reference.
- The judge model's file name and hash go only in the git-ignored local judge config
  (`config/judge.local.json`, covered by `config/*.local.json`) or a file outside the
  repository, never in Git. `config/judge.example.json` uses placeholder model ids.
- No judge run has been made. Serving the model, its settings and each judge run need
  Chad's answers below and his go-ahead.

### November 24, 2026: B7 judge (assistant's calls)

Plan: `docs/superpowers/plans/2026-11-24-b7-judge.md`, including its final "Refinements to
apply during the build". The modules are `judge_config`, `judge`, `display`,
`qualification`, `acceptance`, `calibration` and `judge_examples`, with a read-only
`collection.recorded_checks` and the commands `judge`, `judge-status`, `judge-qualify`,
`judge-examples`, `calibrate` and `judge-freeze`. These are the assistant's calls, not
Chad's decisions; Chad can overrule any, and a change is a new dated entry.

No model was called. No judge run, agreement figure, calibration report, qualification
receipt, example pool or frozen judge exists outside the tests, which use synthetic
assessments, labels and references under a temporary directory and fake transports.
Judge v2 (`prompts/judge-v2.md`) is not written: it is written from real development
disagreements and pre-registered in its own dated entry. `checks.py`, `gate.py` and
`sampler.py` are unchanged (gate freeze above; `tests/test_gate_freeze.py` pins their
hashes).

#### Design (the plan's Decisions 1 to 16)

1. **A separate `JudgeConfig`** (`judge_config.py`), not a subclass of `RunConfig`. It has
   the local-endpoint and credential rules of `RunConfig` (one credential source, values
   never in config, prompts, arguments, logs or manifests; `hosted: true` refused at
   load), `purpose` `smoke` or `measured` (`measured` needs `model_identity` and
   `model_sha256`), temperature default 0.0, `timeout_seconds` default 300 and at most 600,
   `max_tokens` default 1500, `max_attempts` default 2 and at most 3, `examples_k` default
   4 (1 to 6), and optional embedding settings for v2. `public_settings()` leaves out every
   credential name and path.
2. **Prompt version and placeholders.** The version is the file stem (`judge-v1`), and the
   identity records it with the file's SHA-256; the run directory keeps a copy. The prompt
   must hold exactly `{category}`, `{setup}`, `{item}`, `{quotes}`, `{sections}`, `{checks}`
   and `{fence}`, plus `{examples}` if and only if the run has an example pool. The rendered
   prompt is the system message; the user message is fixed.
3. **Judge v1 is criteria and labeling rules only.** `prompts/judge-v1.md` carries the
   accepted rubric's labeling rules, anchors and labeling notes verbatim, with no examples,
   and a short section, "How these rules apply to you", with three adaptations for the
   judge's evidence (Open question 4). A drift test fails if a rubric string is missing,
   and a premise test pins what the prompt says about the frozen checks.
4. **What the judge sees.** What Chad's display shows (category, setup record, seven
   fields, the model's quotes and the full cited section texts, re-derived from the
   hash-verified fixture slice, with B6's control-character escaping), plus the check
   results the gate recorded for the item (plan §7 Step 4). Each kind of text sits in its
   own block, `<<<BEGIN {fence} NAME>>>` to `<<<END {fence} NAME>>>`, where the fence is the
   first 16 hex characters of the SHA-256 of the canonical JSON of the unfenced inputs under
   the domain `bonsai-judge-fence-v1`. A fence that occurs in any block's text is refused
   before the attempt starts. The judge reads `key.json` only to find each item's run and
   gate record; nothing from the key reaches a message.
5. **Run layout.** `<assessment>/judges/<judge_run_id>/` holds `manifest.json`, `prompt.md`,
   `starts.jsonl`, `attempts.jsonl` and, for v2, `examples.json`. The identity covers the
   public settings, the prompt, the assessment, the reference and qualification (measured
   runs), the pool and `examples_k` (v2), the source generators' temperatures and model
   hashes, and the implementation identity. Attempt ids are
   `<judge_run_id>:<blind_id>:<n>`.
6. **Budgets.** At most `max_attempts` per item, never more on resume. At most 3 measured
   judge runs per assessment: on the B6 baseline reference these are v1 and v2, plus one
   spare that needs Chad's decision.
7. **Qualification.** `judge-qualify` writes `<artifact root>/judge-qualifications/<id>.json`
   once, with the judge's public settings, `model_identity` and `model_sha256` (under
   git-ignored `runs/` only), the basis `distinct_model` with the reference "DECISIONS.md,
   November 24, 2026: judge model", and as evidence a complete smoke run of the same model
   and settings in which every reply reported the configured model id. The same-model basis
   of PORTING-MAP §3.3 is not built, because Chad chose a distinct model.
8. **Agreement.** Per dimension, over every selected blind id: `agreement = matching / n`.
   An unresolved human decision or a missing judge decision is in `n` and never matches;
   both are counted. Confusion counts are over the pairs where both decisions exist. TPR is
   `h1_j1 / (h1_j1 + h1_j0)` and TNR `h0_j0 / (h0_j0 + h0_j1)`. Agreement, TPR and TNR each
   carry a 95% Clopper-Pearson interval; a zero denominator is null. The minimum is met
   when `matching / n >= 0.8`, compared exactly as fractions (24 of 30 meets it, 23 of 30
   does not). Per-category agreement has no threshold.
9. **Readiness.** A report is `ready` only for an `arm` assessment with a frozen, verified
   reference, a complete measured run, a valid qualification, every reply from the
   configured model, a judge temperature below every source generator's, the reference's
   rubric pin and every dimension at or above the minimum; otherwise `pending` with every
   reason. A development assessment or a smoke run is `diagnostic`. An unknown outcome is
   disclosed (count and attempt ids) and does not by itself block readiness; an item left
   without a valid judgment does, because it counts against agreement.
10. **Example pool for v2.** Built once from a development assessment with a frozen
    reference and a complete measured v1 run: the (blind id, dimension) pairs where Chad's
    resolved decision differs from the judge's, each with the item's category, setup,
    fields, that dimension's check lines, Chad's decision and the matching rubric anchor.
    No note and no judge reason enters it. One vector per item (`question + "\n" + answer`)
    with the gate's embedding model; another model is refused. Sealed by SHA-256.
11. **Selection by similarity.** For a v2 run, each judged item's vector is computed when the
    run is created, before any chat call; the `examples_k` nearest entries by cosine
    similarity are chosen, ties broken by entry id, and each start record lists its
    `example_ids`. A pool that shares a trace id or payload hash with the judged assessment,
    or comes from a non-development source, is refused.
12. **Judge v2 is pre-registered.** v2 is v1 plus a "Rules from development disagreements"
    section and an `{examples}` placeholder. Each rule comes from at least two development
    disagreements in the same dimension and direction, names the rubric note it applies and
    never changes the rubric's meaning. Before any judge result on the baseline reference is
    read, a dated entry records the v2 SHA-256, the pool SHA-256, `examples_k` and the
    selection rule in 13; it is also v2's iteration-log record. v2 is not scored on the
    development assessment, whose disagreements are its examples.
13. **Which judge is frozen.** After v1 and v2 have each run once on the B6 baseline
    reference: v2 if its report is `ready`, otherwise v1 if `ready`, otherwise Phase A is
    not met and Chad decides (Open question 7). `judge-freeze` accepts only a `ready` report
    and writes `<artifact root>/judge-selections/<id>.json`. The frozen identity pins the
    public settings, `model_identity`, `model_sha256`, the prompt, the pool and
    `examples_k`, the SHA-256 of each module in `judge.FROZEN_JUDGE_MODULES`, the installed
    versions of `judge.MESSAGE_PATH_DISTRIBUTIONS` (each checked against `uv.lock`), the
    SHA-256 of `Judgment.model_json_schema()` and the SHA-256 of the request schema
    Instructor prepares for the configured mode. `judge.render_path_closure()` follows every
    `bonsai_help` import by AST from the judge modules; every module it reaches must be
    frozen or listed in `judge.RENDER_PATH_EXEMPT` with a reason, or `frozen_identity`
    refuses. On the built package the closure reaches 29 modules:
    - frozen (19): `judge`, `judge_config`, `judge_examples`, `display`, `docs_index`,
      `schemas`, `doc_sources`, `doc_snapshot`, `git_fetch`, `setup`,
      `evaluation_schemas`, `model_client`, `assessment`, `rubric`, `collection`, `gate`,
      `generate`, `sampler`, `checks`;
    - exempt (10): `config`, `tracing`, `cohort`, `labels`, `human_reference`,
      `qualification`, `calibration`, `acceptance`, `stats`, `__init__`.

    The message-path distributions are `instructor`, `openai`, `pydantic`, `pydantic-core`,
    `httpx`, `jiter` and `docstring-parser` (refinement 1). A `--frozen-judge` run must
    match the frozen identity exactly. B8 changes no frozen module; if it must, that is a
    dated entry and the judge is no longer the frozen one. The whole-package implementation
    identity is recorded but not required to match, because B8 adds modules.
14. **Stats extract.** B7 uses only `stats.clopper_pearson`. Fisher, Holm and McNemar move to
    B8 with `analysis` (PORTING-MAP §8).
15. **A read-only gate-record helper.** `collection.recorded_checks` returns an item's
    checks from a verified gate report. `collection.py` is not under the gate freeze; from
    `judge-freeze` on it is in the frozen judge identity.
16. **Per-item disagreements in a separate file.** A calibration report is
    `<assessment>/calibration/<report_id>.json` (status, reasons, pins and the aggregate
    figures per dimension, category and arm) and `<report_id>.disagreements.json` (blind
    id, dimension, human decision, judge decision, judge reason), whose SHA-256 the main
    report pins. `calibrate` prints only the aggregate figures.

Reading rule for later judge prompts: whoever writes a judge prompt after v2 (v3 or later)
reads only the main report of an `arm` assessment, never its disagreements file, and
`judge_examples` never reads either file of an `arm` report; if an author has seen an `arm`
disagreements file, that prompt's iteration-log entry says so and the prompt is reported
as written with knowledge of the assessed reference.

Export rule (not in B7): any B10 export of judge runs, calibration reports, qualification
receipts or frozen-judge selections keeps the public settings minus `model_identity`,
`model_sha256`, and `model` or any reported model id when it holds the model file name,
drops any path holding the model file name, and keeps the prompt and the model family
Chad stated ("Llama 3.3 70B").

#### Calls made during the build

Judge configuration and prompt v1 (Task 1):
- B6 kept `decision` before `reason` in `DimensionJudgment`, so Decision 3's fallback
  applies: judge v1's "Your reply" paragraph and JSON template put the decision first and
  no longer ask for the reason first. B6's `evaluation_schemas.py` is unchanged.
  `test_judge_prompt_template_matches_schema_order` holds the prompt to the schema's order.
- `purpose` has no default, so every judge config says `smoke` or `measured`. Neither
  credential field has a default, so the one credential source is always set explicitly.
  The example config names a new environment variable, `BONSAI_HELP_JUDGE_API_KEY`.
- The embedding endpoint and credential fall back to the chat ones when only
  `embedding_model` is set, as in `RunConfig`; embedding fields without `embedding_model`
  are refused.
- The prompt file's stem must match `judge-v<N>` (optionally `.M`), so the recorded
  version always reads as a version. `load_judge_prompt` raises `ValueError`, which the
  CLI maps to exit 2.
- The premise test also checks that `menu_paths_known` never examines a menu path in the
  answer field, one more premise the prompt states.
- `test_judge_v1_hash_is_pinned` is not added yet. It waits for Chad's answers to Open
  questions 1, 3 and 4, and must be added before the first judge run. (Added November 25,
  2026; see "November 25, 2026: judge v1 pinned and judge-freeze enforces the selection rule".)

Acceptance policy (Task 2):
- `acceptance_result` decides from the integer `matching` and `n` of each dimension alone
  and ignores any precomputed agreement field, so the comparison is exact. A dimension that
  is missing or has `n == 0` fails; malformed rows and unknown dimension ids raise
  `ValueError`.
- It refuses a rubric whose `per_dimension_minimum` differs from
  `rubric.COURSE_THRESHOLDS`, the one place the course value lives, so no value is typed a
  second time. The decimal minimum is read exactly (`Fraction(repr(value))`).
- `policy_sha256` is the digest of the policy (its minimum and dimension ids); the rubric is
  pinned separately by calibration.

Qualification (Task 3):
- The smoke evidence must report `status` complete, `purpose` smoke, the same public
  settings, and every reported model id equal to the configured one.
- The qualified settings are the model and how it is called. `purpose`, `prompt_path`, the
  embedding settings, `examples_k`, `artifact_root` and `hosted` are left out, so one
  receipt covers judge v1 and v2 with the same model and settings. The endpoint
  (`base_url`) and the attempt settings (`max_attempts`, `timeout_seconds`) are qualified,
  so moving the server or changing the timeout needs a new receipt (Open question 12).
- Distinctness compares model names and identities across both fields, ignoring letter
  case; `model_sha256` is compared exactly.
- `validate_qualification` re-reads the smoke assessment and smoke run every time and
  refuses any change to the evidence. The receipt records the smoke assessment's
  generators (model, identity, hash, temperature) under the git-ignored artifact root.

Judge run (Task 4):
- A smoke run is also refused on a development assessment that already has a labels
  ledger, a frozen reference or a labels lock, and it refuses a qualification or a frozen
  judge.
- The reported-model check applies to smoke runs too, so the qualification evidence shows
  the real reported model ids. A reply with no model id is never a valid judgment.
- Check order, all before any write: smoke and kind rules, then the generator
  temperature and the distinct model, then the frozen reference, then the qualification.
- The measured-run budget counts every run directory under `judges/` whose manifest purpose
  is not `smoke`; an unreadable directory, such as an interrupted create, counts as
  measured.
- The frozen identity's `settings` is the whole `public_settings()`, so a B8 config must
  match it exactly.
- The fence's input is the documented unfenced values, with sections as a list of
  [block name, body] pairs; setup values and quote and check text stay on one line, with
  each line break shown as `\n`.
- `collection.batch_recorded_checks` was added beside `recorded_checks`, so each batch's
  gate report is verified once per run rather than once per item.
- `labels.py` now imports `escape_control` and `section_heading` from `display.py`, with no
  behaviour change; B6's display tests pass unchanged.

Calibration and the frozen judge (Task 5):
- The qualification is re-checked by rebuilding the `JudgeConfig` from the run's recorded
  public settings, with placeholder credential sources that are never read.
- A measured run whose frozen reference is missing or changed is refused
  (`CalibrationError`, nothing written) rather than given a `pending` report, because the
  run cannot be verified (Open question 13). A smoke run with no reference gets a
  `diagnostic` report with null figures and that reason.
- A same-model judge (by `model`, `model_identity` or `model_sha256`) gives `diagnostic`.
  A reply that reported another model id, no id, or a generator's id blocks readiness even
  when the run is complete; the reason counts such replies without printing the id.
- Disagreements are resolved pairs that differ only; an unresolved human decision or a
  missing judgment is never a disagreement. The disagreements file is a JSON list of
  entries with exactly `blind_id`, `dimension`, `human`, `judge` and `judge_reason`.
- Per-category and per-arm rows carry no `meets_minimum` and add no reasons. A development
  assessment's group is `development`. All five categories are listed, those with `n = 0`
  with null figures.
- `freeze_judge` rebuilds the report from current evidence and refuses any difference
  except `report_id`, `created_at` and `sha256`. `load_selection` also checks the pinned
  report file's SHA-256. `freeze_judge` does not itself enforce the pre-registered
  selection rule in Decision 13; the procedure does (Open question 14). (Superseded
  November 25, 2026: the rule is enforced in code; see "November 25, 2026: judge v1 pinned and judge-freeze enforces the selection rule".)

Judge v2 example pool and selection (Task 6):
- Entry ids are `E-001`, `E-002`, ... in `calibration.agreement`'s order (dimension, then
  display order). Each entry is self-contained; vectors, trace ids and payload hashes are
  stored once per item.
- A "judge v1 run" is a measured, complete run whose identity has no example pool.
  `build_pool` refuses a run with no disagreements, and `select_examples` refuses an
  `examples_k` larger than the pool, so every judged item gets exactly `k` examples.
- `load_pool` re-checks the seal, the development source, each pooled item against its
  queue entry and each human decision against the frozen reference; it does not re-validate
  the source judge run's ledgers.
- A v2 run's `examples.json` also stores the judged items' vectors, so validation can
  re-derive the selection; they stay in that run and never enter a pool.
- `render_examples` shows the dimension, the setup record, the dimension's fields, its
  check lines, `Human decision: N (pass|fail)` and the anchor, each example in its own
  fenced `EXAMPLE n` block (domain `bonsai-judge-examples-fence-v1`), and not the
  category. Its field map is D1 question, answer, steps; D2 steps, safety_info; D3 answer,
  tools_required, steps; D4 question, answer, steps; D5 answer, steps; D6 steps, tips
  (refinement 2: the D4 and D5 checks rest on the steps).
- `judge_examples.embedder_for(config)` builds the embedding client from the judge config.
- Start records always carry `example_ids` (null for v1). `judge_run` refuses an existing
  run id and a spent budget before the embedding call.

Commands (Task 7):
- `judge`, `judge-qualify` and `judge-examples` default `--artifact-root` to the config's
  `artifact_root` and refuse a different one (exit 2), because it is part of the run
  identity. `judge-status`, `calibrate` and `judge-freeze` default to `runs`, as B6's
  commands do.
- A bad or unreadable judge prompt is refused by `judge` before any credential is read or
  any call is made, with exit 2.
- `judge-status` exits 0 for complete, 3 for incomplete and 1 for an interrupted run. An
  interrupted `judge` exits 130 and points to `judge-status` and `--resume`.
- `judge-qualify` prints only the receipt id, SHA-256, basis and evidence, so
  `model_identity` and `model_sha256` stay out of terminal output.
- Credential values read by `judge` and `judge-examples` are scrubbed from stdout and
  stderr.

Drift and freeze tests (Task 8): `test_judge_default_temperature_below_generator_default`,
`test_agreement_minimum_is_the_rubric_minimum` and
`test_judgment_dimensions_are_the_rubric_dimensions` in `tests/test_rubric_pipeline.py`, and
`test_gate_files_unchanged_until_phase_b` in `tests/test_gate_freeze.py`, which pins the
SHA-256 of `checks.py`, `gate.py` and `sampler.py` at `3b3c51e` and may change only with a
dated entry after the Phase B comparison.

#### Iteration-log record for judge v1 (this carries into the B10 iteration log)

- **Date.** November 24, 2026.
- **Change.** New prompt `prompts/judge-v1.md`: the accepted rubric's labeling rules,
  anchors and labeling notes verbatim, the three adaptations in "How these rules apply to
  you", the fenced input format of Decision 4 and a reply template. During the build the
  reply order became decision first, then reason, to match `DimensionJudgment`'s property
  order; the draft's reason-first order was dropped (Decision 3).
- **Hypothesis.** A judge given the rubric's own words and the labeler's evidence, plus the
  recorded check results, agrees with Chad's blind labels in each dimension at least 80% of
  the time.
- **Before and after.** No earlier judge exists, and no judge run has been made, so there is
  no measured figure. v1's development agreement is the first figure (procedure step 7).
- **Decision.** Draft. v1's SHA-256 is pinned by `test_judge_v1_hash_is_pinned` once Chad
  answers Open questions 1, 3 and 4, and before the first judge run. (Pinned November 25,
  2026; the record that carries into the iteration log is the one in that entry.)
- **Next step.** Chad's answers, then the smoke run on his go-ahead.

### Open questions for Chad (B7)

No answer is assumed; the recommended option applies only once Chad chooses it. On November
25, 2026 Chad answered 1, 3, 4 and 8, and the assistant settled 2, 5 and 9 to 14 as
assistant's calls that Chad can overrule (each marked below; see "November 25, 2026: judge v1 pinned and judge-freeze enforces the selection rule"). 6 stays
open. Chad answered 7 on November 25, 2026 ("(c) Go to B8 with v2, disclosed").

1. **Judge temperature.** It must be below the generator's 0.6. Recommended: 0.0, so the
   judge is as repeatable as the server allows. The alternative is 0.1, which may vary
   slightly between runs. The value is part of the frozen judge, so B8 uses it too.
   **Answered (Chad, November 25, 2026):** "0.0 (Recommended)".
2. **Serving the 70B judge.** Which local server and quantization, and which context
   window? A v1 request is about 6,000 to 7,000 tokens and a v2 request with 4 examples
   about 10,000. Recommended: a context of at least 16k tokens (32k for margin),
   `max_tokens` 1500 and `timeout_seconds` 300, raised to at most 600 if the server is
   slower, and `enable_thinking` left unset for a model that is not a thinking model.
   **Assistant's call (November 25, 2026):** a local OpenAI-compatible server with at least
   16k context and `enable_thinking` left unset, as recommended.
3. **Does the judge see the category and the model's quotes, as Chad's display does?**
   Recommended: yes, so the judge sees what Chad saw plus the check results plan §7 Step 4
   adds. This is settled before v1's hash is pinned.
   **Answered (Chad, November 25, 2026):** "Yes, same as me (Recommended)".
4. **The three adaptations in "How these rules apply to you".** (a) Only the cited
   sections confirm a typical D2 hazard, because the judge has no other pages. (b) For D3,
   a name the cited sections show is confirmed; a `bim.` id in tools_required or steps is
   confirmed to exist when `bim_operators_known` passed, but that confirms no panel, menu,
   setting or hotkey; `blender_operators_known` and `menu_paths_known` never confirm a name;
   every other name is confirmed only by the cited sections or D3 decides 0; memory never
   confirms a name. (c) Decide 0 when a pass cannot be confirmed. Recommended: keep these.
   The stricter alternative is that only the cited sections confirm any name, `bim.` ids
   included. Do they keep the meaning of the accepted rubric? If one changes it, the
   alternative is a new rubric version. Related: Chad's D2 labeling may use a pinned page
   outside the cited sections, which the judge cannot see; recommended, decide after the
   development disagreements whether v2 adds a fixed, cited set of hazard pages.
   **Answered (Chad, November 25, 2026):** "Accept (Recommended)". The related hazard-page
   question is not decided; it waits for the development disagreements.
5. **Unresolved decisions in agreement.** Recommended (Decision 8): an unresolved human
   decision or a missing judge decision counts in `n` and never matches. The alternative is
   to leave them out of `n` and report them.
   **Assistant's call (November 25, 2026):** strict, as recommended.
6. **What Chad reads before B8.** Recommended: the main calibration reports only, and the
   disagreements files after B8's reference is frozen, so his B8 labels are not pulled
   toward the judge. **Open** (for Chad).
7. **If Phase A is not met by v1 or v2:** (a) more development labels, then a v3 from
   development disagreements as the third and last measured run; (b) a dated threshold
   amendment with its reason; (c) report Phase A as not met and go on to B8 with the better
   judge under Decision 13's rule, which needs Chad's dated decision and a separately
   recorded `judge-freeze --phase-a-not-met --decision-ref TEXT` first. Recommended: (a),
   then (c) if v3 also falls short. No choice is needed until the result exists.
   **Answered** (Chad, November 25, 2026, once Phase A was measured and not met): "(c) Go
   to B8 with v2, disclosed"; see "November 25, 2026: Phase A not met; judge v2 carried to
   B8 (Chad's option (c))".
8. **Go-aheads.** Each when the servers are reachable: the development collection (plan
   procedure step 3, a new collection on the `development` split with the baseline's
   generator settings, about an hour of generation), the smoke judge run (step 4) and the
   measured judge runs (steps 7 and 10). Also: may the assistant run the development
   `assessment create` steps (4 and 6), as Chad allowed for B6?
   **Answered (Chad, November 25, 2026):** "Yes, start dev collection". The development
   collection `development-b7-1` is running from the main checkout, and the assistant may
   run the development `assessment create` steps.
   *Assistant's reading (not Chad's words):* the smoke judge run and the measured judge
   runs still need their own go-aheads.

Raised during the build:

9. **Schema order.** Should B6's `DimensionJudgment` declare `reason` before `decision`, so
   the prompt can ask for the reason first? It is now decision first, matching the schema.
   This must be settled before v1's hash is pinned.
   **Assistant's call (November 25, 2026):** decision before reason, unchanged.
10. **Credential name.** Is the new environment-variable name `BONSAI_HELP_JUDGE_API_KEY`
    for the judge server acceptable, or should the judge use the generator's
    `BONSAI_HELP_API_KEY`?
    **Assistant's call (November 25, 2026):** `BONSAI_HELP_JUDGE_API_KEY`, unchanged.
11. **Smoke runs and example pools.** Should a smoke run be allowed to take an example pool?
    It is not refused now.
    **Assistant's call (November 25, 2026):** allowed, diagnostic only, never calibration.
12. **What a qualification is tied to.** Should a receipt be tied to the endpoint
    (`base_url`) and the attempt settings (`max_attempts`, `timeout_seconds`), as now, or
    only to the model and its sampling settings?
    **Assistant's call (November 25, 2026):** tied to them, as now (stricter).
13. **A reference removed after judging.** Should a measured run whose frozen reference was
    removed or changed after judging get a `pending` report listing that reason, rather
    than being refused as now?
    **Assistant's call (November 25, 2026):** refused, as now (stricter).
14. **Enforcing the freeze rule in code.** Should `judge-freeze` enforce Decision 13's
    pre-registered rule (v2 if `ready`, else v1), or one selection per assessment? Now any
    `ready` report can be frozen, and the rule is the procedure's.
    **Assistant's call (November 25, 2026):** enforce the rule in code, and one selection
    per assessment. Built the same day.

### November 25, 2026: judge v1 pinned and judge-freeze enforces the selection rule

Owner decisions (Chad, November 25, 2026), answering B7 Open questions 1, 3, 4 and 8:

- Judge temperature (Open question 1): "0.0 (Recommended)".
- The judge sees the category and the model's quotes (Open question 3): "Yes, same as me
  (Recommended)".
- The three adaptations in "How these rules apply to you" (Open question 4): "Accept
  (Recommended)".
- Go-ahead (Open question 8): "Yes, start dev collection". The development collection
  `development-b7-1` is running from the main checkout, and the assistant may run the
  development `assessment create` steps (plan procedure steps 4 and 6).

The assistant reads the go-ahead strictly (not Chad's words): the smoke judge run and the
measured judge runs still need their own go-aheads.

Assistant's calls on the other open questions (Chad can overrule each; a change is a new
dated entry):

- Open question 5, unresolved decisions: an unresolved human decision or a missing judge
  decision stays in `n` and never matches (strict), because `AGENTS.md` says "a missing
  judgment is unresolved, not a pass".
- Open question 9, schema order: B6's `DimensionJudgment` keeps `decision` before `reason`,
  and judge v1 already matches that order, because changing the schema would alter B6's
  committed module.
- Open question 10, credential name: the judge's environment variable stays
  `BONSAI_HELP_JUDGE_API_KEY`, because the local configs use `api_key_file` anyway.
- Open question 11, smoke runs and example pools: a smoke run may take an example pool,
  because a smoke run is diagnostic only and never calibration.
- Open question 12, qualification: a receipt stays tied to `base_url`, `max_attempts` and
  `timeout_seconds`, because that is the stricter choice.
- Open question 13, a reference removed or changed after judging: the measured run is
  refused, not reported `pending`, because that is the stricter choice.
- Open question 14, the freeze rule: `judge-freeze` enforces Decision 13's pre-registered
  rule in code, and one selection per assessment, so the rule does not rest on the
  procedure alone (built below).
- Open question 2, serving the judge: a local OpenAI-compatible server with at least 16k
  context and `enable_thinking` left unset, because the v1 request is about 6,000 to 7,000
  tokens and Llama 3.3 is not a thinking model. The server software and quantization are
  Chad's, who serves the model.
- Open questions 6 (Chad reads only the main reports before B8) and 7 (if Phase A is not
  met) stay open for Chad; 7 is asked only once a result exists.

Judge v1 is pinned: `prompts/judge-v1.md` is unchanged, and
`tests/test_judge_prompts.py::test_judge_v1_hash_is_pinned` pins its SHA-256
`d8d1604f94d40a40b28a0973257b0db82654549665f3f9b279862d2d04342471`. No judge run has been
made yet; every judge run uses this text.

#### Iteration-log record for judge v1 (this carries into the B10 iteration log)

- **Date.** November 25, 2026.
- **Change.** The first judge prompt, `prompts/judge-v1.md` (SHA-256
  `d8d1604f94d40a40b28a0973257b0db82654549665f3f9b279862d2d04342471`): the accepted rubric's
  labeling rules, anchors and labeling notes verbatim, the three adaptations in "How these
  rules apply to you", the fenced input format of Decision 4 and a reply template.
- **Hypothesis.** A judge given the rubric's own words and the labeler's evidence, plus the
  recorded check results, agrees with Chad's blind labels in each dimension at least 80% of
  the time.
- **Before.** None: this is the first judge prompt.
- **After.** Pending the development run (plan procedure step 7) and the Phase A runs on the
  baseline reference (step 10).
- **Decision.** v1 is pinned with Chad's answers above (temperature 0.0; the judge sees the
  category and the quotes; the three adaptations accepted), with the decision before the
  reason in each dimension to match `DimensionJudgment`'s schema order.
- **Next step.** The development collection and cohort (running), the 5-item development
  smoke assessment, then the smoke judge run on Chad's go-ahead and `judge-qualify`.

#### Decision 13's rule in code (assistant's calls)

- `calibration.preregistered_choice(root, assessment_id)` applies the rule. It runs only
  when `judge-v1` and `judge-v2` have each been measured exactly once on the assessment
  ("after v1 and v2 have each run once") and every measured run has a calibration report.
  It verifies every report on the assessment and re-derives each from the evidence; a
  report whose evidence changed is refused, as `freeze_judge` already refused for the frozen
  report.
- The choice is exactly the rule as pre-registered: v2 if its report is `ready`, else v1
  if its report is `ready`, else Phase A is not met.
- A measured run on the assessment whose prompt version is anything other than `judge-v1`
  or `judge-v2` (a `judge-v3`, the spare in Decision 6, or a `judge-v1.1`) is outside the
  rule, so `preregistered_choice` and `judge-freeze` refuse, saying that a third measured
  run needs Chad's dated decision and a new rule. The code does not extend the rule to a
  third run, because that would pre-decide Open question 7(a). The version is the recorded
  prompt stem.
- A prompt version measured twice on the assessment is refused, because the rule compares
  one run per version; a repeat would need a new dated decision.
- When no report is `ready`, Phase A is not met. `preregistered_choice` names the run the
  rule would carry forward under Open question 7(c), by the stated tie-breaks between v1
  and v2: more dimensions at or above the minimum, then the higher minimum per-dimension
  agreement (exact fractions), then the later prompt version (v2). `judge-freeze` still
  refuses, because `--phase-a-not-met` is not built and needs Chad's dated decision first.
- `freeze_judge` refuses any report other than the rule's choice, naming the chosen run,
  and refuses a second selection for an assessment that already has one, under any id. It
  checks this before deriving anything and again under the selection lock. An unreadable
  selection file is refused, because it might belong to the assessment.
- Anything else in the assessment's `calibration/` directory (a lock, a leftover temporary
  file, a disagreements file with no main report) is an interrupted or active write, and the
  rule refuses until it is inspected.
- The selection's `basis.rule` text now states the rule. No selection exists, so nothing
  written is affected.
- The code change is in `calibration.py` (exempt from the frozen judge list because it runs
  after judging) and the `judge-freeze` help and docstring in `evaluation_cli.py`. No module
  in `judge.FROZEN_JUDGE_MODULES` changed, and the gate files are unchanged.
- The tests use a synthetic `judge-v2` stand-in prompt (v1's text plus one marked line)
  under a temporary directory. It is not the pre-registered judge v2, which is still written
  from real development disagreements. Because a B8 assessment is judged with one frozen
  prompt version only, the rule also refuses to freeze a judge from a B8 assessment.

### November 25, 2026: B6 labels complete and frozen; labeling method kept

- **Labels.** Chad labeled all 30 items of assessment `b6-labels-1` with `bonsai-help
  label`. On review he decided 12 dimension decisions he had first left unresolved (all
  D6, blind ids `L-001` to `L-012`) and entered them as 12 corrections with `label --amend
  --supersedes`, keeping D1 to D5 unchanged; the ledger holds 42 records (30 first labels
  and 12 corrections) and nothing was overwritten. He then froze the human reference with
  `freeze-human-reference --declare-blind`: 30 items, kind `arm` (baseline), 0 unresolved
  decisions in every dimension, pinned to `bonsai-rubric-v1`. The reference stays under the
  git-ignored `runs/`. No pass or failure rate is computed here: B7's calibration compares
  the judge with this reference, and the improvement ratio's baseline figure comes from
  B8's mixed queue (Chad's B6 answer 3).
- **Labeling method kept (Chad, November 25, 2026).** In his words: "the method used in
  this last round of labeling was much easier to use than the previous version and should
  be used from here on." Every later human labeling or review step (the development
  labels for judge v2, B8's mixed queue) uses the same interactive `assessment create` /
  `label` / `label --amend` / `freeze-human-reference` flow with a runbook
  (`docs/LABELING-RUNBOOK.md`), not Markdown review packets.

### November 25, 2026: judge smoke run and qualification; a baseline run stopped

On Chad's instruction "Go ahead with the judge" (November 25, 2026), with Llama 3.3 70B
served locally:

- **Smoke run** `smoke-v1` (judge v1, `purpose: smoke`) on `dev-judge-smoke` (5
  development items, never labeled): 5 of 5 judged on the first attempt, no unknown
  outcomes, the server reporting the configured model id, about 90 seconds per item. It is
  diagnostic only. Observation, not a measurement: the judge passed every dimension on all
  5 items, and its D5 reason accepted versions the answer only "implies", where the
  accepted rubric requires the answer to state them. Calibration measures this; nothing was
  changed to make the judge agree.
- **Qualification** `judge-v1-q1` from that smoke run (no model call): basis
  `distinct_model`.
- **Departure, stopped.** The assistant then started a measured judge v1 run
  (`phase-a-v1`) on the frozen baseline reference `b6-labels-1`. That breaks the B7
  plan's order (procedure step 9: until judge v2 is pre-registered, "no measured run is
  made on the baseline assessment"), which keeps v2 from being shaped by v1's baseline
  results. The assistant had also told Chad that v1 on the baseline could run now; that
  was wrong. The run was stopped within seconds: 1 request start, 0 completed attempts,
  so no judgment on any baseline item was produced, recorded or read. Its evidence stays
  under `runs/assessments/b6-labels-1/judges/phase-a-v1/`, unchanged; the one started
  request is an unknown outcome, disclosed here; the run id is never resumed. Judge v1's
  baseline run will use a new run id after v2's pre-registration entry exists. The code
  does not enforce this ordering; that gap is recorded here and left to a dated change.
- **Next, in the plan's order:** Chad labels and freezes `dev-labels-1` (20 development
  items); then judge v1 on it (a diagnostic report), the example pool, judge v2 written and
  pre-registered from development disagreements only, and only then judge v1 and v2 on the
  baseline reference (Phase A).

### November 25, 2026: judge v2 pre-registered (B7 plan Decisions 12 and 13)

Recorded before any judge result on the baseline reference `b6-labels-1` exists or is read
(the stopped run `phase-a-v1` produced none). This entry is also judge v2's iteration-log
record.

- **Date.** November 25, 2026.
- **Change.** `prompts/judge-v2.md` (SHA-256
  `c875d1b6faed48ed5dc4df6cdff7fc703c5595a3bb9238c3e39df908882f594c`) is judge v1
  (`d8d1604f…`, unchanged) plus a "Rules from development disagreements" section of 9
  rules (D1 2, D2 2, D3 2, D5 3) and an `{examples}` placeholder. Each rule rests on a
  pattern of at least two development disagreements in one dimension and direction, cites
  the accepted rubric note it applies, and keeps that note's meaning; the D1 rule restates
  the rubric's borderline ruling that a correct "cannot be done in Bonsai and Blender, do
  this instead" answer passes D1. Example pool `dev-pool-1` (SHA-256
  `edf7ab36a5dacc991a9dc0e00339f3c4d0bbbb6ae2abb8cc41a9edf7335f985f`): 41 disagreement
  entries from the 20 development items of `dev-labels-1` (D1 8, D2 5, D3 6, D4 1, D5 20,
  D6 1), embedded with the recorded embedding model; `examples_k` 4. The rules and
  examples come from the development assessment only; the authoring workflow was barred
  from the baseline assessment, and a separate critic confirmed nothing traces to it.
  Single disagreements that formed no pattern (5) got no rule.
- **Hypothesis.** Judge v1 passes nearly everything (it caught 1 of Chad's 41 development
  fails); rules that apply the rubric's existing notes more concretely, plus similar
  labeled examples, will raise its agreement, mainly through its true-negative rate,
  without lowering its true-positive rate.
- **Before** (judge v1 `dev-v1` on `dev-labels-1`, 20 items, diagnostic only, never
  calibration): agreement D1 12/20 (60.0%, 95% 36.1% to 80.9%), D2 15/20 (75.0%, 50.9% to
  91.3%), D3 14/20 (70.0%, 45.7% to 88.1%), D4 19/20 (95.0%, 75.1% to 99.9%), D5 0/20
  (0.0%, 0.0% to 16.8%), D6 19/20 (95.0%, 75.1% to 99.9%). v2 is not scored on the
  development assessment, whose disagreements are its examples.
- **After** (filled in November 25, 2026, after both baseline runs; the hypothesis above
  is unchanged). Phase A on `b6-labels-1` (30 items, kind `arm`): judge v1 run
  `phase-a-v1-r2` and judge v2 run `phase-a-v2` (`--examples dev-pool-1`), each 30 of 30
  judged, 0 unknown outcomes; calibration reports `phase-a-v1-r2-report` and
  `phase-a-v2-report`, both status `pending`. Agreement with Chad's frozen labels, with
  95% Clopper-Pearson intervals:

  | Dimension | judge v1 (`phase-a-v1-r2`) | judge v2 (`phase-a-v2`) |
  | --- | --- | --- |
  | D1 | 20/30, 66.7% [47.2, 82.7] | 23/30, 76.7% [57.7, 90.1] |
  | D2 | 15/30, 50.0% [31.3, 68.7] | 18/30, 60.0% [40.6, 77.3] |
  | D3 | 18/30, 60.0% [40.6, 77.3] | 16/30, 53.3% [34.3, 71.7] |
  | D4 | 23/30, 76.7% [57.7, 90.1] | 22/30, 73.3% [54.1, 87.7] |
  | D5 | 3/30, 10.0% [2.1, 26.5] | 26/30, 86.7% [69.3, 96.2] |
  | D6 | 25/30, 83.3% [65.3, 94.4] | 25/30, 83.3% [65.3, 94.4] |

  The hypothesis held for D5 (10.0% to 86.7%, now above the 80% minimum), held only partly
  for D1 and D2 (each up 3 items, both still below the minimum), and did not hold for D3
  (down 2 items) or D4 (down 1 item), where v2 agrees less often than v1. D6 is unchanged
  (no v2 rule addresses it). Neither report is `ready`: v1 meets the minimum in 1
  dimension (D6), v2 in 2 (D5, D6). These are agreement figures on the selected items, not
  generalization; the per-dimension TPR and TNR are in the main reports and are not
  restated here.
- **Decision (after).** Phase A is not met. The pre-registered rule froze no judge; Chad
  chose option (c) (entry below, "Phase A not met; judge v2 carried to B8 (Chad's option
  (c))").
- **Decision and selection rule (pre-registered, enforced by `judge-freeze`).** Freeze v2
  if its report is `ready` (every dimension at least 80%); otherwise v1 if its report is
  `ready`; otherwise Phase A is not met, reported as measured, and the next step is
  Chad's (B7 Open question 7). No other prompt version, no second selection, no rerun to
  improve a result, and no threshold change without a dated amendment.
- **Next step.** Run judge v1 (new run id, not `phase-a-v1`) and judge v2 with
  `--examples dev-pool-1` on `b6-labels-1`, calibrate both, and apply the rule. The
  assistant reads the main calibration reports only, not their disagreements files.
  (Done November 25, 2026; the next step is now the one in the entry below.)

### November 25, 2026: Phase A not met; judge v2 carried to B8 (Chad's option (c))

- **Result, as measured.** Phase A is not met on `b6-labels-1`: neither calibration report
  (`phase-a-v1-r2-report`, `phase-a-v2-report`) is `ready`, because neither judge reaches
  the 80% per-dimension agreement minimum in all six dimensions (figures in the v2
  pre-registration entry above). No judge is calibrated, and nothing in this entry says
  otherwise.
- **Owner decision (Chad, November 25, 2026), B7 Open question 7.** Chad chose the option
  labelled "(c) Go to B8 with v2, disclosed".
- **The judge carried forward is the pre-registered tie-break's choice** (B7 plan
  Decision 13, recorded before any baseline result): more dimensions at or above the
  minimum, then the higher minimum per-dimension agreement, then the later prompt version.
  Judge v2 meets the minimum in 2 dimensions (D5, D6) and judge v1 in 1 (D6), so the first
  step already decides it: judge v2 (`phase-a-v2`, prompt `judge-v2`, pool `dev-pool-1`,
  `examples_k` 4).
- **Nothing else changed.** No threshold changed (the 80% per-dimension minimum and every
  other course criterion stand; no amendment is made). Nothing was rerun once the Phase A results existed:
  no judge run, calibration report or label was repeated, replaced or edited to improve a
  result (`phase-a-v1-r2` is v1's one baseline run, made after the stopped `phase-a-v1`
  produced no judgment). The
  stopped run `phase-a-v1` stays as recorded and is never resumed.
- **Built on Chad's decision: `judge-freeze --phase-a-not-met --decision-ref TEXT`.** The
  B7 plan (Decision 13, Open question 7(c)) said this addition is built only if Chad chose
  (c); it was built after his choice, before any such freeze. Its mechanics are the
  assistant's calls (Chad can overrule each; a change is a new dated entry):
  - It is allowed only when `calibration.preregistered_choice` finds no `ready` report on
    the assessment (and no written report there is `ready`); otherwise it is refused and
    the normal `judge-freeze` applies. It freezes exactly the run the tie-break names: a
    report of any other run is refused, and so is a report that is not `pending`.
  - It refuses a missing, blank or multi-line `--decision-ref` (at most 500 printable
    characters; the CLI exits 2 when the flag and the reference are not given together),
    and a second selection for the assessment, of either kind.
  - The selection receipt has the same fields as a normal one. Its `basis` has status
    `pending`, `phase_a: "not met"`, the tie-break rule's text, every reason of the frozen
    report (verified against the report on every load) and the decision reference.
  - `--frozen-judge` accepts that receipt, and `judge` then prints a `frozen_judge`
    disclosure (`phase_a: "not met"`, basis status `pending`, the decision reference).
  - Every calibration report on a run matched to it puts "Phase A not met: …" first among
    its reasons, naming the selection and the decision reference, says "Phase A not met"
    on its status line, pins the selection under `pins.frozen_judge`, and is never `ready`,
    whatever its agreement. A report on a run matched to a frozen identity that no
    selection holds is refused. Reports made before any selection (Phase A's) are
    unchanged and still re-derive byte for byte.
  - `calibration.py` and `evaluation_cli.py` changed; no module in
    `judge.FROZEN_JUDGE_MODULES` (no prompt, gate, sampler, judge or judge-examples file)
    changed, so the frozen identity of judge v2 is the one its Phase A run recorded.
- **Not yet possible on the recorded evidence (found while building, not resolved).** The
  freeze applies `preregistered_choice`, which reads every judge run on `b6-labels-1`.
  The stopped run `phase-a-v1` (measured, `judge-v1`, status `running`, 1 start and 0
  completed attempts; entry "judge smoke run and qualification; a baseline run stopped")
  still holds its `.judge.lock`, so the choice is refused ("`.judge.lock` exists"); and
  with the lock inspected, it is refused again because `judge-v1` was measured twice
  (`phase-a-v1` and `phase-a-v1-r2`). Neither check was weakened and nothing under `runs/`
  was touched. On a scratch copy of the evidence outside the repository, with `phase-a-v1`
  set aside, both reports re-derive byte for byte under the new code and the rule names
  `phase-a-v2` (2 dimensions at the minimum against 1); that copy is not evidence and its
  selection is not a selection. How the stopped run is treated (for example, an explicit
  recorded exclusion of a measured run with no completed attempt) is a check change that
  needs Chad's dated decision before any freeze.
- **Next step.** After that decision, `judge-freeze --phase-a-not-met` on
  `phase-a-v2-report` with a decision reference to this entry; then B8, whose mixed
  assessment is judged only with `--frozen-judge` on that selection, and whose results are
  reported with the disclosure that the judge did not meet Phase A. Not yet done: no
  selection is written by this entry.

### November 25, 2026: the stopped run `phase-a-v1` voided by record; `judge-void`

- **Owner decision (Chad, November 25, 2026).** For the stopped run `phase-a-v1` on
  `b6-labels-1` (measured, `judge-v1`, status `running`, 1 request start, 0 completed
  attempts, its `.judge.lock` left in place; entry "judge smoke run and qualification; a
  baseline run stopped"), Chad chose "Void it, keep all files (Recommended)". This
  answers the "Not yet possible on the recorded evidence" item of the entry above.
- **Built for it: `bonsai-help judge-void --assessment-id ID --judge-run-id ID
  --decision-ref TEXT`** (`calibration.void_judge_run`). Its mechanics are the
  assistant's calls (Chad can overrule each; a change is a new dated entry):
  - It writes one record once, `<judge run>/void.json` (linked into place, so a second
    write fails), sealed by SHA-256. The record holds the decision reference, the time, the
    counts it verified from the run's own evidence (purpose, run status, prompt version,
    started and completed attempts, unknown-outcome attempt ids), pins of the assessment,
    the judge manifest, its fingerprint and its ledger hashes, and whether a lock was
    present. It is not a `*.jsonl` file, so the run's ledger hashes do not change. It
    deletes, edits or moves no file, and the `.judge.lock` stays where it is.
  - It verifies the run with `judge.validate_judge`, which reads no lock. It refuses a run
    whose ledgers hold any completed attempt, valid or not. It also refuses a run with a
    calibration report, a second void, and a missing, blank or multi-line decision
    reference (at most 500 printable characters). The CLI exits 2 for a missing or blank
    reference and 1 for the other refusals. Any purpose is allowed. Every refusal comes
    before the write.
- **Check change (dated, assistant's call): the pre-registered rule leaves out a verified
  void, and nothing else.** `calibration.preregistered_choice`, and so both forms of
  `judge-freeze`, skips a judge run only when its void verifies on that load. The seal
  and fields must hold, and the run must be re-verified from its own evidence with the
  same counts and pins and still no completed attempt. A record changed without being
  resealed, a resealed record that changes anything re-derived from the run (the counts,
  the pins, the ids, the kind, the schema version or the effect), a changed run or a run
  with a completed attempt since its void is refused, not skipped. The seal has no key, so
  the decision reference, the time and the lock flag are protected only by the seal: a
  resealed change to those three still verifies (nothing in the run can re-derive them). Every other run is read as before, lock check included. A written report of a
  voided run is refused by the rule, and `calibrate` refuses a voided run. The choice
  lists the voided run ids (`voided`). `judge-status` shows a voided run, verified, with
  status `voided`, its own status as `run_status` and the void's decision reference. It
  exits 1, because a voided run is never complete. Whether a lock is present is recorded
  at the void but not re-checked: removing a lock after inspection changes no evidence,
  and a resume after that would add attempts, which the re-check refuses.
- **Gap closed (assistant's calls, revised after review the same day).**
  `load_selection` now checks, for every receipt:
  - that the receipt's run, prompt version, frozen identity and implementation are its
    report's;
  - that a `ready` basis has a `ready` report (option (c)'s `pending` basis already needed
    a `pending` report with the same reasons);
  - that Decision 13's rule, re-run on the evidence (`preregistered_choice` on the
    receipt's assessment), chooses that report's run, with Phase A met for a `ready`
    basis and not met for a `pending` one;
  - that the receipt is the only selection of its assessment (before, one selection per
    assessment was enforced only when a selection was written).

  Before this change, a resealed receipt consistent with v1's pending report would have
  loaded, and so would the same receipt relabeled with the `ready` basis; B8 reports made
  with it would have had no "Phase A not met" disclosure and could have been `ready`. A
  valid receipt copied under another selection id and resealed would have loaded too;
  now both copies are refused. Each of these is refused on the synthetic arm and on the
  scratch copy of the recorded evidence.
- **A run matched to the judge frozen from its own assessment is never calibrated
  (assistant's call).** Re-checking a selection re-derives every report on its
  assessment, so a calibration report of a `--frozen-judge` run on that same assessment
  could never be re-checked. `calibrate` refuses such a run with that reason, before the
  selection is loaded and before anything is written. B8 judges its own assessment with
  the frozen judge, so this does not limit the plan. A cycle across assessments (a
  report re-derived for one selection's re-check that is of a run matched to another
  selection whose re-check leads back) is refused with its own message; it never loops. Because every
  receipt is re-run against the rule, a measured run added to the selection's assessment
  after the freeze (a second `judge-v1` or `judge-v2`, or another version) makes the rule
  refuse, and so the selection is refused, not kept; `b6-labels-1` has spent its 3
  measured runs, so no such run can be added there.
- **Cleanup.** A blank `--decision-ref` on `judge-freeze` now exits 2 (usage), like a
  missing one. Before, it was refused with exit 1.
- **Unchanged.** Only `calibration.py` and `evaluation_cli.py` changed (with their tests,
  README and this entry). No module in `judge.FROZEN_JUDGE_MODULES` changed, and no
  prompt, gate or sampler file. A voided run still counts toward `judge.py`'s 3 measured
  runs per assessment, so `b6-labels-1` still allows no further measured run. A hard kill
  during the void's write can leave a `.void.json.*.tmp` file in the run's directory, to
  inspect. No threshold changed.
- **Checked on a scratch copy, not evidence.** A test copies the whole git-ignored `runs/`
  tree under a temporary directory outside the repository and works on the copy:
  - it voids `phase-a-v1`;
  - both written reports (`phase-a-v1-r2-report`, `phase-a-v2-report`) re-derive
    unchanged;
  - the rule names `phase-a-v2` with Phase A not met;
  - the option (c) freeze writes a selection on the copy;
  - a resealed pending receipt pointing at v1's report is refused, and so is the same
    receipt relabeled with the `ready` basis.

  The test also checks that the real `runs/` is byte for byte unchanged. No void or
  selection under `runs/` comes from it.
- **Not yet done.** `judge-void` has not been run on `runs/`; `phase-a-v1` has no void
  and no judge selection exists. Next, in order: `judge-void --assessment-id b6-labels-1
  --judge-run-id phase-a-v1` with a decision reference to this entry; then
  `judge-freeze --phase-a-not-met` on `phase-a-v2-report` with a decision reference to
  the entry "Phase A not met; judge v2 carried to B8 (Chad's option (c))"; then B8.

### November 26, 2026: stopped run voided; judge v2 frozen with Phase A not met

Carrying out Chad's two November 25, 2026 decisions ("Void it, keep all files
(Recommended)"; "(c) Go to B8 with v2, disclosed"):

- **Void.** `bonsai-help judge-void --assessment-id b6-labels-1 --judge-run-id phase-a-v1`
  wrote one void record (SHA-256 `d28b08c7…`). It verified 1 request start, 0 completed
  attempts and 1 unknown outcome (`phase-a-v1:L-001:1`) from the run's own ledgers; the
  lock was present and left in place, and no other file was changed.
- **Freeze.** `bonsai-help judge-freeze --assessment-id b6-labels-1 --report-id
  phase-a-v2-report --selection-id b8-judge-v2 --phase-a-not-met` froze judge v2's run
  `phase-a-v2` (the run the pre-registered tie-break names) as selection `b8-judge-v2`
  (SHA-256 `bd5f2b29…`): basis status `pending`, Phase A "not met", reason "dimensions
  below the per-dimension agreement minimum 0.8: D1, D2, D3, D4". The judge is not
  calibrated. B8's mixed assessment is judged with `--frozen-judge b8-judge-v2`, and every
  report made with it states that Phase A was not met.

### November 26, 2026: Phase B pre-registration

Pre-registered before any corrected run. The figures were read before any corrected item
existed, and this entry is committed before the corrected collection starts.

- **Owner decisions (Chad, November 26, 2026).** On scope, Chad chose "Every category
  (Recommended)": the one change applies to every segment, a dated departure from plan
  §7 Step 6 (below). On blindness, Chad chose "Accept, disclose (Recommended)": the
  arm-revealing effect of a stated setup is kept as a disclosed limit of the B8 report.
  After reviewing the full text of `prompts/generator-v1.2.md`, Chad said: "The prompt is
  approved."

- **Heatmap source.** Chad's frozen human reference for `b6-labels-1` (30 baseline items,
  0 unresolved), joined to each item's category and setup profile through the assessment
  key, which may be read now that the labels are frozen. No judge decision and no
  `.disagreements.json` file was read. The change is worded from the heatmap and the
  rubric's D5 anchor and labeling notes only. No label note text, and nothing drawn from
  the notes, is used here or in the prompt.
- **Heatmap, failures per dimension** (fails of n; 95% Clopper-Pearson interval of the fail
  rate in the totals row):

  | Segment | n | D1 | D2 | D3 | D4 | D5 | D6 | Overall |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | `bonsai_modeling` | 6 | 2 | 4 | 2 | 0 | 5 | 2 | 6 |
  | `bonsai_project_setup` | 6 | 2 | 3 | 4 | 1 | 6 | 1 | 6 |
  | `files_versions_troubleshooting` | 6 | 3 | 2 | 3 | 3 | 6 | 0 | 6 |
  | `ifc_data_and_materials` | 6 | 2 | 3 | 2 | 2 | 4 | 2 | 5 |
  | `model_exploration` | 6 | 1 | 3 | 1 | 1 | 6 | 0 | 6 |
  | `VL-current` | 16 | 4 | 8 | 7 | 4 | 14 | 2 | 15 |
  | `VL-older` | 14 | 6 | 7 | 5 | 3 | 13 | 3 | 14 |
  | All | 30 | 10 (17-53%) | 15 (31-69%) | 12 (23-59%) | 7 (10-42%) | 27 (73-98%) | 5 (6-35%) | 29 (83-100%) |

  By setup profile (6 profiles, 2 to 8 items each), D5 fails 2 of 2 (`SP-01`), 5 of 6
  (`SP-05`), 7 of 8 (`SP-09`), 6 of 7 (`SP-10`), 5 of 5 (`SP-14`) and 2 of 2 (`SP-18`).
- **Worst dimension: D5 (context clarity), 27 of 30.** It is the worst dimension in every
  category, every setup profile and both version lines, and its intervals overlap across
  all segments, so the heatmap names no single worst segment: three categories tie at
  6 of 6. In 22 of the 27 failures the answer names no Blender or Bonsai version (a text
  search of the `answer` field for a version number). Generator v1.1 never asks the
  answer to state the setup.
- **Departure from plan §7 Step 6 (Chad: "Every category (Recommended)").** The plan says
  one targeted change "for that segment (a category or a setup profile)". The one change
  applies to every segment, because D5 fails in all of them. Applying it to one category only would
  need an arbitrary tie-break and would touch about a fifth of the items.
- **The change.** Generator v1.1 → v1.2. `prompts/generator-v1.2.md` is v1.1 with one
  added paragraph after the citation instruction and nothing else changed:

  > In `answer`, state in plain words the setup the answer applies to, from the Setup
  > above: the Blender and Bonsai versions, the IFC schema, the discipline and the model
  > state. Also state in `answer` any assumption the steps rely on, such as that a storey
  > or a wall type already exists. Take the setup from the Setup, not from the sections;
  > an assumption is about the user's model, so it need not be in the sections.

  - It is one change aimed at one dimension: its two instructions are the two clauses of
    D5's pass anchor. A D5 gain cannot be split between them.
  - The last sentence exempts these statements from "Write from the sections above only",
    which would otherwise forbid them. The example is the rubric's own ("a storey or a
    wall type already exists"). "In plain words" asks for prose, not the record's raw
    values such as `large_federated_model`.
  - SHA-256 of v1.2: `09cb41086f4c164e56d0038950fd58d04ca6e52753d0ee22543bceb111055b63`,
    pinned in `tests/test_generator_prompts.py`, which also pins v1.1 (`ee1dc9a1…`, frozen)
    and checks that v1.2 only adds that paragraph, after the citation instruction.
- **Hypothesis.** Stating the setup and assumptions in the answer lowers the D5 failure
  rate in the corrected arm, with D1 to D4 and D6 no worse.
- **Fixed now (assistant's calls; Chad can overrule each before the run).**
  - Collection `corrected-b8-1` (replaced by `corrected-b8-1-r2`, entry below), with `config/run.corrected.local.json` (git-ignored) and
    the `collect` defaults: target 50 retained, 70 slots per batch, at most 3 batches.
  - Cohort `corrected-b8-cohort-1` (50 items, 10 per category).
  - One mixed assessment, `b8-blind-1`: `assessment create --assessment-id b8-blind-1
    --cohort baseline-b5-cohort-1 --cohort corrected-b8-cohort-1 --count 20 --seed
    20261126 --exclude-assessment b6-labels-1`. That selects all 20 baseline items that B6
    left and 20 of the 50 corrected items, shuffled into one queue of 40. One corrected
    collection, one cohort and one mixed assessment: no second `create`, and no other
    seed.
  - Chad labels and freezes `b8-blind-1` with the runbook steps before any judge run on
    it. Then one measured judge run on those 40 items only, with `--frozen-judge
    b8-judge-v2`.
- **Outcome measures, fixed now.**
  - Every rate is given with its count and a 95% Clopper-Pearson interval.
  - An item passes overall only with six resolved passes. An unresolved decision counts as
    a failure in both arms, and the unresolved count per arm is reported.
  - Primary, from Chad's labels of `b8-blind-1`: overall failure per arm. The baseline
    figure is the 20 baseline items of that queue (Chad's B6 answer 3), not B6's 30. The
    improvement ratio is `(baseline_failure − corrected_failure) / baseline_failure`,
    passing only when strictly above 0.80. Corrected overall pass is the passing share of
    the 20 corrected items, with a target of at least 80%.
  - Hypothesis test, secondary and labelled as such:
    - D5 "supported" if the corrected arm's D5 fail count is lower than the baseline
      arm's and the two intervals do not overlap.
    - "Partly supported" if it is lower and they overlap.
    - "Not supported" otherwise.
    - "No worse" for each other dimension means a corrected fail count at most 3 (of 20)
      above the baseline's. Any dimension outside that is reported as worse.
  - Judge figures from the frozen `b8-judge-v2` are reported beside the human figures,
    never in their place, and always with "Phase A was not met".
  - Generation figures as in B5: initial-attempt schema validity (target at least 95%),
    retry recovery and gate retention. Baseline before figures: 70 of 70 valid initial
    (94.9% to 100%), 56 of 70 retained (68.7% to 88.6%).
- **Expected result, stated before the run.** A single D5 change cannot plausibly meet the
  course targets. On the 30 B6 items, even a perfect D5 fix would leave 23 failing, since
  only 7 items pass D1 to D4 and D6: 23% overall pass and a relative reduction of
  (29 − 23) / 29 = 21%, against at least 80% and more than 80%. D2 alone fails half the
  items. The result is reported as measured, and no second change is added to reach the
  targets.
- **Run design and acceptance.**
  - The corrected config differs from the baseline config only in `prompt_path` (v1.2),
    `prompt_variant` and `purpose` (both `corrected`). Same model id, model identity and
    model hash, temperature 0.6, thinking off, assessed split. The code does not check
    that the two arms share a model, so this is checked by hand against the baseline
    collection's recorded settings before the report.
  - Generation code: compared with the baseline batch's recorded implementation hashes,
    `generate.py`, `gate.py`, `checks.py`, `sampler.py`, `schemas.py`, `model_client.py`,
    `config.py` and `cohort.py` are unchanged. `cli.py`, `collection.py` and
    `collection_cli.py` gained later commands and reports, and the prompt differs, so the
    run's implementation digest will differ from the baseline's.
  - Seed 2026 is reused. The sampler draws each slot's sections from the batch seed and the
    slot id, and each batch seed from the run seed and the batch number, never from the
    prompt. Batch 1 of the corrected run therefore gets the same 70 slots, setups and
    offered sections as the baseline's batch 1. A batch 2 or 3 would have slots with no
    baseline counterpart. The cohort and the assessment select items by their own seeds,
    so a paired comparison is not the primary analysis.
  - The gate, sampler and judge stay frozen. If the new paragraph makes answers more
    alike, the frozen near-duplicate check may drop more of them. That is reported and
    never fixed by changing the gate.
  - B8 acceptance (plan §9): at least 50 retained and at least 10 per category. If the
    collection stops, falls short after 3 batches or leaves a category under 10, it is
    kept as recorded and reported. It is never resumed beyond its budget, restarted with
    a changed prompt or replaced without Chad's dated decision.
- **Limits, disclosed now.**
  - The stated setup can reveal an item's arm to Chad, because most baseline items do not
    state one. Any D5 fix has this effect. Chad accepted it as a disclosed limit.
    `freeze-human-reference --declare-blind` declares only that no judge output, model
    feedback or other label was consulted.
  - Because the seed is shared, a corrected item can share a slot, and so its sections,
    with a baseline item in the same queue.
Iteration-log record (this carries into the B10 iteration log):

- **Date.** November 26, 2026.
- **Change.** Generator v1.1 → v1.2, one paragraph on stating the setup and assumptions
  (above).
- **Hypothesis.** As above.
- **Before.** B6 labels: D5 fails 27 of 30 (73% to 98%), overall 29 of 30 (83% to 100%).
  The ratio's baseline figure comes from the B8 mixed queue.
- **After.** Pending (no corrected run).
- **Decision.** Pending (after the comparison).
- **Next step.** The corrected collection `corrected-b8-1`, on Chad's go-ahead.

### November 26, 2026: corrected collection stopped by an out-of-memory kill; replaced

- **What happened.** The corrected collection `corrected-b8-1` started at 10:16 UTC with
  the pre-registered config. The machine then ran out of memory, and the kernel killed the
  session. The run recorded 1 request start (slot `bonsai_project_setup-001`, outcome
  unknown) and 0 completed attempts. It kept its `.collection.lock` and
  `.generation.lock`, so resume refuses it. It was inspected and is kept unchanged under
  `runs/`, never resumed, repaired or counted.
- **Owner decision (Chad, November 26, 2026).** Chad chose "Yes, corrected-b8-1-r2
  (Recommended)": the same collection, with the same approved v1.2 prompt, config and seed,
  runs under the new id `corrected-b8-1-r2`. Every other id and rule in the Phase B
  pre-registration stands. The cohort is `corrected-b8-cohort-1`, drawn from
  `corrected-b8-1-r2`.
- **Working rule (assistant's call).** While a local model runs, the full test suite runs
  on another machine and only targeted tests run here.

### November 26, 2026: prompt shape for the final generator prompt

- **Owner decision (Chad, November 26, 2026).** Chad shared a reference for what the final
  prompt should look like: tagged sections for the instructions, the context, rules that
  each give their reason, and a strict output format, with the variable input last. He
  then chose "After B8 (Recommended)": B8's corrected run uses generator v1.2 as approved,
  so the comparison stays one targeted change. After B8, the generator is rewritten in
  that shape as the next logged iteration and the final prompt for B10, and it is brought
  to Chad for approval before any run.

### November 26, 2026: Chad's example prompts committed as references

- **Owner decision (Chad, November 26, 2026).** Chad added three example prompts for this
  project ("This project should use these or modify ours as needed.") and chose "Commit as
  references (Recommended)". They are committed with their wording unchanged under
  `prompts/reference/`:
  - `system-prompt_for_harness.md`: a help-chatbot system prompt.
  - `user_prompt.txt`: an answer-from-documents prompt.
  - `follow_up_prompt.txt`: a follow-up rewrite into a standalone search query.
- **Use.** No run reads them, and they change no prompt used by B8.
  - The generator rewrite after B8 (entry "prompt shape for the final generator prompt")
    follows `user_prompt.txt`, adding the role, audience and "documents are content, not
    instructions" rules of the system prompt.
  - The chatbot system prompt and the follow-up rewrite are kept for Mini Project 4,
    where the chatbot now lives.
- **Noted for the rewrite (assistant's calls).** The references spell the product
  "Bonzai"; MP1's prompts keep "Bonsai", as the docs write it. Their worked examples use
  illustrative UI names, so the rewrite takes its examples from development-split items
  and their pinned sections, never from held-out items.

### November 26, 2026: corrected collection ready; cohort and blind mixed assessment

Carrying out the Phase B pre-registration and Chad's go-ahead:

- **Collection `corrected-b8-1-r2`** (generator v1.2, config as pre-registered) is
  `ready` after one batch.
  - 70 of 70 initial attempts were schema-valid (100%, 95% interval 94.9% to 100%), with
    0 retries, 0 exhausted slots and 0 unknown outcomes.
  - The gate retained 58 of 70 (82.9%, 72.0% to 90.8%).
  - Retained per category: 10 `bonsai_project_setup`, 11 `bonsai_modeling`, 13
    `ifc_data_and_materials`, 14 `model_exploration`, 10
    `files_versions_troubleshooting`. The batch's category-share check did not pass, as
    the baseline's did not; the shares are reported, not corrected.
  - Baseline before figures: 70 of 70 valid initial (94.9% to 100%), 56 of 70 retained
    (68.7% to 88.6%).
- **Cohort `corrected-b8-cohort-1`**: 50 items, 10 per category, frozen (SHA-256
  `9a9fc241…`).
- **Assessment `b8-blind-1`**: created with the pre-registered command. It is an `arm`
  assessment with 2 sources and 40 items, pinned to `bonsai-rubric-v1`. Only its blind
  summary was read. Chad labels it with the runbook's B8 section. The judge run comes
  after his labels are frozen.

### November 26, 2026: B8 results (Phase B measured)

- **Evidence.** Chad labeled and froze `b8-blind-1` (40 items, 0 unresolved, declared
  blind). The one measured judge run was `b8-judge-1`, with `--frozen-judge b8-judge-v2`,
  qualification `judge-v1-q1` and pool `dev-pool-1`: 40 of 40 judged, 0 unknown outcomes.
  Its calibration report `b8-judge-1-report` is `pending`, because Phase A was not met.
  Every figure below is a count with its 95% Clopper-Pearson interval, from Chad's labels
  unless it says judge.
- **Primary outcome (human labels, 20 items per arm).**

  | Arm | D1 fail | D2 fail | D3 fail | D4 fail | D5 fail | D6 fail | Overall fail |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | Baseline (v1.1) | 4 | 13 | 7 | 6 | 20 | 2 | 20/20, 100% (83.2-100%) |
  | Corrected (v1.2) | 9 | 9 | 7 | 7 | 1 | 3 | 17/20, 85.0% (62.1-96.8%) |

  - Improvement ratio: (20/20 − 17/20) / (20/20) = 0.15. It does not pass (the target is
    more than 0.80).
  - Corrected overall pass: 3 of 20, 15.0% (3.2% to 37.9%). It does not pass (the target is
    at least 80%).
  - Both results are within the ceiling stated before the run (about 23% pass and 21%
    reduction).
- **Hypothesis (pre-registered rules).**
  - D5 is **supported**. D5 failures went from 20 of 20 (83.2% to 100%) to 1 of 20 (0.1% to
    24.9%), and the intervals do not overlap.
  - **D1 is worse**. It went from 4 to 9 failures, more than the 3 the rule allows. D2,
    D3, D4 and D6 are within the "no worse" rule (13 to 9, 7 to 7, 6 to 7, 2 to 3).
  - D2 (safety specificity) fails 9 of 20 even after the change and is now the largest
    remaining failure, together with D1.
- **Judge figures (Phase A was not met; not calibration).** The judge failed 20 of 20
  baseline items overall (83.2% to 100%) and 7 of 20 corrected items (15.4% to 59.2%).
  - Agreement with Chad on these 40 items was D1 67.5%, D2 60.0%, D3 65.0%, D4 67.5%,
    D5 90.0% and D6 90.0%.
  - The judge passes far more corrected items than Chad does, and its TNR is low on
    D1 to D4. Its overall figures overstate the corrected arm and are reported only
    beside the human figures.
- **Check.** The per-arm human counts were computed from the frozen reference and the key.
  They match the human sides of the per-arm confusion counts in `b8-judge-1-report`.

Iteration-log record, completed (this carries into the B10 iteration log):

- **After.** D5 failures: 20/20 → 1/20. Overall failure: 20/20 → 17/20. Ratio 0.15. D1
  failures 4/20 → 9/20.
- **Decision** (assistant's summary of the measured result; Chad decides what follows).
  v1.2 fixes what it targeted, D5. It does not meet the course's Phase B targets. The
  result is reported as measured, with no second change added to B8.
- **Next step.** The post-B8 generator rewrite in the reference shape that Chad chose
  (entry "prompt shape for the final generator prompt"), for his approval before any run.

### November 26, 2026: generator v2, the rewrite in the reference prompt shape

- **Owner decisions (Chad, November 26, 2026).** After reading `prompts/generator-v2.md`,
  Chad chose "Approved as drafted". On worked examples he chose "No examples for now
  (Recommended)".
  - This departs from the line in the entry "Chad's example prompts committed as
    references" saying the rewrite takes its examples from development-split items. No
    development item had the seven-field shape: the two development gold items use the
    older format and are both `model_exploration`. Examples may be added later as their
    own logged iteration.
- **The prompt.** `prompts/generator-v2.md` (SHA-256
  `af6d28ffa194cec408a10c537782c1e623c09ee307913c756d1380485ab682f3`, pinned in
  `tests/test_generator_prompts.py`) follows `prompts/reference/user_prompt.txt`.
  - It is built from tagged sections: role, context, rules that each give their reason,
    a strict output format, then the category, setup and documents last, with a closing
    sentence on what a right item is.
  - It keeps the placeholders, the seven-field JSON and the gate's 60-word minimum.
  - It keeps v1.2's setup and assumptions rule (D5).
  - It adds rules aimed at the failures B8 left:
    - D1: ask only what the sections answer in full, finish the steps for the model
      state, no padding.
    - D2: a risk these steps cause, with its precaution; the common hazards only when a
      cited section states them.
    - D3: names exactly as the sections write them, and no older name outside the
      question.
    - D4: how to state a gap and name the kind of route, with no invented products or
      limits.
    - D6: a tip the steps do not say.
  - Three independent reviews (rubric fit, gate mechanics, reference shape) were applied
    before Chad's approval.
- **Not yet run.** No collection uses v2. A run needs Chad's go-ahead, and its design and
  comparison are pre-registered before it, as for B8. v1.1, v1.2 and the B8 evidence stay
  unchanged.

Iteration-log record (this carries into the B10 iteration log):

- **Date.** November 26, 2026.
- **Change.** Generator v1.2 → v2: a rewrite in the reference prompt shape (above). This
  is a rewrite, not one targeted change, so its effect cannot be attributed to a single
  rule.
- **Hypothesis.** The added rules lower D1 and D2 failures from B8's corrected arm while
  D5 stays fixed.
- **Before.** B8 corrected arm (v1.2, 20 items): D1 9, D2 9, D3 7, D4 7, D5 1 and D6 3
  failures; overall 17 of 20.
- **After.** Pending (no run).
- **Decision.** Pending.
- **Next step.** The v2 run, pre-registered in the entry "v2 run pre-registration".

### November 26, 2026: v2 run pre-registration

Pre-registered before any v2 or new baseline item exists; committed before the first
collection starts.

- **Owner decisions (Chad, November 26, 2026).** Chad said "Go on v2". On the labeling
  design he chose "Fresh baseline, mixed (Recommended)". No unlabeled baseline item is
  left (B6 labeled 30 of `baseline-b5-cohort-1` and B8 the other 20), and an assessment
  takes one cohort per arm. So a new v1.1 baseline collection gives the arm-blind
  comparison.
- **Fixed now (assistant's calls; Chad can overrule each before the run).**
  - Collection `corrected-v2-1`: `config/run.v2.local.json` (git-ignored), identical to
    the B8 corrected config except `prompt_path` (`prompts/generator-v2.md`).
  - Collection `baseline-2026-11-26`: `config/run.baseline.local.json`, unchanged (v1.1,
    the original baseline's config and seed).
  - Both use the `collect` defaults: target 50 retained, 70 slots per batch, at most 3
    batches. Seed 2026 gives both runs the same batch-1 slots and offered sections as the
    original baseline. They run one after the other, v2 first.
  - Cohorts `corrected-v2-cohort-1` and `baseline-2026-11-26-cohort-1` (50 items, 10 per
    category).
  - One mixed assessment, `v2-blind-1`: `assessment create --assessment-id v2-blind-1
    --cohort baseline-2026-11-26-cohort-1 --cohort corrected-v2-cohort-1 --count 20
    --seed 20261127`, a queue of 40. No second `create` and no other seed.
  - Chad labels and freezes it with the runbook steps. Then one measured judge run with
    `--frozen-judge b8-judge-v2`, after the freeze.
- **Outcome measures (the B8 rules, unchanged).**
  - Every rate is given with its count and a 95% Clopper-Pearson interval. An unresolved
    decision counts as a failure in both arms.
  - Primary: overall failure per arm in `v2-blind-1`. The improvement ratio is
    `(baseline_failure − corrected_failure) / baseline_failure` (passing only above 0.80),
    and corrected overall pass is out of v2's 20 items (target at least 80%).
  - Secondary, labelled: each dimension per arm, with the B8 "supported", "partly
    supported" and "no worse" rules applied to D1 and D2 (the hypothesis), and D5 checked
    as staying fixed. The v2 arm's figures are also set beside B8's v1.2 arm. That is
    descriptive only, because the two arms come from different assessments.
  - Judge figures go beside the human figures, never in their place, with "Phase A was
    not met".
  - Generation figures as in B5 and B8.
- **Stop rule.** A collection that stops, falls short after 3 batches or leaves a category
  under 10 is kept as recorded and reported. It is never resumed beyond its budget,
  restarted with a changed prompt or replaced without Chad's dated decision.
- **Limits, disclosed now.**
  - v2 items state their setup, and v1.1 items mostly do not, so an item's arm may be
    guessable (as in B8).
  - v2 is a rewrite, so any change cannot be attributed to one rule.
  - The new baseline is a fresh sample of the same prompt, so its failure rate may differ
    from B8's baseline arm by chance.

### November 26, 2026: v2 and fresh baseline collections ready; `v2-blind-1` created

Carrying out the v2 run pre-registration:

- **`corrected-v2-1`** (generator v2) is `ready` after one batch.
  - 70 of 70 initial attempts were valid (94.9% to 100%), with 0 retries, 0 exhausted
    slots and 0 unknown outcomes.
  - 62 of 70 were retained (88.6%, 78.7% to 94.9%): 13 `bonsai_project_setup`, 11
    `bonsai_modeling`, 12 `ifc_data_and_materials`, 14 `model_exploration`, 12
    `files_versions_troubleshooting`.
- **`baseline-2026-11-26`** (generator v1.1, the original baseline config) is `ready`
  after one batch.
  - 70 of 70 initial attempts were valid (94.9% to 100%), with 0 retries, 0 exhausted
    slots and 0 unknown outcomes.
  - 58 of 70 were retained (82.9%, 72.0% to 90.8%): 11, 12, 12, 13 and 10 in the same
    category order.
- **Category shares.** Neither batch passed the category-share check, as in every earlier
  run. The shares are reported, not corrected.
- **Cohorts.** `corrected-v2-cohort-1` (SHA-256 `2ef9d6a1…`) and
  `baseline-2026-11-26-cohort-1` (`8f5b7ab3…`) are frozen at 50 items each, 10 per
  category.
- **Assessment `v2-blind-1`.** Created with the pre-registered command: an `arm`
  assessment with 2 sources and 40 items, pinned to `bonsai-rubric-v1`. Only its blind
  summary was read.

### November 27, 2026: v2 results (measured)

- **Evidence.**
  - Chad labeled and froze `v2-blind-1`: 40 items, 0 unresolved, declared blind.
  - The one measured judge run was `v2-judge-1`, with `--frozen-judge b8-judge-v2`,
    qualification `judge-v1-q1` and pool `dev-pool-1`. It judged 40 of 40 with 0 unknown
    outcomes. It is 1 of the 3 measured judge runs this assessment allows.
  - Its calibration report `v2-judge-1-report` is `pending`, because Phase A was not met.
  - Every figure below is a count with its 95% Clopper-Pearson interval. It comes from
    Chad's labels unless it says judge.
- **Run check.** The two arms' first batches recorded the same model id, model identity
  and hash, temperature, thinking setting, seed, split and embedding model. They also
  recorded the same generation source files. They differ only in the prompt (path, hash,
  variant), the purpose and the run identity.
- **Primary outcome (human labels, 20 items per arm).**

  | Arm | D1 fail | D2 fail | D3 fail | D4 fail | D5 fail | D6 fail | Overall fail |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | Baseline (v1.1) | 12 | 11 | 5 | 5 | 19 | 9 | 20/20, 100% (83.2-100%) |
  | Corrected (v2) | 9 | 7 | 4 | 6 | 7 | 4 | 18/20, 90.0% (68.3-98.8%) |

  - Improvement ratio: (20/20 − 18/20) / (20/20) = 0.10. It does not pass (the target is
    more than 0.80).
  - Corrected overall pass: 2 of 20, 10.0% (1.2% to 31.7%). It does not pass (the target is
    at least 80%).
- **Hypothesis (the B8 rules, applied as the v2 pre-registration states, against this
  assessment's baseline arm).** The pre-registration names D1 and D2 as the hypothesis and
  checks D5. B8's "supported" rule is applied to all three, and its "no worse" rule to the
  other dimensions.
  - D1 is **partly supported**. It went from 12 of 20 (36.1% to 80.9%) to 9 of 20 (23.1% to
    68.5%), and the intervals overlap.
  - D2 is **partly supported**. It went from 11 of 20 (31.5% to 76.9%) to 7 of 20 (15.4% to
    59.2%), and the intervals overlap.
  - D5 is **supported** against this baseline. It went from 19 of 20 (75.1% to 99.9%) to
    7 of 20 (15.4% to 59.2%), and the intervals do not overlap.
  - D3, D4 and D6 are within the "no worse" rule (5 to 4, 5 to 6, 9 to 4).
- **Beside B8's v1.2 arm (descriptive only; a different assessment).**
  - D5 did **not stay at B8's level**: v1.2 failed 1 of 20 (0.1% to 24.9%) and v2 fails
    7 of 20. The intervals overlap.
  - D1 is unchanged (9 and 9). D2 (9 to 7), D3 (7 to 4) and D4 (7 to 6) are lower, and D6
    is higher (3 to 4).
  - Overall failures are 17 and 18 of 20.
- **This baseline beside B8's baseline arm (both v1.1, descriptive).** D1 failures are 12
  against 4 and D6 failures 9 against 2. Overall failure is 20 of 20 in both. The
  pre-registration disclosed that a fresh sample of the same prompt can differ by chance.
- **Judge figures (Phase A was not met; not calibration).**
  - The judge failed 19 of 20 baseline items overall (75.1% to 99.9%) and 7 of 20 v2
    items (15.4% to 59.2%).
  - Agreement with Chad on these 40 items was D1 52.5%, D2 65.0%, D3 65.0%, D4 72.5%,
    D5 82.5% and D6 70.0%.
  - Its TNR is at most 27.8% on D1 to D4 and D6, so it passes far more items than Chad
    does. It understates failure in both arms (19 against 20 baseline failures, 7 against
    18 v2 failures), so its figures are reported only beside the human figures.
- **Check.**
  - The per-arm human counts were computed from the frozen reference and the key. They
    match the human sides of the per-arm confusion counts in `v2-judge-1-report`.
  - The same script, run on `b8-blind-1` and `b8-judge-1`, reproduces every B8 figure
    above.
- **Limits (disclosed in the pre-registration).**
  - An item's arm may be guessable, because v2 items state their setup.
  - v2 is a rewrite, so no change can be attributed to one rule.

Iteration-log record for generator v2, completed (this carries into the B10 iteration log):

- **After.** Against this baseline: D1 failures 12/20 → 9/20, D2 11/20 → 7/20, D5
  19/20 → 7/20. Overall failure 20/20 → 18/20, ratio 0.10, overall pass 2/20. Beside B8's
  v1.2 arm: D1 9 → 9, D2 9 → 7, D5 1 → 7, overall 17 → 18.
- **Decision** (assistant's summary of the measured result; Chad decides what follows).
  v2 lowers D1 and D2 against its baseline, but neither drop is clear of its interval.
  D5 rose from B8's v1.2 level, and the course's Phase B targets are not met. The result
  is reported as measured, and nothing was added to the v2 run.
- **Next step.** Chad chose "B9 and B10 as measured (Recommended)" (November 27, 2026): B9
  analysis and B10 submission with the B8 and v2 results reported as measured, and no
  further generator run.

### November 27, 2026: iteration continues to generator v3 (Chad's decision)

- **Owner decisions (Chad, November 27, 2026).** This replaces the next step above. Chad
  said: "Keep iterating. The assignment criteria is it won't pass until the overall
  pass/fail threshold is >80%."
  - On the evidence for v3 he chose "Items, decisions and notes (Recommended)".
  - On labeling he chose "Mixed blind, reuse baseline (Recommended)".
- **What the target means here.** The rubric's corrected overall pass is at least 80%, and
  the improvement ratio must be strictly above 0.80. Neither threshold changes. Against a
  baseline arm that fails 20 of 20, both need at least 17 of 20 corrected items passing.
- **Evidence for v3.**
  - It departs from v1.2 and v2, which used no label note text.
  - Generator v3 may be designed from the items of `v2-blind-1` (both arms), Chad's
    per-dimension decisions on them and his label notes.
  - The notes stay in the local ledger and scratchpad, outside Git. No note text is
    quoted in the prompt, this log or any committed file.
  - The item texts v3 was designed from are not reused. But a v3 collection with seed 2026
    would get the same batch-1 slots, setups and offered sections as `corrected-v2-1`. Its
    seed is settled in the v3 pre-registration: a new seed, or seed 2026 with that overlap
    disclosed.
- **Labeling design (to be pre-registered with v3).** A new collection of v3 items, and
  one mixed blind assessment: 20 v3 items, and 20 baseline items from
  `baseline-2026-11-26-cohort-1` that `v2-blind-1` did not select (`--exclude-assessment
  v2-blind-1`). There is no new baseline collection. The baseline cohort has 10 items per
  category, and `v2-blind-1` used 4 of each, so 6 per category remain: enough for one more
  mixed round of 20, not two.
- **Ceiling, disclosed before any v3 run.** The design analysis judged that, even with
  every proposed change working on v2's 20 slots, 13 to 17 would pass. About 3 slots were
  offered only sections no prompt can turn into a full answer: an introduction, a figure,
  or a shortcut the docs leave unknown. This is an estimate, not a measurement.
- **Further owner decisions (Chad, November 27, 2026).**
  - On a development diagnostic before the assessed round he chose "Yes, dev diagnostic
    first (Recommended)". v3 is run on the development split, with no labels, and revised
    from those outputs before it is pinned and pre-registered.
  - On scope he chose "Prompt only (Recommended)". The sampler and gate stay frozen, and
    any shortfall is reported.
  - On the seed he chose "Seed 2026". The assessed v3 collection gets the same batch-1
    slots, setups and offered sections as `corrected-v2-1`, the slots v3 was designed
    from. That overlap is a disclosed limit, and it brings the v2 and v3 arms closer to a
    paired comparison.
- **Method: small incremental changes (Chad, November 27, 2026).** Chad said: "The idea
  is, from here we make small incremental changes each iteration, step by step improving
  accuracy until we reach the threshhold. The categories, the method, the prompt are in
  place. We now iterate on those improving them incrementally. We don't start over."
  - A first v3 draft was a rewrite (2,152 words against v2's 1,234). It is discarded, was
    never run, and is not committed.
  - Each iteration from here is v2's text plus a small change taken from the ranked list
    of the `v2-blind-1` analysis, highest first.
  - The ranked list, highest first:
    - C1: one task from one section.
    - C2: ask only what the chosen section gives.
    - C3: a fixed setup sentence, and the wrong new-project line removed.
    - C4: a safety risk tied to the kind of step.
    - C5: no plain Blender steps on IFC objects.
    - C6: tips drawn from facts the item does not use.
    - C7: the gap rule narrowed.
    - C8: no hotkeys or panel locations from memory.
    - C9: the closing paragraph.
- **v3 = v2 + C1.** The other text of v2 is unchanged.
  - The role line asks for one task, built from the section that gives its steps.
  - The context says the sections are drawn at random and often belong to different
    tasks.
  - Rule 1 says to choose one section that fits the category and gives the most complete
    procedure for the model state, and to ask about that one task. Another section is
    cited only for a step of the same task. Sections from other tasks are left out.
  - The evidence for C1 is in the analysis of `v2-blind-1`. In v2, 6 of the 8 items citing
    two or more pages fail D1, against 3 of the 12 single-page items. All 10 questions
    that ask for two or more things fail overall. Both v2 passes ask one section's one
    task. No note text is used.

### November 27, 2026: development diagnostics; C1 dropped, C2 tried next

- **Stand-in grader (assistant's call; diagnostic only).** Development candidates are
  graded blind by assistant subagents. Each item gets 3 independent votes, and the
  majority decides each dimension.
  - Each grader reads only `config/rubric.json` and one item file. That file holds the
    category, the setup, the seven fields, the quotes and the cited section text, with
    no arm, decision or note.
  - These grades are never labels, judge evidence or calibration. They steer the next
    small change only.
- **Agreement with Chad on `v2-blind-1`** (40 items; the grader saw neither decisions nor
  notes):

  | | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: |
  | Stand-in grader | 85% | 72.5% | 82.5% | 85% | 95% | 82.5% |
  | Judge `v2-judge-1` | 52.5% | 65% | 65% | 72.5% | 82.5% | 70% |

  - On overall pass the grader agreed with Chad on 39 of 40 items.
  - It is stricter than Chad on D2: it fails 11 items that he passed.
- **Development runs.** These are on the development split, with seed 2027, 30 slots and
  no labels. Their configs are `config/run.v2-dev.local.json` and
  `config/run.v3-dev.local.json`, both git-ignored.
  - `development-v3-a`: v2 + C1 (prompt SHA-256 `0aebe123…`, kept as the run's
    `prompt.md`). 29 of 30 were valid initially, 1 was recovered on retry, and 26 of 30
    were retained.
  - `development-v2-a`: v2, the control, with the same 30 slots, setups and offered
    sections. 30 of 30 were valid initially, and 25 of 30 were retained. The gate exited
    with code 1 on the category-share check (minimum share 0.18), as earlier assessed
    batches did.
- **C1 result (stand-in grader, paired slots).**

  | 30 development slots | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v2 (control) | 3/30 | 14 | 20 | 10 | 7 | 11 | 5 |
  | v2 + C1 | 1/30 | 17 | 17 | 8 | 7 | 13 | 13 |

  - The dimension columns are failures.
  - C1 made questions single-task (28 of 30 items cite one page, against 16 of 30). But
    tip failures rose from 5 to 13, with 11 slots going from pass to fail. A single
    section leaves the tip no unused fact.
- **Owner decisions (Chad, November 27, 2026).**
  - He chose "Drop C1; try C2 on v2 (Recommended)".
  - On development runs he chose "Yes, standing go-ahead (Recommended)". Each candidate's
    development diagnostic runs without a separate ask. Every assessed collection,
    labeled round and judge run still needs his explicit go-ahead.
- **Keep rule for a change.** This is the assistant's proposal, which Chad accepted with
  the choice above. On the paired development slots, a change is kept only if:
  - the stand-in grader's overall pass does not drop;
  - its target dimension improves; and
  - no other dimension has more than 3 more failures, the B8 "no worse" margin.

  Otherwise it is dropped, and the next change is tried on the last kept prompt.
- **Current candidate: v2 + C2** (`prompts/generator-v3.md`). One rule is inserted after
  rule 1: ask only what the chosen section answers.
  - Leave out shortcuts, values, panel locations or results the section omits or marks
    unknown.
  - Add a goal, worry or condition only when a step reaches it.
  - When no section gives a full procedure, ask the narrower thing the best section
    answers in full.
  - It is run as `development-v3-b`.
- **Noise band.** Two checks set how far a result moves by chance.
  - Re-grading `development-v2-a` with 3 fresh votes per item moved each dimension by at
    most 2. Overall pass stayed 3 of 30.
  - A second v2 run, `development-v2-b`, used the same 30 slots. It was 30 of 30 valid
    initially, and 28 of 30 were retained. Between the two v2 runs, a dimension's failures
    differ by up to 3, and overall pass is 2 or 3 of 30.
  - A change therefore counts only if it clears both v2 runs.

  | 30 development slots | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v2, run a | 3/30 | 14 | 20 | 10 | 7 | 11 | 5 |
  | v2, run b | 2/30 | 17 | 17 | 9 | 8 | 9 | 6 |
  | v2 + C1 | 1/30 | 17 | 17 | 8 | 7 | 13 | 13 |
  | v2 + C2 | 1/30 | 13 | 22 | 10 | 5 | 11 | 12 |

  - **C2 dropped by the keep rule.** Its D1 change (13, against 14 and 17) is within the
    noise, and tip failures rose to 12, against 5 and 6.
  - C1 and C2 both narrow the question to what one section gives, which leaves the tip no
    unused fact.
  - The C2 candidate is kept as `runs/development-v3-b/prompt.md`.
- **Current candidate: v2 + C3** (`prompts/generator-v3.md`), run as `development-v3-c`.
  - v2's setup rule is replaced in place by a fixed opening sentence, "This applies to
    Blender … with Bonsai …, for an … model …", with set wording for the discipline and
    the model state. A sentence beginning "This assumes" follows it.
  - The wrong line "For a new project, no IFC file is open yet" is removed.
  - The `answer` placeholder in the output format names the two sentences.
- **C3 kept: v3 = v2 + C3** (`prompts/generator-v3.md`, the same text as
  `runs/development-v3-c/prompt.md`).
  - The run was 30 of 30 valid initially, and 27 of 30 were retained.
  - All 30 answers open with the setup sentence and include a "This assumes" sentence,
    with no placeholder or raw value left in them.

  | 30 development slots | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v2, runs a and b | 3/30, 2/30 | 14, 17 | 20, 17 | 10, 9 | 7, 8 | 11, 9 | 5, 6 |
  | v2 + C3 | 3/30 | 14 | 19 | 10 | 7 | 3 | 8 |

  - D5 failures fell to 3, against 11 and 9.
  - Overall pass did not drop.
  - No other dimension worsened by more than 3.
- **Current candidate: v4 = v3 + C4** (`prompts/generator-v4.md`), run as
  `development-v4-a`. It replaces only the last sentence of the safety rule, the one
  for steps that change nothing.
  - For view, select or inspect steps, the risk is a wrong reading carried into the
    user's work, and the precaution is the check that confirms it.
  - A view a toggle puts back is not a lasting problem.
  - Warn only about what the steps do, and call no step safe unless a section says so.
- **C4 result: no detectable effect, so it is not kept.** v3 + C4 had 3 of 30 overall
  passes, and D1 to D6 failures of 16, 22, 10, 8, 2 and 10. Against the single v3 run
  (19 D2 failures), 22 is inside the noise band. D2 is not measurable with this grader
  (below).
  - The candidate is kept as `runs/development-v4-a/prompt.md`.
  - `prompts/generator-v4.md` is removed.
  - A second v3 run, `development-v3-d`, gives later candidates two v3 draws to compare
    with.
- **Limit of the stand-in grader (correction).** The assistant said it would call the
  labeled round once the grader showed about 17 of 20. That rule is withdrawn, because
  the grader cannot show it.
  - On `v2-blind-1` it passes a dimension Chad passed in D1 15/19, D2 11/22, D3 27/31,
    D4 26/29, D5 14/14 and D6 22/27 of cases.
  - Taken together, an item Chad passes on all six would pass the grader only about a
    quarter of the time. Of Chad's two full passes, it passed L-030 and failed L-006 on
    D2.
  - So its overall pass understates Chad's by a wide margin, and its D2 figures can
    barely show an improvement.
- **Slots resistant to these prompts.** The 30 development slots were graded under six
  runs (v2 twice, C1, C2, C3, C4).
  - 16 slots fail some dimension in every run, most often D2 (9 slots) and D1 (6). Part
    of this is the grader's strictness, and part is the sections those slots were
    offered.
  - 9 slots passed overall in at least one run.

Iteration-log records for the development rounds (these carry into the B10 iteration log):

| Date | Change | Hypothesis | Before (v2, two runs) | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 27, 2026 | C1, one task from one section | Fewer D1 failures from mixed topics | Overall 3, 2; D1 14, 17; D6 5, 6 | Overall 1; D1 17; D6 13 | Dropped: tips lost their spare facts |
| Nov 27, 2026 | C2, ask only what the section gives | Fewer D1 failures from invented parts | As above | Overall 1; D1 13; D6 12 | Dropped: D1 change within noise; D6 worse |
| Nov 27, 2026 | C3, fixed setup and "This assumes" sentences | Fewer D5 failures | D5 11, 9 | Overall 3; D5 3; D6 8 | Kept as v3 |
| Nov 27, 2026 | C4, read-only safety risk (on v3) | Fewer D2 failures | v3: D2 19 | Overall 3; D2 22 | Not kept: no detectable effect; D2 not measurable with this grader |

- **Owner decisions (Chad, November 27, 2026).**
  - On measuring D2 he chose "You label ~20 v3 dev items (Recommended)".
    - A v3 development collection, `development-v3-coll-1`, is built with
      `config/run.v3-devcoll.local.json` (git-ignored). It is v3, on the development
      split, with seed 2028, so its slots are apart from the 30 test slots (seed 2027).
    - A cohort is frozen from it.
    - Chad labels a 20-item development assessment, `dev-v3-labels-1`, with the runbook
      steps. These are development labels, and the last baseline round is untouched.
    - They give a true measure of v3 on development items. They are also the basis for
      retuning the stand-in grader on development items only.
  - On a worked example he chose "Yes, try one example (Recommended)".
    - One complete item becomes a single logged change under the keep rule.
    - The item is one Chad passed on all six in `dev-v3-labels-1`. It comes from outside
      the 30 test slots.
- **Course reference (Chad, November 27, 2026).** Chad shared a course example prompt,
  "the original prompt, incrementally modified for better results". He said: "Use this
  as a reference, or incorporate it as needed."
  - It is course material, so it is not committed, and its location is not recorded.
  - It is an answering prompt, not a generator.
  - The next candidates take three of its techniques:
    - Every step comes from a quoted line ("If you cannot quote it, leave it out").
    - Every step the docs give, in order, including the step that shows the result.
    - Short worked examples built on invented documents.
- **Queue, revised (assistant's call).**
  - R1 = v3 plus the quote-grounded, complete-steps rule. It replaces C8 and targets D1
    and D3.
  - R2 = the last kept prompt plus one worked example, shown in the course prompt's
    example style.
    - Chad said: "Keep the example tied to a real label." So the example is a development
      item from `dev-v3-labels-1` that Chad passed on all six, with its cited section. It
      is not an invented one.
    - R2 waits for his frozen labels.
  - Each goes through the keep rule on the 30 test slots.
- **Role change first (Chad, November 27, 2026).** Chad said: "I think one of the first
  changes should be to the role. It should read, 'You are an AEC Modeling Specilist who
  specialized in Bonzai for Blender. You write one help item for Bonsai in Blender: a
  question a real user might ask in the category given in <category>, which the sections
  in <documents> answer in full, and its answer.'"
  - The candidate v4 = v3 plus that role sentence (`prompts/generator-v4.md`). It runs
    before R1.
  - The prompt text corrects three typos: "Specialist", "specializes" and "Bonsai".
    "Bonzai" is the course example's invented name, and every other rule and the docs
    name Bonsai. Chad may restore his spelling.
  - Chad asked to review the prompt at a good pause point. The assistant pauses after the
    role change and R1 are graded, and runs nothing new until he has reviewed it.
- **R1 is Chad's rule (Chad, November 27, 2026).** Chad said: "I think we should have a
  rule stating to only quote directly from the docs. If it's not in the docs answer with
  a polite reply." R1 is that rule, built on the last kept prompt:
  - A new rule, "Quote only directly from the docs". Every action, panel, menu path and
    hotkey in a step comes from a quotable passage of a cited section, or is left out.
    It gives every step in the section's order, through the result, and explains no
    Blender basics from memory.
  - v2's gap rule now says to state an uncovered part "politely", for example
    "Unfortunately, the Bonsai documentation does not cover ...". Everything else in that
    rule is unchanged: no first person, full steps for the covered parts, a kind of route.
  - Known risk: Chad has failed D1 when a question asks for a part the answer then says
    is not covered. The polite wording does not change that, so the question rule still
    matters.
- **v3 development collection ready; `dev-v3-labels-1` created.**
  - `development-v3-coll-1` (v3, development split, seed 2028) is `ready` after two
    batches. Batch 1 left `bonsai_modeling` at 9, under the minimum of 10.
    - 139 of 140 initial attempts were valid, with 1 recovered on retry, 0 exhausted and
      0 unknown outcomes.
    - 122 items were retained: 27, 22, 24, 26 and 23 by category.
  - Cohort `development-v3-cohort-1` (SHA-256 `b8076b9e…`) is frozen.
  - The assessment was created with `assessment create --assessment-id dev-v3-labels-1
    --cohort development-v3-cohort-1 --count 20 --seed 20261128`. It is a `development`
    assessment with 1 source and 20 items, pinned to `bonsai-rubric-v1`. Only its blind
    summary was read.
  - The role-change candidate (`development-v4-b`) and a second complete v3 run
    (`development-v3-e`) follow on the 30 test slots.
- **Role change kept, as a borderline call (assistant's call; for Chad's review).**
  - Both runs were 30 of 30 valid initially. Retained: 28 of 30 (role) and 26 of 30
    (v3, run e).

  | 30 development slots | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v3, run c | 3/30 | 14 | 19 | 10 | 7 | 3 | 8 |
  | v3, run e | 3/30 | 10 | 21 | 10 | 7 | 1 | 5 |
  | v3 + role | 2/30 | 14 | 23 | 5 | 8 | 2 | 5 |

  - D3 failures halved (5, against 10 and 10). That is the one change beyond the noise
    band.
  - Overall pass is one lower (2 against 3), inside the 2-to-3 range v2 shows by chance.
  - D2 is 23 against 19 and 21: +3 against their mean, but +4 against run c. D2 is the
    dimension this grader barely measures.
  - Read strictly against run c alone, it misses the "no worse" margin on D2.
  - So it is kept as **v4 = v3 + role** (`prompts/generator-v4.md`), with the call
    flagged for Chad.
- **Current candidate: v5 = v4 + R1** (Chad's docs-only rule with the polite reply;
  `prompts/generator-v5.md`), run as `development-v5-a`.
- **R1 dropped.**
  - The run was 30 of 30 valid initially, and 25 of 30 were retained. Answers grew to a
    median of 137 words, and 1 of 30 used the polite reply.
  - Against v4 it was worse on its own target and on tips:
    - Overall pass 1/30, against 2/30.
    - D3 failures 11, against 5.
    - D6 failures 10, against 5.
    - D1 13, D2 23, D4 9 and D5 4.
  - The candidate is kept as `runs/development-v5-a/prompt.md`.
  - `prompts/generator-v5.md` is removed.
- **Paused for Chad's review (November 28, 2026, about 00:35).**
  - The current best prompt is **v4 = v2 + C3 + role** (`prompts/generator-v4.md`).
  - Nothing new runs until Chad has reviewed it.
  - `dev-v3-labels-1` awaits his labels (0 of 20).
  - Next in the queue: R2, the worked example from his labels. Then C6, C7 and C9.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 27, 2026 | Role: "AEC Modeling Specialist" (on v3) | Chad's change | v3 (runs c, e): overall 3, 3; D3 10, 10; D2 19, 21 | Overall 2; D3 5; D2 23 | Kept as v4 (borderline; flagged) |
| Nov 28, 2026 | R1, docs-only steps and a polite gap reply (on v4) | Fewer D1 and D3 failures | v4: overall 2; D3 5; D6 5 | Overall 1; D3 11; D6 10 | Dropped |

### November 28, 2026: v3 development labels (measured)

- **Labels.** Chad labeled and froze `dev-v3-labels-1`: 20 development items from
  generator v3, 0 unresolved, declared blind (frozen 18:35 UTC). After the freeze the
  assistant read `key.json` to join labels to items. Every item's payload hash matches
  its label.
- **Result. v3 passes 6 of 20 overall (30%, 95% interval 11.9% to 54.3%).**
  - This measures v3, not v4: the items predate the role change.
  - It is a development result with seed 2028. It is not the assessed comparison, and it
    is not paired with v2's 2 of 20 in `v2-blind-1` (another split and seed), so it is
    not reported as an improvement over v2.

  | v3, 20 development items | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: |
  | Chad's failures | 10 | 3 | 3 | 5 | 1 | 4 |
  | 95% interval of the pass rate | 27.2–72.8% | 62.1–96.8% | 62.1–96.8% | 50.9–91.3% | 75.1–99.9% | 56.3–94.3% |

  - By category, `bonsai_project_setup` passed 0 of 4.
  - The six full passes are L-004, L-007, L-013, L-015, L-016 and L-018.
- **Stand-in grader against these labels (assistant's call; diagnostic only).** It is the
  same instrument as before: 3 blind votes per item, rubric and item file only. Its
  inputs were built by blind id, with no decision, note or arm.

  | Stand-in vs Chad, 20 items | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: |
  | Agreement | 18 | 9 | 14 | 16 | 17 | 16 |
  | Passes Chad passed (TPR) | 9/10 | 6/17 | 12/17 | 13/15 | 17/19 | 12/16 |
  | Fails Chad failed (TNR) | 9/10 | 3/3 | 2/3 | 3/5 | 0/1 | 4/4 |

  - The grader passed 1 item overall, and Chad passed 6. Overall agreement is 15 of 20.
  - It tracks D1 well. On D2 it fails 14 items where Chad fails 3, so D2 is not measured
    by this grader, as noted on November 27.
  - It is not retuned now. A retuned grader would have to regrade every paired run that
    the keep rule compares against.
- **Failure analysis (assistant's call; local only).** One analyst per failed item read
  the item, the offered and cited sections, and Chad's decisions and notes. No note text
  is recorded here or in any prompt.
  - 2 of the 14 failed items (L-008 and L-017) were offered no section that supports a
    passing item. The other 12 are judged prompt-fixable, so the ceiling on these 20 is
    about 18. That is an estimate, not a measurement.
  - The patterns, by items affected:
    - 8 items: the question reaches past what the sections give, and the gap is filled
      with a vague or generic step instead of the gap statement. This drives D1, and D4
      in 4 of them.
    - 5 items: tips repeat a step or widen a section's fact (D6, and D4 in one).
    - 4 items: facts are overstated, such as a dropped hedge, an invented branch, a plain
      Blender move on an IFC object, or a verdict the section does not give (D3).
    - 3 items: `safety_info` names no lasting harm of the item's own steps (D2).
    - 2 items: a professional referral is missing (D4).
- **Owner decisions (Chad, November 28, 2026).**
  - On the next change he chose "Gap-rule trigger (Recommended)". C6, R2 and the
    `safety_info` risk definition follow, one at a time under the keep rule.
  - On the base prompt he chose "v4, with role kept (Recommended)". The borderline role
    keep stands, and R1 stays dropped.
  - On the R2 example he chose "L-016 (Recommended)". It is a development item from
    `ifc_data_and_materials` that he passed on all six. None of its cited sections is
    offered in the 30 test slots, and one (a Blender Manual page) is offered in one
    assessed slot of `corrected-v2-1`. That is a disclosed limit.
- **Current candidate: v5 = v4 + the gap-rule trigger** (`prompts/generator-v5.md`,
  SHA-256 `f640eb9c…`), to run as `development-v5-b` on the 30 test slots.
  - One sentence is added to the gap rule. A section that only names, lists or defines a
    tool, panel or option does not cover how to use it, and neither does a section that
    never mentions the setup's model state. Such a part is treated as not covered, and no
    step names an action without its controls, in order.
  - Target: D1, and D4 from gaps filled with generic steps.
  - Known risks: false gaps on covered parts, which would cut answers short (D1), and
    gap statements turning into "Bonsai cannot" claims, which the rule already forbids.
- **Gap-rule trigger dropped by the keep rule.** `development-v5-b` was 30 of 30 valid
  initially, with 0 retries, 0 exhausted and 0 unknown outcomes. The gate retained 23 of
  30: 5 dropped on verbatim quotes and 2 as near duplicates. It exited with code 1 on the
  category-share check (`bonsai_modeling` 3 of 23), as earlier development batches did.

  | 30 development slots | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v3, runs c and e | 3/30, 3/30 | 14, 10 | 19, 21 | 10, 10 | 7, 7 | 3, 1 | 8, 5 |
  | v4 (run b) | 2/30 | 14 | 23 | 5 | 8 | 2 | 5 |
  | v4 + gap trigger | 1/30 | 13 | 24 | 4 | 5 | 5 | 6 |

  - Its target did not move: 13 D1 failures, against 14 for v4. Gap statements stayed at
    2 of 30, as in v4.
  - Overall pass dropped from 2 to 1, and D5 failures rose from 2 to 5.
  - Leaving out D2, which this grader does not measure, 8 of 30 pass the other five
    dimensions, against 12 for v4.
  - The candidate is kept as `runs/development-v5-b/prompt.md` (`f640eb9c…`).
- **Current candidate: v5 = v4 + C6** (`prompts/generator-v5.md`, `2e2b7c26…`), to run
  as `development-v5-c`. The tips rule is replaced in place: each tip rests on a fact from
  a cited section that the answer, steps and `safety_info` do not already use, stated no
  more broadly than the section states it. If there is no such fact, the tip says when to
  use the steps or what to watch for, from the sections' facts only.
- **`development-v5-c` stopped (November 28, 2026, about 15:02 EST).** The Claude Code
  session ended while the run was generating. It recorded 29 request starts and 28
  completed attempts, so 1 start has an unknown outcome. Both ledger tails are whole
  records, and `.generation.lock` (written 19:29:49 UTC) remains, so resume refuses the
  run. Following the November 26 precedent, it was inspected and is kept unchanged under
  `runs/`, never resumed, repaired or counted. The same C6 prompt and config run as
  `development-v5-d` (assistant's call, under the standing go-ahead for development runs).

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 28, 2026 | Gap-rule trigger (on v4) | Fewer D1 and D4 failures from vague gap steps | v4: overall 2; D1 14; D4 8; D5 2 | Overall 1; D1 13; D4 5; D5 5 | Dropped: D1 unchanged, overall and D5 worse |

- **C6 dropped by the keep rule.** `development-v5-d` was 29 of 30 valid initially, with 1
  recovered on retry, 0 exhausted and 0 unknown outcomes. The gate retained 27 of 30: 1
  dropped on verbatim quotes, 1 on a tip copying a step and 1 as a near duplicate. It
  exited with code 1 on the category-share check (`ifc_data_and_materials` 4 of 27).

  | 30 development slots | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v4 (run b) | 2/30 | 14 | 23 | 5 | 8 | 2 | 5 |
  | v4 + C6 | 2/30 | 14 | 24 | 6 | 2 | 2 | 15 |

  - Its target got worse: D6 failures rose from 5 to 15, with 11 slots going from pass to
    fail. The graders' reasons are mostly a tip that repeats a step or the answer. With a
    narrow cited section, the facts the tip may use are the ones the steps already use.
  - D4 failures fell from 8 to 2 (6 slots to pass, none to fail), beyond the noise band:
    tips no longer widened a section's claims. This is recorded for a later, narrower
    change; it does not keep C6.
  - Leaving out D2, 7 of 30 pass the other five dimensions, against 12 for v4.
  - The candidate is kept as `runs/development-v5-d/prompt.md` (`2e2b7c26…`).
- **Current candidate: v5 = v4 + R2** (`prompts/generator-v5.md`, `4ef92957…`), to run as
  `development-v5-e`. One `<example>` block is added after `<output_format>`, so the input
  still comes last. It holds L-016 as Chad labeled it: its category, setup, the full text
  of its three cited sections and its reply, unchanged. A short line says it shows shape
  and level of detail only, and that the item is written from the offered sections, never
  about the example's topic. None of its cited sections is offered in the 30 test slots.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 28, 2026 | C6, tips from an unused cited fact (on v4) | Fewer D6 failures | v4: overall 2; D6 5; D4 8 | Overall 2; D6 15; D4 2 | Dropped: D6 worse; D4 gain noted |

- **R2 dropped by the keep rule.** `development-v5-e` was 30 of 30 valid initially, with
  0 retries, 0 exhausted and 0 unknown outcomes. The gate retained 27 of 30 (3 dropped on
  verbatim quotes) and exited with code 1 on the category-share check (`bonsai_modeling`
  4 of 27). Items did not copy the example's topic: 7 of 30 mention voids, as in v4. But
  9 of 30 name the Outliner, against 3 in v4, which suggests its first step was copied.

  | 30 development slots | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v4 (run b) | 2/30 | 14 | 23 | 5 | 8 | 2 | 5 |
  | v4 + R2 | 6/30 | 18 | 17 | 8 | 9 | 2 | 10 |

  - Overall pass rose to 6, beyond the 2-to-3 band. The rise comes from D2 (8 slots to
    pass, 2 to fail), the dimension this grader does not measure against Chad.
  - D1 failures rose by 4 and D6 by 5, both past the margin of 3. D1 is the dimension the
    grader tracks best (18 of 20 against Chad).
  - Leaving out D2, 9 of 30 pass the other five dimensions, against 12 for v4.
  - The candidate is kept as `runs/development-v5-e/prompt.md` (`4ef92957…`).
  - `prompts/generator-v5.md` is removed; v4 stays the current best.
- **Paused for Chad's direction.** The gap-rule trigger, C6 and R2 are dropped. The last
  queued change, the `safety_info` risk definition, targets D2, which Chad failed on only 3
  of 20 v3 items and which this grader cannot measure.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 28, 2026 | R2, one worked example (L-016, on v4) | Better items in every dimension | v4: overall 2; D1 14; D2 23; D6 5 | Overall 6; D1 18; D2 17; D6 10 | Dropped: D1 and D6 past the margin |

- **Owner decision (Chad, November 28, 2026).** He chose "Narrow C6: scope only
  (Recommended)".
- **Current candidate: v5 = v4 + C6 scope clause** (`prompts/generator-v5.md`, `d014bc7c…`), to run as
  `development-v5-f`. v4's tips rule is kept as it is, and one sentence is added to it: a
  tip states its fact no more broadly than its section states it, keeping conditions and
  hedges. Target: D4, which fell from 8 to 2 failures under C6. The part of C6 that raised
  D6 failures (tips only from facts the steps do not use) is left out.
- **C6 scope clause dropped by the keep rule.** `development-v5-f` was 30 of 30 valid
  initially, with 0 retries, 0 exhausted and 0 unknown outcomes. The gate retained 28 of 30
  (1 dropped on verbatim quotes, 1 as a near duplicate) and exited with code 1 on the
  category-share check.

  | 30 development slots | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v4 (run b) | 2/30 | 14 | 23 | 5 | 8 | 2 | 5 |
  | v4 + C6 scope clause | 2/30 | 13 | 22 | 9 | 7 | 1 | 14 |

  - Its target did not move: D4 7 against 8, inside the noise band. C6's D4 gain did not
    come from this clause alone.
  - D6 failures rose from 5 to 14 (11 slots to fail), and D3 by 4.
  - Leaving out D2, 9 of 30 pass the other five dimensions, against 12 for v4.
  - The candidate is kept as `runs/development-v5-f/prompt.md` (`d014bc7c…`), and
    `prompts/generator-v5.md` is removed. v4 stays the last kept prompt.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 28, 2026 | C6 scope clause only (on v4) | Fewer D4 failures | v4: overall 2; D4 8; D6 5 | Overall 2; D4 7; D6 14 | Dropped: D4 within noise; D6 worse |

### November 28, 2026: is the cap the model or the offered sections?

- **Chad's concern (November 28, 2026).** Chad said: "I'm worried that a small model simply
  has not been trained on this type of data and there's no way it's going to get more
  accurate and that the only way to get it more accurate is a RAG based solution."
- **Framing.** The generator does not draw on trained Bonsai knowledge: every item is
  written from the pinned sections it is offered, and the prompt forbids facts from
  memory. What it lacks is selection matched to one task. The sampler offers sections at
  random, often from different tasks.
- **Slot evidence (assistant's analysis; stand-in grader, D1 only).** It covers the 12
  graded prompt versions on the same 30 test slots (v2 twice, C1, C2, v3 twice, C4, v4,
  R1, the gap-rule trigger, C6 and R2).
  - D1 failures stay with the slot, not the prompt. 10 slots fail D1 in at least 9 of the
    12 versions, and 4 fail in all 12. 11 slots fail in at most 3.
  - Across slots, the variance of the failure count is 16.5, against about 3.0 if a
    slot's failures were independent of the slot. D3, D4 and D6 show the same pattern
    (12.3, 8.6 and 8.4, against about 2.1 to 2.5).
  - Every slot that rarely fails was offered a step-by-step guide section, such as the
    door, window, opening or material-assignment guides. With those, the same Qwen model
    passes D1 in 11 or 12 of 12 versions.
  - The slots that fail most were offered short reference entries, introductions or
    hotkey fragments, often from different tasks. 4 of the 10 are `bonsai_project_setup`,
    the category Chad passed 0 of 4 times in `dev-v3-labels-1`.
  - The model's own rule-following is a smaller, real limit: the gap-rule trigger left gap
    statements at 2 of 30.
  - What a retrieval change would mean: `sampler.py` is frozen until the Phase B
    comparison, and Phase B is one prompt change. A retrieval change is therefore a plan
    amendment that only Chad can make, with a baseline regenerated under the same sampler.
- **Owner decision (Chad, November 28, 2026).** He chose "Stronger-model check
  (Recommended)".
  - This authorizes one diagnostic with a hosted generator. Claude subagents write the 30
    test slots from the exact v4 prompts Qwen received in `development-v4-b`: the same
    category, setup and offered sections.
  - The same stand-in grader grades them. The generator and grader are the same model
    family, so only per-slot D1 is read, not overall pass.
  - It is diagnostic only. Nothing is written under `runs/`, nothing is counted, and it is
    never model evidence, labels, judge evidence or calibration. Only the public pinned
    doc sections, setups and prompt are sent; no human rating or note is.
  - The question it answers: if the strong model also fails D1 on the hard slots, the
    offered sections are the cap.
- **Stronger-model check: result (diagnostic only).** Claude subagents wrote all 30 test
  slots from the exact v4 prompts. Every cited id was an offered section, and 5 of 90
  quotes were not verbatim. The same stand-in grader graded them, 3 votes per item.

  | 30 development slots, v4 prompt | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | Qwen (`development-v4-b`) | 2/30 | 14 | 23 | 5 | 8 | 2 | 5 |
  | Strong model (diagnostic) | 17/30 | 10 | 7 | 1 | 1 | 0 | 5 |

  - By Qwen's D1 record over the 12 versions:
    - On the 10 hard slots the strong model passes D1 on 4 and fails on 6, including all
      4 slots Qwen failed in every version. 4 of the 6 are `bonsai_project_setup` or
      `files_versions_troubleshooting` slots offered reference entries or introductions.
    - On the 9 middle slots it passes D1 on 8.
    - On the 11 easy slots it passes D1 on 8.
  - Reading (assistant's call):
    - Both causes are real. With the same prompt and sections, the stronger model lifts
      every dimension except D1 and D6 by a wide margin.
    - On about 6 of 30 slots, the offered sections cap D1 even for the stronger model.
      With random selection, overall pass is bounded near 80% even with a perfect writer.
  - Limits:
    - The writer and the grader are the same model family, which likely favours the
      strong model's items. Overall figures are not comparable, and only the per-slot D1
      pattern is read.
    - It is one draw on 30 slots.
- **Owner decision (Chad, November 28, 2026).** Asked how to proceed, he chose "Both, one
  plan". One amendment covers retrieval and a model change, in stages:
  - First, retrieval: task-matched section selection, measured on development slots with
    Qwen.
  - Then a model swap, only if Qwen still falls short.
  - The assistant drafts the plan for his review. No code changes, and no run beyond the
    standing development go-ahead, until he approves it. The plan amendment is recorded
    here in his words when he does.

### November 28, 2026: retrieval amendment (Chad's decision)

- **Approval (Chad, November 28, 2026, 17:01 EST).** Chad said: "Approve the plan with your
  recommendations on A through E". The plan is
  [`docs/superpowers/plans/2026-11-28-task-matched-retrieval.md`](superpowers/plans/2026-11-28-task-matched-retrieval.md).
- **What he chose (the plan's recommendations):**
  - **A. Scope.** Task-matched section selection (`task-v1`), and the Stage-2 model if
    one is adopted, become part of the corrected pipeline.
    - This departs from plan §7 Step 6 and the `AGENTS.md` line "Phase B is one targeted,
      pre-registered change to that prompt".
    - It supersedes "Prompt only (Recommended)" (November 27) and the B5 gate-freeze call,
      as far as section selection goes.
    - No threshold or criterion changes.
    - `sampler.py`, `gate.py`, `checks.py`, the quote and lexicon rules and the fixture
      slice stay unchanged, so `test_gate_freeze` stays as pinned.
  - **B. Baseline.** A v1.1 baseline is regenerated under the final selector (and model),
    so the assessed arms differ by the prompt only. If baseline failure falls below 15%,
    it is reported honestly and never planted.
  - **C. Judge.** When the assessed round is near, judge v2's frozen identity is
    re-frozen, in a dated entry, under the new code. Its prompt, config and examples stay
    the same, and it gets its own short plan. Reports still say Phase A was not met.
  - **D. Stage-2 trigger.** Chad labels 20 development items made with `task-v1` and the
    current best prompt. If fewer than 16 of 20 pass overall, Stage 2 runs. The stand-in
    grader never sets the trigger.
  - **E. Stage-2 model.** A larger non-Llama local model, which Chad chooses, downloads
    and starts, and which runs from config only. A Llama-family generator is ruled out,
    because it would collide with the judge's same-model refusal. The hosted generator
    stays refused.
- **Effect on earlier evidence.** All earlier runs, collections, cohorts, labels and judge
  runs stay unchanged and are reported as measured. Phase A remains not met.
- **Next.** The independent plan review is applied first. Then come Tasks 1 to 4 and the
  Stage 1 development runs, under the standing development go-ahead. Every assessed
  collection, labeled round and judge run still needs Chad's explicit go-ahead.
- **Change of direction for the model (Chad, November 28, 2026, 17:08 to 17:10 EST).**
  Chad said: "I have different suggestion. What if instead of Qwen... We use Sonnet vs Opus
  or ChatGPT Sol vs Opus? Then iterate with prompt engineering on the strong model?" Asked
  for the pairing, he chose "GPT generator, Opus judge (Recommended)".
  - This replaces decisions C (judge) and E (Stage-2 model) above. The generator becomes a
    hosted OpenAI model, and the judge becomes a hosted Claude Opus model. Prompt
    engineering continues on the strong generator.
  - Tasks 1 to 4 (task-matched retrieval) stand. The strong model still failed D1 on 6 of
    the 10 hard slots with random sections.
  - The assistant writes a hosted-path plan before anything hosted runs. That plan needs
    Chad's approval, and his authorization with an enforced cost cap, per the
    `AGENTS.md` Models rule. It covers:
    - the exact model ids (the OpenAI model is still to be confirmed by Chad);
    - an enforced cost cap and API keys from environment variables;
    - recording a provider model id where a local model file hash is required today;
    - a judge prompt that carries no human ratings: judge v2's labeled examples hold
      Chad's decisions, and `AGENTS.md` says never to send human ratings to a hosted
      service;
    - a new Phase A for the new judge on the existing frozen labels, which needs code and
      a dated decision on the per-assessment budget and selection rules;
    - a baseline regenerated with the same generator (decision B).
  - **Generator model (Chad, November 28, 2026, 17:14 EST).** Chad said: "The weaker GPT
    model is GPT 5.6 Sol on Medium reasoning." This is recorded as owner-reported. The
    exact API model id and reasoning setting are confirmed against the provider's model
    list in the hosted-path plan, before any config names them.
  - **Subscription (Chad, 17:11 EST).** Chad said: "I have a GPT subscription, if we can
    use that." The assistant's understanding, still to be checked in the hosted-path plan,
    is that a ChatGPT subscription and API usage are billed separately. The pipeline needs
    an API key, read from an environment variable.

### November 28, 2026: `task-v1` built (Tasks 1 to 4; assistant's calls)

- **Review applied first.** An independent review of the plan (code feasibility and rules)
  was run before any code. The plan's "Review fixes" section lists what changed.
- **What was built (uncommitted; no commit without Chad's word):**
  - `RunConfig.selector` (`random-v1` by default, or `task-v1`), part of `public_settings`
    and the run identity.
  - `src/bonsai_help/retrieval.py`, with `select_task_sections`, `select_sections`,
    `plan_ranks`, `step_lines` and `tier_of`.
  - `generate._plan` dispatches on the selector. `retrieval` is added to
    `judge.FROZEN_JUDGE_MODULES`, and `selector` to the collection report's settings.
  - `sampler.py`, `gate.py` and `checks.py` are byte-identical, and `test_gate_freeze`
    passes.
  - `AGENTS.md`, `README.md` and the plan's §7 Step 1 and Step 6 carry the amendment.
- **Assistant's calls:**
  - **Numbered steps only.** A procedure is a section with at least 3 numbered step lines
    (`1.`, `2)`, `#.`). Bullets are not counted, because the review showed that bullet
    lists in these docs are mostly reference entries.
  - **Rotation through the whole pool.** The anchor order is: numbered procedures first,
    then sections of at least 80 words, then the rest, each tier shuffled per category and
    version line. A slot takes its rank in that order.
    - The plan had rotated within one tier. But `bonsai_project_setup`,
      `files_versions_troubleshooting` and `model_exploration` have only 0 to 3 numbered
      procedures on a version line, against 6 to 8 slots each in a 70-slot batch.
      Repeating them would offer the same sets again to the near-duplicate gate.
    - On the 70 development slots with seed 2027, there are 70 distinct offered sets, and
      40 of them have a numbered procedure as their anchor.
  - **Tests.** The selector's tests were written after its first draft, out of TDD order.
    To check that they bite, seven deliberate mutations of `retrieval.py` were run (the
    Manual score filter, the tier order, the same-page rule, the nearest-companion rule,
    the rotation, the Manual budget and the step pattern). Each one failed at least one
    test, and the original passes.
- **Tests run here.** Because the local servers are loaded, only the affected files were
  run, per the November 26 rule: `test_retrieval`, `test_sampler`, `test_gate_freeze`,
  `test_config`, `test_generation`, `test_collection`, `test_collection_report` and
  `test_judge`. 385 passed. Ruff check, ruff format and `uv lock --check` pass. The full
  suite is still to run with no local model loaded.
- **Consequence, as planned:** `judge --frozen-judge b8-judge-v2` now refuses on the
  `generate` and `retrieval` modules. The hosted-judge plan replaces that judge.

### November 28, 2026: hosted endpoint (Chad's decision)

- **Key source (Chad, 17:23 EST).** Chad named an environment file outside the repository
  that holds an OpenAI key and an OpenRouter key. Its location is not recorded here.
  - The assistant listed only the variable names, never a value: `AIA_GPT` and
    `OPENROUTER_API_KEY`.
  - As the credential rules require, the pipeline never loads the file. A run is started
    with the variable set in its environment, and a config names only the variable.
- **Endpoint (Chad).** Asked which keys and endpoints to use, he chose "OpenRouter for both
  (Recommended)". The GPT generator and the Opus judge both go through OpenRouter's
  OpenAI-compatible endpoint, with `OPENROUTER_API_KEY`.
  - Still to be settled in the hosted-path plan, before any hosted call:
    - the exact OpenRouter model ids for both models, and their availability;
    - the code's enforced cost cap;
    - whether a key-level credit limit exists to back that cap up.
  - Nothing hosted runs until Chad approves that plan and authorizes a cost cap.
- **Candidate models (Chad, 17:25 EST).** Chad said: "If you want to use a truly weaker
  model we could use GPT 6 Luna".
  - The assistant checked OpenRouter's public model list (no key, nothing about the user or
    the project sent). It lists `openai/gpt-5.6-sol` ($4.00 / $20.00 per million input /
    output tokens), `openai/gpt-6-luna` ($0.10 / $0.50) and `anthropic/claude-opus-5.5`
    ($4.00 / $20.00), all with a reasoning setting.
  - None of the three takes a temperature parameter. `anthropic/claude-opus-4.6` ($5.00 /
    $25.00) does.
  - So the rule that the judge runs at a lower temperature than the generator, which the
    code enforces, cannot be met as written. The hosted-path plan puts that choice to
    Chad: Opus 4.6 as the judge, or a dated amendment that uses reasoning effort instead.
- **Owner decision (Chad).** On the generator he chose "Measure both first
  (Recommended)".
  - A development diagnostic comes first: Sol and Luna each write the 30 test slots with
    v1.1 and with v4, graded blind by the stand-in grader.
  - The pick is the model whose v1.1 baseline fails at least 15% and whose best prompt
    still has room to reach 80%. The cost estimate is about $6, under the plan's enforced
    cap.
  - It runs only after the hosted-path plan is approved.

### November 28, 2026: hosted diagnostic (Chad's decision)

- **Approval (Chad, November 28, 2026).** Asked to approve the hosted-path plan and its
  caps, Chad chose "Approve: $5/$1 per run, $15 total (Recommended)". The plan is
  [`docs/superpowers/plans/2026-11-28-hosted-generator-diagnostic.md`](superpowers/plans/2026-11-28-hosted-generator-diagnostic.md).
  - H1:
    - per-run caps of $5 for GPT 5.6 Sol and $1 for GPT 6 Luna, and a $15 total cap across
      all hosted spend ledgers, enforced in code;
    - the authorization string is "Chad 2026-11-28 hosted diagnostic".
  - H2: both models run at `medium` reasoning effort.
  - H3: hosted configs send no temperature. The judge temperature rule is settled in the
    judge plan.
  - H4: hosted runs are development-only until a later plan.
  - H5: a key-level credit limit on OpenRouter is optional and is Chad's own action.
  - This authorizes the hosted path under `AGENTS.md`'s Models rule, for these runs only:
    `hosted: true`, the OpenRouter endpoint, an enforced cost cap and no human ratings
    sent.

### November 28, 2026: hosted path built (Tasks H1 to H4); retrieval review applied (assistant's calls)

- **Code review of `task-v1` (independent reviewer).** It found 0 blockers, 1 important
  issue and 7 minor ones. The minor ones are fixed:
  - the empty-pool message now names the source id, as the sampler's does;
  - the distinct-sets test compares unordered sets;
  - the rank, companion and Manual-pool tests assert their preconditions;
  - a Manual tie-break test is added;
  - the module-level plan became a fixture;
  - two stale plan lines are corrected.
- **The important issue is deferred, and disclosed.** Within one run, `task-v1` offers
  distinct sets (70 of 70). But each batch of a multi-batch collection restarts the
  rotation, so batch 2 repeats about 39 to 44 of batch 1's 70 sets, and batch 3 about 51
  to 54 of the earlier ones. The random selector repeats none.
  - It does not affect single-run development diagnostics.
  - Before any multi-batch `task-v1` collection, the Stage 3 pre-registration settles it:
    carry the rotation across batches, or pre-register single-batch collections and
    report the overlap.
- **OpenRouter documentation check (before relying on it).**
  - `reasoning: {effort}` is the request field.
  - `usage: {include: true}` is deprecated and has no effect, because usage comes in
    every response. It is not sent.
  - `usage.cost` is given in credits, so the ledger never trusts it alone. It charges the
    larger of `usage.cost` and the reported tokens at the listed prices, and the worst
    case without usage.
  - Reasoning tokens count against `max_tokens`.
  - An unsupported parameter is ignored. No temperature is sent anyway.
  - A key can carry a dollar limit, and OpenRouter refuses requests past it with 403
    (H5, Chad's own action).
- **What was built (uncommitted):**
  - `RunConfig`: the authorized hosted path, with `HOSTED_ENDPOINTS`, `HOSTED_REQUIRED`,
    `reasoning_effort`, the two caps, the listed prices and `temperature: null`. Every
    other hosted config is refused with exit 2. Hosted judges stay refused.
  - `model_client`: hosted requests send no temperature, add `reasoning.effort`, and send
    no attribution headers.
  - `hosted.py`: `CappedClient` and the spend ledger
    (`<artifact_root>/hosted-spend/<id>.jsonl`), with `CostCapReached`.
  - `generate.run_slot` calls the client's preflight before it records a start. In the
    CLI, `generate` and `collect` wrap hosted clients, and `CostCapReached` exits 4.
  - `README.md` documents the path, the ledger and exit 4.
- **Tests.**
  - New tests cover config refusals, request shape, reservation and settlement, a
    worst-case charge without usage, the run and total caps, refusal before the start
    record, a ledger with no text or key, and the CLI exit codes.
  - Two deliberate mutations, removing the CLI wrapping and removing the preflight, each
    failed tests.
  - With the local servers loaded, 557 tests across the 12 affected files pass. Ruff,
    format and `uv lock --check` pass.
  - The full suite is still to run with no local model loaded.
- **Security review of the hosted path (independent reviewer; assistant's calls on the
  fixes).** It found 0 critical issues, 1 high, 1 medium and 5 low. All are fixed except
  low finding 7, which is disclosed below.
  - **High: the hosted key was sent to the embedding server.** With no embedding key source
    of its own, the embedding client reused the OpenRouter key, so `gate` and `collect`
    would have sent it to the local embedding server, possibly over plain HTTP.
    - Fix: a hosted config must name its own embedding key source, a different variable
      or a key file.
    - At runtime, the CLI also refuses an embedding key equal to the hosted key.
  - **Medium: the caps were whatever the config said.** Chad's limits are now pinned in
    code (`config.HOSTED_AUTHORIZATION`, `HOSTED_MODELS`, `HOSTED_MAX_TOTAL_USD`):
    - only his authorization string, and only Sol and Luna;
    - run caps at most $5 and $1, and a total at most $15;
    - prices at least the listed ones;
    - `artifact_root` fixed at `runs/`, so the total cap sees every ledger.
    - The OpenRouter key-level limit (H5) stays the only backstop that does not depend on
      this code.
  - **The five low findings:**
    - Two concurrent runs could both reserve past the total cap. A file lock now holds
      the check and the append together.
    - The SDK reads `OPENAI_ORG_ID`, `OPENAI_PROJECT_ID` and `OPENAI_CUSTOM_HEADERS` from
      the environment and sends them as headers. A hosted config is refused while any of
      them is set.
    - Implausible or overflowing usage could crash after the request was sent, or freeze
      all hosted spend. It is now settled at the worst case without raising.
    - A torn or foreign ledger line gave a traceback. It is now a named error to inspect.
    - A stale reservation could skip the cap check. One reservation now backs exactly one
      request, bound by a hash of its messages, and a raising call leaves its
      reservation counted at the worst case.
  - **Residual risks, accepted and disclosed:**
    - Finding 7: the run cap is keyed by the ledger name, a run id or a collection id. A
      batch run directly by its own id would open a fresh run ledger. The total cap still
      holds, and the diagnostic uses `generate` only.
    - Reasoning tokens bound by `max_tokens` follows OpenRouter's documentation and is not
      verified for each provider behind it. Settlement records the true charge after the
      fact.
    - The input estimate now adds 4,000 characters of overhead.
  - Every fix has its tests: config refusals, the embedding key in `gate`, implausible
    usage, ledger refusals, one reservation per request, a raising call, and the lock.
    258 tests pass in the config, client, hosted and CLI files.

### November 28, 2026: hosted diagnostic runs started (Chad: "Start the hosted runs now, in parallel")

- **Configs (git-ignored):** `config/run.hosted-{sol,luna}-{v1-1,v4}.local.json`.
  - Each is v4's development config with: OpenRouter, `OPENROUTER_API_KEY`, the local
    embedding key file, `temperature: null`, `reasoning_effort: medium`,
    `max_tokens: 6000`, `selector: task-v1`, seed 2027, and the pinned authorization and
    caps ($5 Sol, $1 Luna, $15 total).
  - **Purpose `smoke` (assistant's call).** Generation requires a model file hash for
    `baseline` and `corrected`, and a hosted model has none. `smoke` also states what these
    runs are: diagnostics, never measured evidence.
  - `prompt_variant` is `baseline` for v1.1 and `corrected` for v4.
  - The key is exported from Chad's environment file only inside each command's shell,
    one variable only. Its value is never printed or stored.
- **API check first:** `development-hosted-luna-smoke`, 5 slots, with the Luna v4 config.
  5 of 5 were valid initially. The spend ledger charged $0.0057 on reported usage, with
  1,189 to 1,819 output tokens per item.
- **The four runs:** `development-hosted-sol-v1-1`, `-sol-v4`, `-luna-v1-1` and
  `-luna-v4`, 30 slots each, run in parallel, each then gated. Stage 1's Qwen runs continue
  alongside them.

### November 28, 2026: hosted diagnostic results (stand-in grader; diagnostic only)

- **Runs.** All four were 30 of 30 valid initially, with 0 retries, 0 exhausted and 0
  unknown outcomes.
  - Gate retention: Sol v1.1 29, Sol v4 29, Luna v1.1 28 and Luna v4 30. Three gates
    exited with code 1 on the category-share check.
  - Spend by the ledger: $0.99, $1.47, $0.03 and $0.04. With the 5-slot API check, all
    hosted spend is $2.53 of the $15 cap.
- **Stand-in grades.** These are 3 blind votes per item with the same instrument as every
  earlier round. The writers are GPT models and the grader is Claude.

  | 30 development slots | Selector | Overall pass | Without D2 | D1 | D2 | D3 | D4 | D5 | D6 | D1 on 10 hard slots |
  | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | Qwen, v4 (`development-v4-b`) | random | 2/30 | 12/30 | 14 | 23 | 5 | 8 | 2 | 5 | 1/10 |
  | Qwen, v4 (`development-v4-task-a`) | task-v1 | 1/30 | 7/30 | 13 | 23 | 7 | 8 | 3 | 7 | 5/10 |
  | Sol, v1.1 | task-v1 | 1/30 | 2/30 | 12 | 14 | 9 | 2 | 23 | 8 | 5/10 |
  | Sol, v4 | task-v1 | **13/30** | **21/30** | 3 | 12 | 1 | 2 | 1 | 4 | 10/10 |
  | Luna, v1.1 | task-v1 | 1/30 | 2/30 | 8 | 15 | 7 | 5 | 27 | 11 | 8/10 |
  | Luna, v4 | task-v1 | 8/30 | 14/30 | 5 | 11 | 1 | 1 | 0 | 14 | 9/10 |
  | Claude, v4 (November 28 check) | random | 17/30 | 19/30 | 10 | 7 | 1 | 1 | 0 | 5 | 5/10 |

  The dimension columns are failures.
- **Reading (assistant's call):**
  - Under the choice rule Chad set, both v1.1 baselines fail overall on 29 of 30. That is
    far above 15%, and most of it is D5, because v1.1 has no setup sentence.
  - Sol's v4 run passes the most. Sol is recommended.
  - Sol with v4 and `task-v1` fails D1 on only 3 slots, and passes D1 on all 10 hard
    slots.
  - **Limits:**
    - "Hard slots" are slot ids, defined from runs with the random selector. Under
      `task-v1` the same slots get other sections, so part of that gain is the selector's.
    - The stand-in grader passed only about a quarter of the items Chad passed on
      `v2-blind-1`, and it does not measure D2. These figures rank the models; they do not
      predict Chad's labels.
    - It is one draw per configuration.
- **Stage 1 (Qwen with `task-v1`).** Run a gives D1 13 against 14, which is inside the noise
  band, and overall 1 of 30. Run b is still generating, and the keep rule waits for it.

### November 28, 2026: Sol adopted; development labels next (Chad's decision)

- **Owner decision (Chad, November 28, 2026).** He chose "Sol; label 20 dev items
  (Recommended)".
  - GPT 5.6 Sol (`openai/gpt-5.6-sol`, medium reasoning) is the generator going forward.
  - The next step is a true measure of Sol with v4 and `task-v1`, from 20 development
    items Chad labels with the runbook steps.
- **Hosted model identity (assistant's call).** A labeled round needs purpose `corrected`.
  Generation required a model file hash for that purpose, and a hosted model has none.
  - `generate.check_assessed` now accepts a hosted config whose `model_identity` equals
    the provider model id.
  - Each attempt is already refused unless the provider reports that same model id
    (`ModelIdentityMismatch`).
  - Hosted runs stay development-only by the config rule. The assessed split still needs
    the later plan.
  - Test: `test_hosted_development_labels_need_only_the_provider_model_id`.
- **The collection:** `development-sol-coll-1`, with `config/run.hosted-sol-devcoll.local.json`
  (git-ignored). That is the Sol v4 config with purpose `corrected` and seed 2029, so its
  slots are apart from the 30 test slots (seed 2027) and from `development-v3-coll-1`
  (seed 2028).
  - It is one batch of 70 slots (`--max-batches 1`), which avoids the cross-batch overlap
    under `task-v1` found by the review.
  - Its spend is capped at $5 in its own ledger.
  - A cohort and a 20-item development assessment follow if it is ready (at least 50
    retained and at least 10 per category). Only the blind summary is read.
- **`development-sol-coll-1` ready.** It is one batch of 70 slots, with 59 retained, at
  least 10 per category. Its ledger spend is $3.32, and all hosted spend is $5.85 of the
  $15 cap.
  - Cohort `development-sol-cohort-1` (SHA-256 `2db1321f…`) is frozen, with 10 per
    category.
  - The assessment was created with `assessment create --assessment-id dev-sol-labels-1
    --cohort development-sol-cohort-1 --count 20 --seed 20261129`. It is a `development`
    assessment with 1 source and 20 items, pinned to `bonsai-rubric-v1`. Only its blind
    summary was read.
  - The steps are in `docs/LABELING-RUNBOOK.md`.

### November 28, 2026: Stage 1 result: `task-v1` with Qwen (keep rule)

- `development-v4-task-a` and `-b` (Qwen, v4, `task-v1`, the 30 test slots) were both
  complete and gated. Run b's gate dropped 5 items on verbatim quotes and 1 as a near
  duplicate.

  | 30 development slots, Qwen v4 | Overall pass | Without D2 | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | random selector (`development-v4-b`) | 2/30 | 12/30 | 14 | 23 | 5 | 8 | 2 | 5 |
  | `task-v1`, run a | 1/30 | 7/30 | 13 | 23 | 7 | 8 | 3 | 7 |
  | `task-v1`, run b | 4/30 | 11/30 | 15 | 24 | 5 | 7 | 1 | 7 |

- **With Qwen, the keep rule's target is not met.** D1 failures were 13 and 15, against 14;
  the rule needs at least 4 fewer in both runs. So the selector shows no D1 effect for
  Qwen.
- This does not undo the amendment (decision A, Chad's): the generator is now Sol. The
  selector's own effect on Sol is untested, because the Sol runs all used `task-v1` and no
  random-selector Sol control exists.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 28, 2026 | `task-v1` section selector (Qwen, v4) | Fewer D1 failures | v4 random: D1 14; overall 2 | D1 13, 15; overall 1, 4 | No D1 effect for Qwen; the selector stays under the amendment, with its effect on Sol untested |

### November 28, 2026: Sol development labels (measured)

- **Labels.** Chad labeled and froze `dev-sol-labels-1`: 20 development items written by
  GPT 5.6 Sol with v4 and `task-v1`, 0 unresolved, declared blind (frozen 01:26 UTC,
  November 29). After the freeze the assistant read `key.json` to join labels to items.
- **Result. Sol passes 10 of 20 overall (50%, 95% interval 27.2% to 72.8%).**
  - It is a development result, with seed 2029. It is not paired with v3's 6 of 20 on Qwen
    (another model, selector and seed), so it is not reported as a controlled improvement.

  | Sol v4 `task-v1`, 20 development items | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: |
  | Chad's failures | 3 | 3 | 1 | 2 | 0 | 4 |
  | 95% interval of the pass rate | 62.1–96.8% | 62.1–96.8% | 75.1–99.9% | 68.3–98.8% | 83.2–100% | 56.3–94.3% |

  - By category, the overall passes were:
    - `files_versions_troubleshooting` 0 of 4;
    - `bonsai_project_setup` 1 of 4;
    - `bonsai_modeling`, `ifc_data_and_materials` and `model_exploration` 3 of 4 each.
  - The target is at least 16 of 20.
- Next: the stand-in grader's agreement with these labels, and a local-only failure
  analysis (no note text recorded), to choose the next single prompt change on Sol.
- **Stand-in grader against these labels (diagnostic only).**

  | Stand-in vs Chad, 20 Sol items | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: |
  | Agreement | 19 | 12 | 19 | 18 | 20 | 17 |
  | Passes Chad passed (TPR) | 17/17 | 9/17 | 19/19 | 17/18 | 20/20 | 14/16 |
  | Fails Chad failed (TNR) | 2/3 | 3/3 | 0/1 | 1/2 | – | 3/4 |

  - On Sol's items it tracks Chad closely on every dimension except D2, where it fails 8
    items he passed.
  - Its overall pass is 3 of 20 against Chad's 10, and the gap is almost all D2.
- **Failure analysis (assistant's call; local only, no note text recorded).**
  - **Tips (4 items).** Each tip repeated something already in the item: the answer, the
    question's premise, `safety_info`, or a hotkey already in the steps. In all 4, D6 is
    the only failure.
  - **Unstated support (3 items).** The question or answer relied on something no section
    states: two features combined, a "where it ends up" section read as the action, or an
    outside add-on said to work (D1, D3, D4).
  - **Non-risks (3 items).** `safety_info` named something that is not a risk: a skipped
    step, a method the steps do not use, or a pick that one click undoes (D2).
  - **Section-capped (2 items),** L-008 and L-017. That is a selector issue, not a prompt
    one.
  - Estimated ceiling on these 20 with the prompt alone: 18. Without a tips fix: 14.
- **Ranked next changes (on v4):**
  1. Tips: a repeat is defined against the whole item, not just the steps, with a
     fallback to another offered section on the same task.
  2. Coverage: a "where it ends up" section, or two separately documented features, does
     not cover an action.
  3. `safety_info`: exclusions for things that are not risks.
  4. A claim that an outside add-on works with the stated versions is a fact that needs a
     section.

### November 28, 2026: Sol iteration begins (Chad's decisions)

- **Owner decisions (Chad, November 28, 2026).**
  - On the next change he chose "Tips vs whole item (Recommended)".
  - On the keep rule he chose "Grade without D2 (Recommended)". For Sol prompt changes on
    the 30 test slots, the stand-in grader's D1 and D3 to D6, and its overall pass leaving
    out D2, decide.
    - The margins are unchanged: the target dimension must improve by more than 3, and no
      other dimension may get more than 3 worse.
    - D2 changes are judged from Chad's labels.
  - On the budget he chose "Raise total to $40 (Recommended)".
    `config.HOSTED_MAX_TOTAL_USD` goes from $15 to $40. Per-run caps stay $5 for Sol and
    $1 for Luna.
- **Candidate: v5 = v4 + the tips rule** (`prompts/generator-v5.md`, `e0222605…`). Only the
  tips rule changes:
  - A tip must say something found nowhere else in the item (question, answer, steps,
    tools or safety), and a hotkey or route already named is not new.
  - If the cited sections leave nothing new, the tip comes from a note, limit or detail in
    another offered section on the same task, which is then cited.
  - It differs from the dropped C6: the steps are not restricted, and only the tip is
    checked against the finished item.
- **Runs (Sol, `task-v1`, the 30 test slots, seed 2027):**
  - `development-hosted-sol-v4-b`, a second v4 run for the noise band;
  - `development-hosted-sol-v5-a`, the candidate.
- **Both runs stopped on OpenRouter account credits (November 29, 01:37 UTC).**
  - Starting about two minutes in, OpenRouter refused requests with HTTP 402: "This request
    would exceed your available credits given your current in-flight requests", reason
    `in_flight_budget_exhausted`. That is the account balance, not this code's caps.
  - `development-hosted-sol-v4-b` is `incomplete`. 24 of 30 were valid initially and 2
    were recovered on retry. 4 slots were exhausted after 402s, so 26 items remain.
  - `development-hosted-sol-v5-a` was stopped by its own $5 run cap (exit 4) after 31
    refused requests. It has 11 items.
  - The ledger charges each refused request at its worst case, because it carries no usage
    ($2.11 and $4.38). The usage-based charges are only $1.27 and $0.50.
    - So the ledgers total $14.10, while the reported usage of every hosted run comes to
      about $7.62.
    - The rule worked as designed: no usage, worst-case charge. But it spent v5's cap on
      requests the provider refused.
  - Neither run is usable for the keep rule. Both are kept unchanged under `runs/`, never
    resumed or repaired, and the comparison reruns under new ids once the account has
    credits.
- **Owner decision (Chad, November 28, 2026).** Asked how to charge a refused request, he
  chose "$0 for 402/429 refusals (Recommended)".
  - `hosted.REFUSED_CODES = (402, 429)`. A response whose body is an error with one of
    these integer codes, and no usage, settles at $0 with basis `refused` and its status
    code.
  - Any other response without usage stays at its worst case: timeouts, transport
    failures, 5xx, and a refusal whose code is not an integer.
  - Tests: `test_a_refused_request_settles_at_zero` and `test_other_errors_stay_at_worst_case`.
  - The existing ledgers are left unchanged. They overstate the spend, which is safe:
    $14.10 counted against the $40 total.
- **Waiting on:** Chad adding OpenRouter credits (his action). Then `development-hosted-sol-v4-c`
  and `development-hosted-sol-v5-b` rerun the comparison.

### November 28, 2026: Sol v5 (tips rule) dropped by the keep rule

- The two reruns were both 30 of 30 valid initially, with 0 retries, 0 exhausted and 0
  unknown outcomes.
  - Their gates are not yet run: the local embedding server was down.
  - Ledger spend was $1.40 each (all on reported usage). All hosted ledgers total $16.90
    against the $40 cap, overstated by the earlier refusals.

  | 30 test slots, Sol, `task-v1` | Overall pass | Without D2 | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v4, run a | 13/30 | 21/30 | 3 | 12 | 1 | 2 | 1 | 4 |
  | v4, run c | 15/30 | 20/30 | 5 | 10 | 1 | 2 | 0 | 3 |
  | v5 (tips rule), run b | 11/30 | 19/30 | 6 | 13 | 2 | 2 | 0 | 5 |

- **Dropped.** Its target D6 is 5 against 4 and 3, so it did not improve. The overall pass
  without D2 is 19 against 21 and 20, and D1 is 6 against 3 and 5. The candidate is kept
  as `runs/development-hosted-sol-v5-b/prompt.md` (`e0222605…`), and
  `prompts/generator-v5.md` is removed.
- **The instrument limits what the keep rule can see (assistant's reading).**
  - With Sol on v4, the stand-in grader finds only 3 to 5 failures per dimension on the
    30 test slots, outside D2. The two v4 runs differ by up to 2 on each.
  - The keep rule asks a target to improve by more than 3, so on D1, D3, D4, D5 and D6 it
    cannot show any change smaller than the whole failure count.
  - Chad's labels put Sol at 10 of 20, and its failures are spread thinly across the
    dimensions. A real gain of 2 or 3 items is below what this grader can resolve on 30
    slots.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 28, 2026 | v5: tips checked against the whole item (Sol) | Fewer D6 failures | v4 (runs a, c): D6 4, 3; without D2 21, 20 | D6 5; without D2 19 | Dropped: no D6 gain; the keep rule cannot resolve small gains here |

### November 28, 2026: paired retest on the labeled slots (Chad's decision)

- **Full verification suite.** With no local model loaded: `uv lock --check`, ruff check
  and ruff format pass, and pytest passes 2,118 tests. That includes
  `test_recorded_evidence_freezes_after_the_void_on_a_scratch_copy`, which failed earlier
  only because a live run was writing to `runs/`.
- **Owner decision (Chad, November 28, 2026).** Asked how to test Sol's prompt changes, he
  chose "Paired retest on labeled slots (Recommended)".
  - Each candidate reruns the 70-slot plan that `dev-sol-labels-1` was drawn from: batch 1
    of `development-sol-coll-1`, batch seed `754518932917970445`, the same slots, setups
    and `task-v1` sections.
  - Only the 20 labeled slots are graded blind. Chad's labels are the "before" for v4.
- **Method (assistant's calls).**
  - A v4 control rerun on the same plan measures how many of Chad's failures disappear
    just by regenerating. A candidate is judged against that control, not against the
    labels alone.
  - The stand-in grades the original labeled items, the control and the candidate, so
    every comparison stays inside one instrument. Chad's labels show which slots failed
    and on which dimension.
  - D2 is reported but does not decide, because the grader agreed with Chad on 12 of 20
    there.
  - These runs are purpose `smoke` (diagnostics) and are not gated, because the embedding
    server was down. The gate does not affect what is graded.
- **Runs:** `development-paired-sol-v4-a` (v4) and `development-paired-sol-v5-a` (v5, the
  tips rule, `e0222605…`, retested under this method).
- **Result: v5 (tips rule) dropped, confirmed by the paired retest.** Both reruns were 70
  of 70 valid initially, with 0 exhausted and 0 unknown outcomes. All 20 labeled slots got
  the labeled items' exact offered sections. Spend was $3.30 and $3.36.

  | 20 labeled slots, stand-in grader | Pass without D2 | Overall | D1 | D2 | D3 | D4 | D5 | D6 | Chad's passes still passing (without D2) | Chad's failures now passing (without D2) |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | original v4 items | 11 | 3 | 2 | 11 | 0 | 2 | 0 | 5 | 7/10 | 4/10 |
  | v4 rerun (control) | 13 | 8 | 2 | 8 | 0 | 0 | 0 | 6 | 8/10 | 5/10 |
  | v5, tips rule | 10 | 5 | 1 | 9 | 1 | 0 | 0 | 9 | 4/10 | 6/10 |

  - D6 failures rose to 9, against 5 and 6 for the two v4 draws. v5 fixed 1 of Chad's 4 D6
    failures (L-020) but broke tips on slots that had passed.
  - The two v4 draws differ by 2 on the pass without D2, which is the noise band for this
    method.
  - `prompts/generator-v5.md` is removed again. The candidate stays as the runs'
    `prompt.md`.
- **Decision rule for this method (assistant's call).** A candidate is kept if, on the 20
  labeled slots, all of these hold:
  - its pass without D2 beats the v4 control by more than 2;
  - its target dimension has fewer failures than both v4 draws;
  - no other dimension has more than 2 more failures than the control.
- **Next candidate: v6 = v4 + the coverage rule** (`prompts/generator-v6.md`), run as
  `development-paired-sol-v6-a`. Two sentences are added to the first rule:
  - A section that only shows where something ends up, or how to check it, does not
    document the action, and two separately documented features do not show that one
    works on the other's result.
  - Such a part is left out of the question, or the answer says the documentation does
    not describe it and names a route.
  - Target: D1 on L-001 and L-014.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 28, 2026 | v5 tips rule, paired retest (Sol) | Fewer D6 failures on Chad's failed slots | v4 draws: pass without D2 11, 13; D6 5, 6 | Pass without D2 10; D6 9 | Dropped (confirmed) |

### November 28, 2026: v6 (coverage rule) dropped by the paired retest

- `development-paired-sol-v6-a` was 70 of 70 valid initially, with 0 exhausted and 0
  unknown outcomes. Spend was $3.35, and the hosted ledgers total $26.91 against the $40
  cap (overstated by the earlier refusals).

  | 20 labeled slots, stand-in grader | Pass without D2 | Overall | D1 | D2 | D3 | D4 | D5 | D6 | Chad's passes still passing | Chad's failures now passing |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | original v4 items | 11 | 3 | 2 | 11 | 0 | 2 | 0 | 5 | 7/10 | 4/10 |
  | v4 rerun (control) | 13 | 8 | 2 | 8 | 0 | 0 | 0 | 6 | 8/10 | 5/10 |
  | v6, coverage rule | 13 | 6 | 1 | 10 | 1 | 1 | 0 | 5 | 6/10 | 7/10 |

- **Dropped.** Its target D1 has fewer failures than both v4 draws (1 against 2 and 2),
  but its pass without D2 equals the control (13), short of the "more than 2" margin.
  - It turned 7 of Chad's 10 failures into passes, against 5 for the control. But only 6
    of his 10 passes still passed, against 8.
  - The candidate stays as the run's `prompt.md` (`b2f12528…`), and
    `prompts/generator-v6.md` is removed.
- **What two candidates show.** On 20 slots, one small change moves the net count by about
  ±2, which equals the run-to-run noise. Fixes on failed slots come with about the same
  number of new failures on passing slots.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 28, 2026 | v6 coverage rule, paired retest (Sol) | Fewer D1 failures on Chad's failed slots | v4 draws: pass without D2 11, 13; D1 2, 2 | Pass without D2 13; D1 1 | Dropped: target met, net unchanged |

### November 28, 2026: paired labels for v7 (Chad's decision)

- **Owner decision (Chad, November 28, 2026).** Asked how to continue after two candidates
  landed inside the noise, he chose "You label the paired items (Recommended)".
  - The next change is labeled by Chad on the same 20 slots as `dev-sol-labels-1`.
  - His before-and-after labels on identical slots are the measure, and they are the only
    way to measure D2.
- **Candidate: v7 = v4 + the `safety_info` non-risks rule** (`prompts/generator-v7.md`,
  `74ec244a…`). One sentence follows the read-only sentence of the safety rule:
  - a skipped or unfinished step, a method or option the steps do not use, or a wrong pick
    that one more click undoes is not a risk;
  - name harm the steps can do to the model or the user's work, with its precaution.
  - Target: D2 (Chad failed 3 of 20 there).
- **Paired selection (assistant's call; code).** `assessment create --match-slots-of
  ASSESSMENT` selects, from each source cohort, exactly the items on the slots the named
  assessment selected (selection `matched-slots-v1`).
  - `--count` must equal that number of slots, and exclusions are refused.
  - A slot with no retained item is a shortfall, refused and never padded.
  - The pairing is pinned by the named assessment's seal, and `load_assessment`
    re-derives it.
  - Tests:
    - `test_matched_selection_takes_exactly_the_same_slots`;
    - `test_matched_selection_usage_rules`;
    - `test_matched_shortfall_is_refused_never_padded`;
    - `test_a_changed_matched_assessment_invalidates_the_pairing`.
  - A mutation that ignores the slots fails 3 tests. The pin re-check is a second guard
    behind the seal check, which a changed manifest already fails.
- **The collection:** `development-sol-v7-coll-1`, with v7, seed 2029 and one batch. That
  reproduces the plan, slots and `task-v1` sections of `development-sol-coll-1`.
  - It needs the local embedding server for its gate.
  - Then cohort `development-sol-v7-cohort-1` and assessment `dev-sol-v7-labels-1`, with
    `--match-slots-of dev-sol-labels-1 --count 20`.
- **Disclosed limit:** Chad has seen these slots' questions in their v4 form, so the second
  labeling is not blind to the topic. It stays blind to the prompt version and the run.
- **`development-sol-v7-coll-1` ready.** 70 of 70 were valid initially, with 0 exhausted
  and 0 unknown outcomes, and 58 were retained. Its batch seed equals the labeled batch's.
  - All 20 labeled slots were retained, with identical offered sections. Spend was $3.55,
    and all hosted ledgers total $30.46 against the $40 cap.
  - Cohort `development-sol-v7-cohort-1` (`86cfe4e2…`, 10 per category) is frozen.
    Because the cohort draws by a seed from the collection id, it does not hold 2 of the
    20 slots: `model_exploration-012` (L-010, which Chad passed) and
    `bonsai_project_setup-004` (L-017, which he failed on D2). The first create refused
    them as a shortfall.
- **Allowed missing slots (assistant's call; code).**
  - `--allow-missing-slots`, with `--match-slots-of` and one cohort only, records the
    slots the cohort lacks in `selection.missing_slots`, instead of refusing them.
  - A matched count is the number of slots present, not a multiple of 5. Load re-derives
    it and refuses if the missing set changes.
  - Test: `test_allowed_missing_slots_are_recorded_and_re_derived`.
- **`dev-sol-v7-labels-1` created** with `--cohort development-sol-v7-cohort-1 --count 18
  --seed 20261129-v7 --match-slots-of dev-sol-labels-1 --allow-missing-slots`. It is a
  `development` assessment, pinned to `bonsai-rubric-v1`, and only its blind summary was
  read.
  - The comparison is on those 18 slots, where v4 passed 9 by Chad's labels.

### November 29, 2026: v7 paired labels (measured)

- **Labels.** Chad labeled and froze `dev-sol-v7-labels-1`: 18 items, 0 unresolved,
  declared blind. Before freezing he corrected L-001 to L-005 himself with `label --amend
  --supersedes`. The join to slots used `key.json` after the freeze.
- **Paired result on the same 18 slots (Chad's labels both times):**

  | 18 paired slots, Sol, `task-v1` | Overall pass | 95% interval | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v4 (`dev-sol-labels-1`) | 9/18 | 26–74% | 3 | 2 | 1 | 2 | 0 | 4 |
  | v7, `safety_info` non-risks (`dev-sol-v7-labels-1`) | 12/18 | 41–87% | 2 | 0 | 0 | 2 | 1 | 3 |

  - 5 slots went from failing to passing, and 2 from passing to failing.
  - Its target D2 went from 2 failures to 0: both D2 failures were fixed, and no slot
    began failing D2.
  - The other dimensions moved by one slot each way: D1 +2/−1, D3 +1/−0, D4 +1/−1,
    D5 +0/−1, D6 +2/−1.
- **Reading (assistant's call).**
  - The overall gain of 3 is the same size as the change that merely regenerating v4
    produced under the stand-in grader on these slots: 5 fixed and 2 broken out of 10
    each. So the overall gain cannot be separated from regeneration noise without Chad's
    labels on a v4 rerun.
  - The D2 result is specific to the change's target. That supports v7, but on 2 slots.
- **Owner decision (Chad, November 29, 2026).** He chose "Keep v7 as the new base
  (Recommended)".
  - v7 (`prompts/generator-v7.md`, `74ec244a…`) is the last kept prompt, and the next
    changes build on it.
  - Disclosed: the overall +3 is within the regeneration noise seen on these slots. The D2
    fix is the specific effect.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 29, 2026 | v7: `safety_info` non-risks rule (Sol, paired labels) | Fewer D2 failures | v4 on 18 slots: overall 9; D2 2 | Overall 12; D2 0 | Kept (Chad); overall gain within regeneration noise |

### November 29, 2026: v8 (two tips) pre-registered

- **Why this change (assistant's analysis of Chad's frozen `dev-sol-v7-labels-1` labels).**
  - 6 of v7's 18 paired slots fail. Three fail only D6: their tip repeats the steps, and
    two of those three have one tip only.
  - The outside-claims rule proposed earlier targets a slot that fails only D4 and a slot
    that fails D1 and D4. It could reach at most 13 of 18.
  - D6 passes when any one tip is specific and new (rubric, borderline note 1). So asking
    for more than one tip, each of a different kind, gives each item more chances to pass.
- **Owner decision (Chad, November 29, 2026).** He chose "Two tips, different kinds
  (Recommended)" for v8. On the budget he chose "Run 2 rounds, decide later
  (Recommended)": the remaining cap is used for development rounds, and the assessed
  stage will need a cap raise, asked before it starts.
- **Candidate: v8 = v7 + one change to the tips rule** (`prompts/generator-v8.md`,
  `c5a9f78d…`).
  - It asks for two or three tips specific to the task, each of a different kind (when to
    use it, what to watch for, a faster route the sections show), and none that the steps
    already say. v7 asked for at least one.
  - It differs from the dropped Sol v5 tips rule, which checked each tip against the whole
    item and took a tip from another offered section when the cited ones had nothing new.
- **The round:** collection `development-sol-v8-coll-1` (v8, seed 2029, one batch), cohort
  `development-sol-v8-cohort-1`, and assessment `dev-sol-v8-labels-1` with
  `--match-slots-of dev-sol-labels-1 --allow-missing-slots`. Chad labels it.
- **Keep condition (written before the run).** Compared on the slots both `dev-sol-v7-labels-1`
  and `dev-sol-v8-labels-1` hold:
  - D6 failures fall (v7 has 3 on its 18 slots);
  - overall passes are not lower than v7's on those slots;
  - no other dimension has more than 1 more failure than v7.
  - Disclosed: on about 18 slots, gains of 3 or fewer are within the regeneration noise
    seen so far. The cohort draws by a seed from the collection id, so it may hold a
    different subset of the 20 labeled slots than v7's cohort.

- **`development-sol-v8-coll-1` ready.** 70 of 70 were valid initially, with 0 exhausted
  and 0 unknown outcomes, and 62 were retained. Spend was $3.62, and all hosted ledgers
  total $34.07 against the $40 cap.
  - Cohort `development-sol-v8-cohort-1` (`0fd4151e…`, 10 per category) is frozen. All 20
    labeled slots passed the gate, but the cohort's seeded draw does not hold 4 of them:
    `bonsai_project_setup-004`, `files_versions_troubleshooting-013`,
    `ifc_data_and_materials-006` and `model_exploration-014`.
  - Assessment `dev-sol-v8-labels-1` holds the other 16 (`--count 16`, seed
    `20261129-v8`), with the 4 recorded as missing slots. 15 slots are common to it and
    `dev-sol-v7-labels-1`; the keep condition is read on those.

### November 29, 2026: v8 paired labels (measured)

- Chad labeled and froze `dev-sol-v8-labels-1` (16 items, 0 unresolved). On the 15 slots
  it shares with `dev-sol-v7-labels-1` (Chad's labels; D2 included):

  | 15 common paired slots, Sol, `task-v1` | Overall pass | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v4 (`dev-sol-labels-1`) | 8/15 | 2 | 2 | 0 | 1 | 0 | 3 |
  | v7 (`dev-sol-v7-labels-1`) | 10/15 | 2 | 0 | 0 | 2 | 1 | 2 |
  | v8, two tips (`dev-sol-v8-labels-1`) | 7/15 | 3 | 2 | 0 | 2 | 3 | 0 |

  - On all 16 of its slots v8 passed 8, with 0 D6 failures (v4 on the same 16: 9 passed,
    3 D6 failures).
  - Its target D6 went from 2 failures to 0 on the common slots. Both were fixed, and no
    slot began failing D6.
  - Overall fell from 10 to 7. New failures: D5 on 2 slots, D2 on 2 and D1 on 1. Chad's
    reasons for them concern context prerequisites, safety risks and answer parts, not
    the tips (assistant's reading).
- **Keep condition: not met.** Overall is lower than v7's (7 against 10), and D5 and D2
  each have 2 more failures than v7, past the +1 allowed.
- Spend: all hosted ledgers total $34.07 against the $40 cap; one more round fits.

- **Owner decision (Chad, November 29, 2026).** After the results he wrote: "I wonder if
  the criteria are too complex to answer all at once. The answers are alot for all the
  pieces to align. Even for me." On the assistant's proposal of a one-task rule on v7, he
  answered: "Yes. Let's go to one-task."
  - v8 is dropped, as the keep rule says. v7 stays the last kept prompt. The candidate is
    kept as `runs/development-sol-v8-coll-1-b01/prompt.md` (`c5a9f78d…`), and
    `prompts/generator-v8.md` is removed.
  - Reading (assistant's call): v7 passes each dimension on 87–100% of the common slots,
    but an item passes only if all six do, so overall is about the product (about 61%,
    observed 10/15). All three of v8's D1 failures were a part of the question left
    unanswered.

### November 29, 2026: v9 (one task per question) pre-registered

- **Candidate: v9 = v7 + one change to the first rule** (`prompts/generator-v9.md`,
  `a13b4ba6…`). v7 allowed several parts when the sections covered every part; v9 asks
  about one task with one result the user wants, not several tasks or a task and its
  background. It differs from v3's C1, which limited each item to one task per section,
  not the question to one task.
- **The round:** collection `development-sol-v9-coll-1` (v9, seed 2029, one batch), cohort
  `development-sol-v9-cohort-1`, and assessment `dev-sol-v9-labels-1` with
  `--match-slots-of dev-sol-labels-1 --allow-missing-slots`. Chad labels it.
- **Keep condition (written before the run).** Compared on the slots both
  `dev-sol-v7-labels-1` and `dev-sol-v9-labels-1` hold:
  - D1 failures fall;
  - overall passes are not lower than v7's on those slots;
  - no other dimension has more than 1 more failure than v7.
  - Disclosed: gains or losses of about 3 slots are within the regeneration noise seen so
    far. The slot plan is fixed, so a one-task question may be narrower than the slot's
    earlier question on the same sections.

- **`development-sol-v9-coll-1` ready.** 70 of 70 were valid initially, with 0 exhausted
  and 0 unknown outcomes, and 59 were retained. Spend was $3.36. All hosted ledgers total
  $37.43 against the $40 cap. This was the last charge to the current key.
  - Cohort `development-sol-v9-cohort-1` (`8e5f2e2f…`, 10 per category) is frozen. All 20
    labeled slots passed the gate, but the cohort's seeded draw does not hold 4 of them:
    `bonsai_modeling-007`, `bonsai_project_setup-011`, `model_exploration-004` and
    `model_exploration-008`.
  - Assessment `dev-sol-v9-labels-1` holds the other 16 (`--count 16`, seed
    `20261129-v9`). 14 slots are common to it and `dev-sol-v7-labels-1`; the keep
    condition is read on those.

### November 29, 2026: v9 paired labels (measured)

- Chad labeled and froze `dev-sol-v9-labels-1` (16 items, 0 unresolved). On the 14 slots
  it shares with `dev-sol-v7-labels-1` (Chad's labels; D2 included):

  | 14 common paired slots, Sol, `task-v1` | Overall pass | 95% interval | D1 | D2 | D3 | D4 | D5 | D6 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | v4 (`dev-sol-labels-1`) | 6/14 | 17.7–71.1% | 3 | 2 | 1 | 2 | 0 | 3 |
  | v7 (`dev-sol-v7-labels-1`) | 9/14 | 35.1–87.2% | 2 | 0 | 0 | 2 | 1 | 2 |
  | v9, one task per question (`dev-sol-v9-labels-1`) | 11/14 | 49.2–95.3% | 1 | 1 | 1 | 1 | 1 | 0 |

  - On all 16 of its slots v9 passed 13 (81.3%, 54.4% to 96.0%). v4 passed 7 of the same
    16.
  - Its target D1 went from 2 failures to 1. Two slots began failing: one on D2 and one on
    D1, D3 and D4 together, whose answer used a workflow specific to the schema that the
    sections do not support (assistant's reading of Chad's reasons).
- **Keep condition: met.** D1 failures fell (2 to 1), overall is not lower (11 against 9),
  and no other dimension has more than 1 more failure than v7 (D2 and D3 each +1).
- **Disclosed.** A gain of 2 on 14 slots is within the regeneration noise seen so far, and
  the intervals overlap widely. This is a development result with paired slots. It is
  not assessed evidence and not a course result. No assessed run of v9 exists, and none
  can be run without a new budget.
- **Owner decision (Chad, November 29, 2026).** He chose "Keep v9 (Recommended)". v9
  (`prompts/generator-v9.md`, `a13b4ba6…`) is the final kept prompt of MP1, a development
  result only: it was never run on the assessed split.

| Date | Change | Hypothesis | Before | After | Decision |
| --- | --- | --- | --- | --- | --- |
| Nov 29, 2026 | v9: one task per question (Sol, paired labels) | Fewer D1 failures from unanswered parts | v7 on 14 slots: overall 9; D1 2 | Overall 11; D1 1; own 16 slots 13/16 | Kept (Chad); development only, within regeneration noise |

### November 29, 2026: wrap-up; B9 and B10 built (Chad's decisions; assistant's calls)

- **Owner constraints (Chad, November 29, 2026).**
  - "The big issues are, I can't spend anymore money on this, and time is running out."
  - "If we need to do more runs we will have to figure out a way to not use the current
    API key." He allowed v9 as the last charge to it ("Run v9 on it, last time").
  - MP1 is due within 24 hours ("Within 24 hours").
  - On a generate-then-check-and-revise pipeline: "The pipeline change will come when we do
    the harness engineering project." MP1 stays prompt-only.
- **Departure from the November 28 amendment (recorded, not a threshold change).** The
  amendment's assessed stage was never run: a Sol baseline regenerated with v1.1 and a
  Sol corrected arm on the assessed split, judged by a hosted Opus judge. There is no
  money or time for it. So the course evidence stays the two pre-registered assessed
  comparisons already measured with the local generator and the local judge:
  `b8-blind-1` (v1.2, the one targeted Phase B change) and `v2-blind-1` (the v2 rewrite).
  Both are reported as measured, and neither meets the targets. The Sol rounds (v4 to v9)
  are development diagnostics only and are never presented as assessed evidence.
- **B9 (assistant's call; code).** `bonsai-help analysis` writes, once, the five charts
  and their data table for an arm assessment, from the verified loaders and Chad's frozen
  labels: overall pass per arm, failures by category and dimension, human/judge agreement
  (titled "Phase A not met; not calibration"), category distribution after the gate, and
  failures per dimension before and after. Every rate is a count with its n and an exact
  95% interval. `--trail` adds a development chart marked diagnostic. The data table holds
  blind id, arm, category, slot and the six decisions per item, never notes or item text.
  It needs the `analysis` extra (`uv run --locked --extra analysis`). Tests:
  `tests/test_analysis.py`, including that exactly 0.80 reduction does not pass and that
  an unresolved decision is refused.
  - `b9-b8` reproduces the B8 record: baseline 0/20, corrected 3/20, ratio 0.15.
    A trial on `v2-blind-1` reproduces the v2 record: 0/20, 2/20, ratio 0.10.
- **B10 export (assistant's call; code).** `bonsai-help export-submission` writes the
  curated set into `submission/`, once, from `config/submission.json`: datasets and traces
  for every retained item of each arm's collection, gate figures per batch, Chad's labels
  (decisions only, never notes), the judge's decisions and reasons, the B9 charts and a
  SHA-256 manifest. Fields are whitelisted: no model names or hashes, endpoints, credential
  sources, raw completions or judge inputs. A scan for home paths, mount paths, IP
  addresses, `localhost` and credential-file names refuses the whole export on one hit;
  the pinned docs' placeholder paths (`/Users/{YOUR_USER}/`) are allowed. Tests:
  `tests/test_submission.py`.
- **Iteration log.** `docs/ITERATION-LOG.md` gathers every prompt change from this log
  into one table, with assessed and development rows marked apart.

## Open items (not yet decided)

| ID | Item | Plan default (applies until Chad decides) |
| --- | --- | --- |
| O-2 | Confirm the five categories in plan §5 | Use them as proposed: `bonsai_project_setup`, `bonsai_modeling`, `ifc_data_and_materials`, `model_exploration`, `files_versions_troubleshooting` |
| O-6 | Recheck the Unit 5 Module 2 exercises and the Unit 7 and Unit 8 Module 1 notebooks when they are published | Recheck at B4 and before B10 |
| O-7 | Distribution reference for category balance | Uniform 20% target; asked of the instructor (November 23) |
| O-8 | Repository name `mp1-bonsai-help-chatbot` names the chatbot, which moved to Mini Project 4 | Keep the name until Chad decides |

## Amendment rule

Any change to a course threshold or criterion is a new dated entry here, with its
reason. Original criteria are preserved; nothing is weakened silently.
