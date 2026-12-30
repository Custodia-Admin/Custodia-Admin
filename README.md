<a href="https://custodia-admin.github.io/Portfolio/">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/consent-phone.svg">
    <img src="assets/consent-wide.svg" width="100%" alt="Federico Brooks. Privacy-minded, AI-native product director and builder. Founder of Custodia, Sentinel and idgraph. Dots, each a request to use someone's data, move toward four switches: analytics, personalization, advertising and AI training. White dots pass, yellow dots are turned away.">
  </picture>
</a>

<sub>Each dot is a request to use one person's data. Yellow ones get turned away. <a href="https://custodia-admin.github.io/Portfolio/">On my portfolio</a> you can work the switches yourself.</sub>

I'm a product leader in data privacy and AI, and I build my own products too. AI agents write most of the code. I set the goals, the rules and the bar for release. The agent that builds a change never approves it.

**[Portfolio](https://custodia-admin.github.io/Portfolio/)** &nbsp;·&nbsp; **[Email](mailto:federico.alan.brooks@gmail.com)**

## What I've founded

**[Sentinel](https://try-sentinel.custodia-privacy.com/)** is AI that runs on a computer in the customer's own office, for organizations that can't send their data to cloud AI. The version for clinical practices is in clinical use.

**[idgraph](https://idgraph.app)** is an identity graph for retailers that also fill prescriptions. It links loyalty, store and web records into people and households, and shows why each match was made. It's designed to keep pharmacy and clinic records out of marketing. It's at an early stage, before its first paying customer.

**[Custodia](https://custodia-privacy.com/)** is my consulting company for private AI: local models, document search and permissions for agents.

## pagebolt.dev

One API for screenshots, PDFs, browser automation and demo videos. AI agents call it as a tool through [pagebolt-mcp](https://github.com/Custodia-Admin/pagebolt-mcp), which has had more than 8,400 npm downloads since February 2026.

This is how an agent sees those same switches when it opens my portfolio. The full answer is about 600 tokens.

```html
[7]<button>Agent view</button>
[8]<button>Pause</button>
[9]<switch checked>Analytics</switch>
[10]<switch checked>Personalization</switch>
[11]<switch checked>Advertising</switch>
[12]<switch>AI training</switch>
```

**[Visit pagebolt.dev](https://pagebolt.dev)** &nbsp;·&nbsp; **[MCP setup](https://github.com/Custodia-Admin/pagebolt-mcp#quick-start)**

## Velo

Indoor cycling through real places, in the browser, on your own smart trainer. There's no account or subscription. The 3D worlds, including Perugia, Lugano and Cleveland, use OpenStreetMap and open elevation data.

<a href="https://velo-trainer.pages.dev"><img src="assets/velo-perugia.jpg" width="100%" alt="Velo: riding along the Tiber river park in Perugia at golden hour, with speed, power and gradient on screen"></a>

Velo is a fork of [GlobeRide](https://github.com/masonwyatt23/globeride) by Mason Wyatt. The trainer control, physics and ride export come from GlobeRide. I added the 3D worlds.

**[Ride it](https://velo-trainer.pages.dev)** &nbsp;·&nbsp; **[Velo source](https://github.com/Custodia-Admin/velo)**

## Portfolio engine

The privacy rules, the moving dots and the job scheduler on [my portfolio](https://custodia-admin.github.io/Portfolio/) are written in [Blood](https://blood-lang.org) and compiled to 7&nbsp;KB of WebAssembly. The page has no framework and no trackers.

**[Engine source](https://github.com/Custodia-Admin/Portfolio/tree/main/engine)**
