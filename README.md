<a href="https://custodia-admin.github.io/Portfolio/">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/flow-phone.svg">
    <img src="assets/flow-wide.svg" width="100%" alt="Federico Brooks. Privacy-minded, AI-native product director and builder. Founder of Custodia, Sentinel and idgraph. Dots, each a request to use one person's data, first meet four switches: marketing, personalization, analytics and AI training. Those with a yes split again and meet the policy's rules on region, age and interests. Some pass and some are turned away.">
  </picture>
</a>

<sub>Each dot is a request to use one person's data. The people are made up, but the decisions are real: Open Policy Agent runs 400 of them through <a href="policy/header.rego">this Rego policy</a>, and <a href="draw/header.py">a script</a> draws the result.</sub>

I work on the systems that decide what a company may do with a person's data: consent, preferences, policy and identity. I also build my own products. This page covers how they work.

**[Portfolio](https://custodia-admin.github.io/Portfolio/)** &nbsp;·&nbsp; **[Résumé](https://custodia-admin.github.io/Portfolio/Federico%20Brooks%20-%20Resume%20-%202026.pdf)** &nbsp;·&nbsp; **[LinkedIn](https://www.linkedin.com/in/federico-brooks)** &nbsp;·&nbsp; **[Email](mailto:federico.alan.brooks@gmail.com)**

## The agent pipeline I build with

I run coding agents on models from three companies through one pipeline, from brief to release. They have merged more than 1,600 changes since October 2026.

<a href="https://custodia-admin.github.io/Portfolio/#process">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/pipeline-phone.webp">
    <img src="assets/pipeline-wide.webp" width="100%" alt="The pipeline from my portfolio: Brief, Design, Build, Test, Review, Buyer panel, Staging, Release. A speed claim nobody can check is caught at the buyer panel, and the Brief step gets a new check.">
  </picture>
</a>

- **Every late catch becomes an earlier check.** In the clip, the buyer panel rejects a speed claim it can't reproduce. From then on, a brief has to name the setup behind every published number.
- **The buyer panel** is five agents playing security, marketing, data engineering, procurement and a competitor evaluation. They install the release, try to use it and vote on whether they would pay for a pilot. It's a simulation for finding problems, so I don't count it as demand.
- **Consent and health data get harder tests.** Generated histories of opt-ins and opt-outs run in different orders, because the bugs hide in the order. Three failed reviews send the design back to the start.
- **Tests go wherever there's room.** Jobs fill 28 slots on four servers at home, then overflow to Alibaba Cloud and then AWS, under a daily spending limit. That has used more than 33,000 throwaway machines since October, at an estimated 3 cents each. Half are ready within 80 seconds.

**[Send a problem through it](https://custodia-admin.github.io/Portfolio/#process)**

## idgraph

A self-hosted identity graph for retailers that also fill prescriptions. It works out which loyalty, till, app and web records belong to the same person, and which people share a home.

<a href="https://idgraph.app">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/idgraph-phone.svg">
    <img src="assets/idgraph-wide.svg" width="100%" alt="idgraph linking twelve made-up records, such as a loyalty card, a store register and a TV sign-in, to two people, Aurora and Rick Sato, and to their household. When Aurora buys a TV at the store, the whole household leaves the TV ad audience. Her pharmacy record is kept apart, with no links.">
  </picture>
</a>

<sub>A made-up household from the demo. Aurora buys a TV at the register, so the next TV ad file leaves out her whole home. Her pharmacy record has no links.</sub>

- **Matching:** exact identifiers match on keyed HMAC tokens. Less certain pairs get a Fellegi–Sunter-style log-odds score, and the ones in the grey zone go to a person to decide.
- **Shared values:** a till login like `register104@store.com` can glue thousands of strangers together. idgraph looks at how many records share a value, and at the entropy of the names and birth dates behind it, then sets it aside.
- **Bad merges:** when a weak link joins two groups of records, a weighted Stoer–Wagner min-cut finds where to split them. Merges can be explained and undone.
- **Health data:** it's designed to route pharmacy and clinic records to a separate restricted store before matching starts.
- **For agents:** an MCP server lets them resolve a record or ask why two were joined, inside the retailer's own network.

It's at an early stage, before its first paying customer.

**[Try the demo](https://idgraph.app)** &nbsp;·&nbsp; **[Read the docs](https://idgraph.app/docs)**

## Sentinel

AI for offices that can't send their files to a cloud model. The models, the search index and the records all sit on one computer in the customer's building. I build it at [Custodia](https://custodia-privacy.com/).

### Sentinel EMR

Everything a clinical practice runs on, on its own server. It's in clinical use.

<a href="https://sentinel-emr.io/"><img src="assets/sentinel-emr.webp" width="100%" alt="Sentinel EMR home page: the week's sessions, items that need attention, the Troi assistant, to-dos and a billing chart"></a>

<table>
<tr><td width="50%" valign="top"><a href="assets/emr-schedule.webp"><img src="assets/emr-schedule.webp" width="100%" alt="Sentinel EMR week calendar with two booking requests waiting for approval"></a><br><sub>Scheduling, with requests to approve</sub></td><td width="50%" valign="top"><a href="assets/emr-note.webp"><img src="assets/emr-note.webp" width="100%" alt="Sentinel EMR note editor showing an unsigned AI-generated draft"></a><br><sub>An AI draft, waiting for review and a signature</sub></td></tr>
<tr><td width="50%" valign="top"><a href="assets/emr-client.webp"><img src="assets/emr-client.webp" width="100%" alt="Sentinel EMR client record with upcoming session, notes and balance"></a><br><sub>The client record</sub></td><td width="50%" valign="top"><a href="assets/emr-documents.webp"><img src="assets/emr-documents.webp" width="100%" alt="Sentinel EMR documents page with two consent forms awaiting signature"></a><br><sub>Documents out for signature</sub></td></tr>
<tr><td width="50%" valign="top"><a href="assets/emr-billing.webp"><img src="assets/emr-billing.webp" width="100%" alt="Sentinel EMR billing page with totals and a list of charges"></a><br><sub>Invoices and payments</sub></td><td width="50%" valign="top"><a href="assets/emr-branding.webp"><img src="assets/emr-branding.webp" width="100%" alt="Sentinel EMR appearance settings with a live preview and theme presets"></a><br><sub>Themes built from one brand color</sub></td></tr>
</table>

<sub>The current build, with a fictional practice. Click a screen to enlarge it.</sub>

- **Booking and calendar:** clients request a time and the clinician approves it. Sentinel can read busy times from outside calendars, and it drops titles, guests and places as it reads the file.
- **Video visits:** self-hosted Jitsi. Every guest waits in a lobby until the host lets them in, even if they arrive first. That took a custom Prosody module, because stock Jitsi only turns the lobby on by hand.
- **Notes:** with consent, a session is transcribed and drafted by local models. A second check compares the draft with the transcript using plain string matching, with no model involved, and flags lines to review. In our tests the model wrote "no risk" when risk had never come up. The clinician edits and signs, and the note is locked as a PDF.
- **Troi, the assistant:** when you ask about a client, the model never writes the answer you see. It picks numbered sentences from the notes, and Sentinel shows the stored sentence in quotes. Anything it can't match is dropped.
- **Paperwork:** intake forms, a client portal, and document signing built in.
- **Billing:** invoices, receipts and payment tracking, with Stripe if the practice wants it.
- **Audit:** a hash-chained, append-only log, and optional security keys for sign-in.

### Also on Sentinel

- **[Sentinel Vault](https://sentinel-vault.io/)** answers questions about wills, trusts and other family papers. Every line cites a page, and each quote is checked word for word against that page before it's shown. It also works out which version of a document was in force on a given date. It's a working demo, with no customers yet.
- **Sentinel Workspace** brings the same base to law firms and consultancies: projects, companies, conflict checks, and Word, Excel and PowerPoint files edited in the browser. It's in development.

## pagebolt.dev

A browser API for people and agents: screenshots, PDFs, automation and narrated demo videos. Agents reach it through [pagebolt-mcp](https://github.com/Custodia-Admin/pagebolt-mcp), over HTTP or stdio.

<a href="https://custodia-admin.github.io/Portfolio/assets/pagebolt-tour.mp4"><img src="assets/pagebolt-demo.webp" width="100%" alt="A narrated pagebolt tour of my portfolio. It highlights the consent switches, turns advertising off, points at the policy rule that blocks a betting offer, changes one answer so the decision flips, then opens the agent view. The spoken words appear underneath."></a>

**[▶ Play it with sound](https://custodia-admin.github.io/Portfolio/assets/pagebolt-tour.mp4)**

<sub>pagebolt.dev recorded this tour of my portfolio from one API call. The voice, music, highlights, notes, cursor, title cards and browser frame are all options in the request. I added the waveform and captions here because images on GitHub are silent.</sub>

Each step is a small JSON object, and the voice is timed to start with it:

```json
{
  "action": "highlight",
  "selector": "#rego",
  "style": "glide",
  "label": "So this rule says no",
  "narration": "So this rule says no."
}
```

- **Pages as text:** `observe_page` turns a page into a numbered list of controls with roles, names and selectors, so an agent can act without reading a screenshot. This is part of what it returns for my portfolio:

  ```html
  [7]<button>Agent view</button>
  [8]<button>Pause</button>
  [12]<switch>AI training</switch>
  ```

- **Agent runs you can replay:** `import_agent_trace` converts a browser-use or page-agent run into a fixed sequence, so the next run doesn't need a model.
- **Narration that stays in sync:** the recorder scrolls, waits for the layout to settle and measures first. The voice starts on the first frame where the step is visible. If the voice runs long, the picture waits. The audio is never stretched.

<a href="https://www.npmjs.com/package/pagebolt-mcp">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/downloads-phone.svg">
    <img src="assets/downloads-wide.svg" width="100%" alt="Weekly npm downloads of pagebolt-mcp since February 2026, updated every day.">
  </picture>
</a>

## Velo

Indoor cycling through real places, in the browser, on your own smart trainer. There's no account, subscription or map token.

<a href="https://velo-trainer.pages.dev"><img src="assets/velo-perugia.jpg" width="100%" alt="Velo: riding along the Tiber river park in Perugia at golden hour, with speed, power and gradient on screen"></a>

Velo started as a fork of [GlobeRide](https://github.com/masonwyatt23/globeride) by Mason Wyatt, which provides the trainer control, physics and FIT export. About 690 commits later, it has its own renderer, its own maps and a new interface.

- **19 real places, 1 to 10 MB each.** A bake pipeline turns OpenStreetMap and open elevation data into terrain, roads, water, buildings, bridges and trees. It has no npm dependencies and reads GeoTIFF itself. Worlds are checked by hash, and once downloaded they work offline.
- **Its own three.js renderer** replaces the Cesium globe on those routes. One fix: long, thin triangles in Lake Lugano had blown the water up to 5.2 million triangles. Cutting it on a 45&nbsp;m grid brought that under 400,000.
- **Roads that sit on the ground.** Satellite elevation measures treetops, so the Ohio towpath floated 10 to 21&nbsp;m in the air. The bake swaps in bare-earth survey data along the route and corrects for the different sea-level reference.
- **Bridges you ride over and under.** Each deck's height is solved from one bank to the other, with headroom kept for the rider and the camera.
- **Handlebar controls.** Zwift Ride controllers shift virtual gears, steer across the lane and buzz on each shift, over Web Bluetooth.

**[Ride it](https://velo-trainer.pages.dev)** &nbsp;·&nbsp; **[Source](https://github.com/Custodia-Admin/velo)** &nbsp;·&nbsp; **[Bake your own town](https://github.com/Custodia-Admin/velo/blob/main/docs/worlds/ADDING-A-WORLD.md)**

## The engine behind my portfolio

The privacy rules, the moving dots and the job scheduler on [my portfolio](https://custodia-admin.github.io/Portfolio/) are one 7&nbsp;KB WebAssembly file, written in [Blood](https://blood-lang.org). The page and the engine share a block of memory: eight floats per dot, updated in WebAssembly and drawn on a canvas. The page has no framework and no trackers.

**[Engine source](https://github.com/Custodia-Admin/Portfolio/tree/main/engine)**
