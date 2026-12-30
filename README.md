<a href="https://custodia-admin.github.io/Portfolio/">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/policy-phone.svg">
    <img src="assets/policy-wide.svg" width="100%" alt="Federico Brooks. Privacy-minded product builder. Founder of Custodia, Sentinel and idgraph. Dots, each a request to use one person's data, pass three checks: safety, their answer and their region. Some reach personalized ads, betting offers or AI training. Some are turned away, and some move to general ads instead.">
  </picture>
</a>

<sub>Each dot is a request to use one made-up person's data, and <a href="policy/decide.rego">this policy</a> decided where it goes. Yellow dots were turned away or moved to general ads, sometimes after the person said yes.</sub>

I'm a product leader in data privacy and AI, and I build my own products too. AI agents write most of the code. I set the goals, the rules and the bar for release. The agent that builds a change never approves it.

**[Portfolio](https://custodia-admin.github.io/Portfolio/)** &nbsp;·&nbsp; **[Email](mailto:federico.alan.brooks@gmail.com)**

## What I've founded

**[Sentinel](https://try-sentinel.custodia-privacy.com/)** is AI that runs on a computer in the customer's own office, for organizations that can't send their data to cloud AI. The version for clinical practices is in clinical use.

**[idgraph](https://idgraph.app)** is an identity graph for retailers that also fill prescriptions. It links loyalty, store and web records into people and households, and shows why each match was made. It's designed to keep pharmacy and clinic records out of marketing. It's at an early stage, before its first paying customer.

**[Custodia](https://custodia-privacy.com/)** is my consulting company for private AI: local models, document search and permissions for agents.

## Would you let it through?

Four made-up people use a sports app. Guess, then open each one.

<details>
<summary><b>Ben, 41, says yes to betting offers.</b> He has also excluded himself from gambling.</summary>
<br>

**No betting offers.** His self-exclusion outranks his yes.

```rego
protection := "They are self-excluded from gambling, and that outranks any answer." if {
	input.use == "betting_offers"
	input.self_excluded
}
```

</details>

<details>
<summary><b>Emma, 52, lives in Europe.</b> She never answered the question about personalized ads.</summary>
<br>

**General ads instead.** This app's policy treats no answer as a no in Europe, so she moves to a different audience.

</details>

<details>
<summary><b>Chloe, 29, lives in the US.</b> She never answered it either.</summary>
<br>

**Personalized ads.** In the US, this app's policy allows it until she says no.

```rego
region_allows if {
	input.use == "personalized_ads"
	input.region == "US"
}
```

</details>

<details>
<summary><b>Dev, 16, says yes to AI training.</b></summary>
<br>

**Left out of AI training.** He's under 18, and that outranks his yes.

</details>

**[Make up your own person and ask the engine](https://github.com/Custodia-Admin/Custodia-Admin/issues/new?template=ask.yml)**

It opens a public issue, runs the policy in Open Policy Agent and replies there. You need to be signed in to GitHub.

## pagebolt.dev

One API for screenshots, PDFs, browser automation and demo videos. AI agents call it as a tool through [pagebolt-mcp](https://github.com/Custodia-Admin/pagebolt-mcp), which has had more than 8,400 npm downloads since February 2026.

This is part of what an agent gets back when it opens my portfolio, where the switches belong to a demo. The full answer is about 600 tokens.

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
