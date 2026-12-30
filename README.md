<a href="https://custodia-admin.github.io/Portfolio/">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/flow-phone.svg">
    <img src="assets/flow-wide.svg" width="100%" alt="Federico Brooks. Privacy-minded, AI-native product director and builder. Founder of Custodia, Sentinel and idgraph. Dots, each a request to use one person's data, first meet four switches: marketing, personalization, analytics and AI training. Those with a yes split again and meet the policy's rules on region, age and interests. Some pass and some are turned away.">
  </picture>
</a>

<sub>Each dot is a request to use one made-up person's data. It needs their yes first, and then <a href="policy/header.rego">the policy</a> checks region, age or interests. Yellow ones get turned away.</sub>

I'm a product leader in data privacy and AI, and I build my own products too. AI agents write most of the code. I set the goals, the rules and the bar for release. The agent that builds a change never approves it.

**[Portfolio](https://custodia-admin.github.io/Portfolio/)** &nbsp;·&nbsp; **[Email](mailto:federico.alan.brooks@gmail.com)**

## idgraph

An identity graph for retailers that also fill prescriptions. It links loyalty, store and web records into people and households, and shows why each match was made. It's designed to keep pharmacy and clinic records out of marketing.

<a href="https://idgraph.app">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/idgraph-phone.svg">
    <img src="assets/idgraph-wide.svg" width="100%" alt="idgraph linking twelve made-up records, such as a loyalty card, a store register and a TV sign-in, to two people, Aurora and Rick Sato, and to their household. When Aurora buys a TV at the store, the whole household leaves the TV ad audience. Her pharmacy record is kept apart, with no links.">
  </picture>
</a>

<sub>A made-up household from the demo on idgraph.app. idgraph is at an early stage, before its first paying customer.</sub>

**[Try the demo](https://idgraph.app)**

## Sentinel

AI that runs on a computer in the customer's own office, for organizations that can't send their data to cloud AI. The version for clinical practices is in clinical use. I build it at [Custodia](https://custodia-privacy.com/), my company for private AI.

**[Visit Sentinel](https://try-sentinel.custodia-privacy.com/)**

## pagebolt.dev

One API for screenshots, PDFs, browser automation and demo videos. AI agents call it as a tool through [pagebolt-mcp](https://github.com/Custodia-Admin/pagebolt-mcp).

<a href="https://www.npmjs.com/package/pagebolt-mcp">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/downloads-phone.svg">
    <img src="assets/downloads-wide.svg" width="100%" alt="Weekly npm downloads of pagebolt-mcp since February 2026, updated every day.">
  </picture>
</a>

<sub>Redrawn every day from npm's public numbers.</sub>

<details>
<summary><b>See my portfolio the way an agent does</b></summary>
<br>

This is part of what pagebolt.dev gives back. The full answer is about 600 tokens.

```html
[7]<button>Agent view</button>
[8]<button>Pause</button>
[9]<switch checked>Analytics</switch>
[10]<switch checked>Personalization</switch>
[11]<switch checked>Advertising</switch>
[12]<switch>AI training</switch>
```

</details>

**[Visit pagebolt.dev](https://pagebolt.dev)** &nbsp;·&nbsp; **[MCP setup](https://github.com/Custodia-Admin/pagebolt-mcp#quick-start)**

## Velo

Indoor cycling through real places, in the browser, on your own smart trainer. There's no account or subscription. The 3D worlds, including Perugia, Lugano and Cleveland, use OpenStreetMap and open elevation data.

<a href="https://velo-trainer.pages.dev">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/velo-still.jpg">
    <img src="assets/velo-ride.webp" width="100%" alt="Velo: riding along the Lugano lakefront, with speed, power and gradient on screen">
  </picture>
</a>

<sub>A demo ride along the Lugano lakefront.</sub>

Velo is a fork of [GlobeRide](https://github.com/masonwyatt23/globeride) by Mason Wyatt. The trainer control, physics and ride export come from GlobeRide. I added the 3D worlds.

**[Ride it](https://velo-trainer.pages.dev)** &nbsp;·&nbsp; **[Velo source](https://github.com/Custodia-Admin/velo)**

## Portfolio engine

The privacy rules, the moving dots and the job scheduler on [my portfolio](https://custodia-admin.github.io/Portfolio/) are written in [Blood](https://blood-lang.org) and compiled to 7&nbsp;KB of WebAssembly. The page has no framework and no trackers.

**[Engine source](https://github.com/Custodia-Admin/Portfolio/tree/main/engine)**
