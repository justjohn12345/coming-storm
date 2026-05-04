# Research Doc 14: AI Datacenter Buildout Disruptions

**Report date:** April 28, 2026  
**Companion docs:** Doc 13 (helium), Doc 12 (petrochemical cascade), Doc 10 (refinery products)  
**Central finding:** The AI infrastructure buildout — a $600B+ annual capex program — is being disrupted at every layer simultaneously: physical strikes on Gulf facilities, material input shortages (helium, bromine, fiber, epoxy), energy cost inflation, transformer backlogs, and cable supply constraints.

---

## The Stakes: Hyperscaler Capex at Risk

The five major hyperscalers entered 2026 with unprecedented infrastructure spending plans:

| Company | 2026 Capex (est.) | AI share |
|---------|-----------------|---------|
| Amazon (AWS) | ~$200B | ~75% |
| Alphabet (Google Cloud) | ~$175–185B | ~75% |
| Microsoft (Azure) | ~$120B+ | ~75% |
| Meta | ~$115–135B | ~80% |
| Oracle | ~$50B | ~80% |
| **Total (Big 5)** | **~$660–690B** | **~$500B AI-directed** |

This is the largest single-year capital deployment in the history of corporate infrastructure. Every one of the disruption vectors below is now threatening delivery timelines and cost assumptions that underpin this program.

**DRAM cost inflation alone** illustrates the pressure: server DRAM was $3.76/GB in 2025; it is forecasted to reach **$9.71/GB in 2026** — a 158% increase — driven by chip supply constraints (bromine, helium, energy costs) feeding directly into AI server build costs.

---

## Layer 1: Direct Kinetic Attacks on Gulf Datacenter Infrastructure

The Iran war is not merely a supply chain problem for datacenters — it is a direct physical threat.

### AWS Facilities Struck

**March 1, 2026:** Iranian drone strikes hit **three Amazon Web Services (AWS) facilities** in the **UAE and Bahrain**. The IRGC explicitly claimed responsibility. AWS CEO confirmed teams were "working around the clock" to maintain Middle East services.

### Iran's Explicit Threat to Hyperscaler Assets

**April 1, 2026:** Iran explicitly threatened **Amazon, Google, and Microsoft assets** in the Middle East, calling them "enemy technology infrastructure." This followed US and Israeli use of cloud-based logistics and intelligence coordination.

### Regional AI Buildout Suspended

Tech companies had funneled billions into Gulf AI infrastructure, drawn by cheap land and energy:
- Microsoft had announced major UAE datacenter expansions
- Google had committed to Gulf AI campuses
- Amazon had significant UAE/Bahrain infrastructure

**All planned Gulf expansions are now paused or suspended.** The cheap-energy, cheap-land rationale for Gulf AI infrastructure has collapsed simultaneously with the kinetic threat to existing facilities.

### Undersea Cable Vulnerability

The Persian Gulf and Red Sea carry **critical undersea fiber optic cables** connecting Asia, the Middle East, and Europe. Amazon, Microsoft, and Google all operate Gulf-region datacenters connected through cables passing through or near the Strait of Hormuz.

- In February 2024, three Red Sea cables were cut by a Houthi-struck ship's dragging anchor — disrupting 25% of Asia-Europe-Middle East internet traffic
- With Hormuz and Red Sea approaches now in active conflict, **repair ships cannot access cable break locations**
- A cable cut in this environment could take **months to repair** versus the normal weeks — no repair vessel can safely operate in a mined, contested strait

---

## Layer 2: Bromine — The Semiconductor Chokepoint Nobody Saw Coming

This is arguably the most underappreciated supply chain crisis in the entire Iran war economic impact.

### What Bromine Does in Semiconductor Manufacturing

**Bromine (Br)** is processed into **semiconductor-grade hydrogen bromide gas (HBr)**, which is the primary **etch chemical** used to carve transistor structures in DRAM and NAND flash memory chips.

Every DRAM chip — in every server, laptop, smartphone, and AI training cluster — is manufactured using hydrogen bromide etching. There is **no substitute etch chemistry at scale** for current manufacturing processes.

| Semiconductor type | Bromine use | Volume at risk |
|-------------------|------------|----------------|
| DRAM (DDR5, HBM for AI) | HBr etch for transistor patterning | **All global DRAM** |
| NAND Flash | HBr etch | **All global NAND** |
| Logic chips (via flame retardants in PCB) | Brominated epoxy in substrates | Nearly all |

**If bromine supply is disrupted, DRAM and NAND production halts.** No DRAM = no servers, no AI training, no data centers, no consumer electronics.

### Who Controls Global Bromine

| Source | Share of world bromine | Location | Risk |
|--------|----------------------|---------|------|
| **Israel (ICL Group)** | ~35–40% | Dead Sea, Negev | **HIGH — within Iranian missile range** |
| **Jordan** | ~25–30% | Dead Sea | Moderate |
| **US** | ~15% | Arkansas brine wells | Safe |
| **China** | ~10% | Shandong Province | Limited Western access |
| **Other** | ~10% | Various | Limited scale |

**Israel + Jordan = ~65% of global bromine.** The ICL Group's Dead Sea facility in **Sodom (Sedom), Israel** is the world's largest bromine production complex — and it sits within **35 km of Dimona and Arad**, both of which have been struck by Iranian ballistic missiles during the war.

### The Conversion Bottleneck

Even if bromine is physically available, **there are no conversion facilities outside Israel** capable of immediately producing semiconductor-grade hydrogen bromide gas at the volume required by global chip fabs.

- South Korea imports **97% of its bromine from Israel**
- South Korea houses Samsung and SK Hynix — **together producing ~70% of global DRAM**
- A disruption to ICL's Sodom facility → bromine shortage → HBr shortage → **Samsung/SK Hynix DRAM production falls**

### Current Market Status

| Metric | Value |
|--------|-------|
| Bromine price pre-war | ~$3,000–4,000/MT |
| Bromine price (Apr 2026) | **~$12,000/MT** (+200–300%) |
| Supply status | Tense but intact — ICL Sodom has not been struck yet |
| Risk level | **Extreme** — one missile strike on Sodom = global DRAM crisis |

**Moody's AI Practice Lead David Pan:** *"The AI economy runs on tokens, tokens run on GPUs, and GPUs depend on Qatari helium, Israeli bromine, and LNG tankers with a single, 21-mile-wide exit from the Persian Gulf."*

---

## Layer 3: Fiber Optic Cable — Datacenter Interconnect Under Pressure

### The Material Problem

Fiber optic cables require petrochemical-derived jacketing and conduit at every level:

| Component | Material | Status |
|-----------|---------|--------|
| Outer cable jacket | HDPE or LLDPE | Ethylene-constrained; +45% |
| Inner buffer tubes | PP or PBT | Propylene/xylene constrained |
| Conduit (underground) | HDPE | Constrained |
| Flame-retardant jacket (in-building) | LSZH (Low Smoke Zero Halogen) | Specialty compound; tight |
| Optical fiber coating | UV-cured acrylate polymer | Acrylic acid (propylene-derived); constrained |
| Cable tray and raceways | ABS, PVC, or steel | ABS/PVC constrained |

**Consequence:** Fiber cable manufacturing costs are up 20–35%. Lead times for bulk fiber cable have extended from **8–12 weeks** pre-war to **20–30 weeks**. This directly delays datacenter internal cabling, campus interconnects, and last-mile fiber runs to new facilities.

### The Broader Fiber Network Risk

Beyond datacenter-internal fiber:
- **Long-haul terrestrial fiber** buildout (required for AI traffic between datacenters) is slowing
- **Submarine cable new builds** face material cost inflation and vessel availability issues
- **5G small cell fiber backhaul** deployment is being deprioritized as material costs rise

---

## Layer 4: Transformer and High-Voltage Cable Backlog (Pre-Existing + Worsening)

### The Pre-War Problem

Before the Iran war, the datacenter industry was **already experiencing a severe transformer shortage**:
- Only **5–6 companies globally** manufacture large high-voltage power transformers at scale
- Lead times had reached **52–80 weeks** for large transformers
- More than half of US datacenters planned for 2026 were already expected to be delayed primarily due to transformer availability
- High-voltage DC cables: **24+ month** procurement lead time

### How the Iran War Worsens It

| Material | Impact |
|---------|--------|
| Transformer core insulation (kraft paper, Nomex) | Not directly oil-derived; limited impact |
| Transformer windings (copper) | Copper unaffected by Hormuz directly |
| **Transformer insulating oil (mineral oil)** | **Petroleum-derived; +30–40% cost; supply tightened** |
| Cable insulation (XLPE, EPR) | Ethylene-derived; **+45% cost** |
| Cable jacket (HDPE, LLDPE) | Ethylene-derived; **+45% cost** |
| Switchgear housings (epoxy resin, fiberglass) | Epoxy +30%; glass fiber separate |
| Conduit (PVC, HDPE) | Both constrained; +39–45% |
| UPS battery cases | ABS and PP; constrained |

**Net effect:** The transformer bottleneck that was already delaying datacenter openings by 6–12 months is now compounded by 20–45% cost increases on most electrical components, and extended lead times on cable and conduit.

### The $90B Electrical Equipment Shortage

One analysis estimates a **$90 billion shortfall** in electrical equipment (transformers, switchgear, cables, breakers) needed to support planned 2026 datacenter openings. The Iran war adds material cost inflation on top of a capacity constraint that was already critical.

---

## Layer 5: Energy Cost Inflation — Operating Cost Blowout

Datacenters are extreme energy consumers:
- A hyperscale datacenter: **100–500 MW** of continuous power
- Planned US AI datacenter capacity additions in 2026: **~15–20 GW** of new demand
- Diesel backup generation: every datacenter has diesel generators for emergency power — **fuel cost up 47%**

### Energy Cost Math

| Component | Pre-war cost | Current cost | Change |
|-----------|-------------|-------------|--------|
| Grid electricity (US, natural gas-linked) | ~$0.07–0.09/kWh | ~$0.09–0.12/kWh | +15–35% |
| Diesel backup fuel | ~$3.83/gallon | ~$5.53/gallon | **+44%** |
| Natural gas (for on-site generation) | Elevated but stable (US) | Elevated | +10–20% |
| Cooling (chiller refrigerants, some petroleum-linked) | Moderate | +15–25% | — |

**Annual operating cost impact on a 100MW datacenter:**
- Pre-war energy cost: ~$70M/year (at $0.08/kWh, 100% utilization)
- Current energy cost: ~$90–95M/year
- **Additional annual operating cost: ~$20–25M per 100MW facility**
- Across planned ~15 GW of new 2026 US AI capacity: **~$3B/year in additional operating costs**

**Tech hyperscaler Q1 2026 earnings** (reported April 28): All major cloud providers cited **energy cost inflation as a margin headwind** linked to the Iran war, while simultaneously reporting record AI revenue.

---

## Layer 6: Cooling System Materials

Modern AI datacenters use liquid cooling for high-density GPU clusters (NVIDIA H100/H200/GB200 require direct liquid cooling at full throughput):

| Cooling component | Material | Status |
|------------------|---------|--------|
| Cooling pipes / manifolds | HDPE, PP, copper | Polymer components constrained |
| Immersion cooling fluid tanks | Custom PE/PP | Constrained |
| Heat exchanger gaskets | EPDM, PTFE | EPDM (EP rubber) constrained |
| Thermal interface materials | Silicone-based | Some petroleum precursor exposure |
| Cooling tower fill media | PVC | Constrained |
| Chiller refrigerant hoses | EPDM rubber | Constrained |
| Pipe insulation | Polyurethane foam | MDI-constrained (Wanhua FM) |

**Liquid cooling system lead times** have extended by 4–8 weeks due to component shortages.

---

## Layer 7: Photoresist — The Naphtha-to-Chip Chemistry Nobody Tracked

Photoresist is the light-sensitive chemical film applied to silicon wafers that defines circuit patterns during lithography. Without it, chip fabrication stops. It is not exotic — but its supply chain runs directly through the Persian Gulf.

### The Naphtha → Photoresist Supply Chain

```
Middle East naphtha → shipped to Japan
    │ (Japan imports >40% of naphtha from Middle East — TrendForce, April 2026)
    ▼
Japanese petrochemical plants crack naphtha → Propylene
    ▼
Propylene Oxide (PO) synthesis
    ▼
PGME (Propylene Glycol Monomethyl Ether)
PGMEA (Propylene Glycol Monomethyl Ether Acetate)
    ▼
Photoresist solvents, thinners, and coating chemicals
    ▼
Photoresist → applied to wafer → EUV/DUV lithography patterning
    ▼
Chip transistors defined — no photoresist = no chips
```

**PGME and PGMEA** are the primary solvents in photoresist formulations and also appear in:
- Bottom anti-reflective coatings (BARC)
- Spin-on hard masks (SOH)
- Temporary bonding adhesives used in **HBM (High Bandwidth Memory)** stacking — the memory architecture in every AI accelerator (NVIDIA H100/H200/GB200)

### Japan's Exposure

Japan is the world's dominant photoresist supplier, and Japan imports **more than 40% of its naphtha from the Middle East**. The Strait of Hormuz closure has directly constrained naphtha feedstock availability at Japanese petrochemical plants, threatening the entire downstream photoresist supply chain.

### The Japanese Suppliers at Risk

| Company | Role | Customers |
|---------|------|-----------|
| **Shin-Etsu Chemical** | World's largest photoresist producer | TSMC, Samsung, SK Hynix |
| **Tokyo Ohka Kogyo (TOK)** | Major photoresist and BARC supplier | TSMC, Samsung, SK Hynix |
| **JSR Corporation** | Leading advanced-node photoresist | TSMC, Samsung, Intel |
| **Fujifilm** | EUV photoresist specialist | TSMC |
| **Nissan Chemical** | SOH (spin-on hard mask) materials | Multiple fabs |

These five Japanese companies collectively supply the **majority of the world's advanced photoresist**. Taiwan and South Korea are the largest photoresist import markets — meaning TSMC, Samsung, and SK Hynix are all downstream of this Japanese-sourced, naphtha-derived supply chain.

### The PCN Barrier: Why Switching Takes a Year

If Japanese photoresist suppliers cannot maintain production, chipmakers cannot simply switch to alternative sources. Semiconductor manufacturing requires a **Process Change Notification (PCN)** before any material substitution — even a change from one approved supplier to another of the same chemical:

| Qualification stage | Time required |
|--------------------|--------------|
| Lab testing and characterization | 2–3 months |
| Wafer-level process qualification | 3–6 months |
| Reliability testing (electrical + yield) | 3–6 months |
| Customer approval and ramp | 1–3 months |
| **Total for advanced EUV nodes** | **~12 months minimum** |

Alternative photoresist sources exist in Korea and China, but **cannot be deployed at advanced nodes without a full requalification cycle** — making the one-year timeline essentially irreducible at the leading edge.

### Mitigation: Inventory and US Alternatives

The situation is serious but not immediately catastrophic:
- Chipmakers maintain **several months of photoresist safety inventory** (a lesson learned from prior supply shocks)
- US-sourced supplies (DuPont, Merck KGaA US operations) could potentially cover **approximately six months** of demand before the Japanese supply gap becomes acute
- TSMC specifically claims a **"globally diversified supplier base"** — implying some buffer

**Timeline to acute shortage (if Hormuz remains closed):** ~4–6 months from current inventory depletion, assuming no alternative naphtha sourcing for Japanese producers. EUV lithography nodes (3nm, 2nm) are most at risk — they use the most specialized photoresist chemistries with the fewest alternative suppliers.

### Why This Matters for AI Chips Specifically

HBM (High Bandwidth Memory) — the memory architecture in every AI GPU — uses **temporary bonding adhesives** that are also PGME/PGMEA-derived. The bonding process stacks DRAM dies vertically to create the memory bandwidth that makes NVIDIA H100/H200/GB200 and AMD MI300X viable for AI workloads. A photoresist/solvent shortage hits not just logic chips but the specific memory architecture that AI accelerators depend on.

---

## Integrated Impact on AI Buildout Timeline

| Disruption vector | Effect | Delay added |
|------------------|--------|------------|
| Gulf datacenter strikes (AWS UAE/Bahrain) | Physical capacity loss; project suspension | Indefinite for Gulf |
| Bromine at $12,000/MT | DRAM price inflation; potential production risk | Ongoing |
| Helium shortage (Qatar, –30% supply) | Chip fab input cost +200%; potential fab throughput reduction | 3–5 year horizon |
| Fiber cable +20–35% cost; 20–30wk lead times | Internal cabling, campus interconnect delays | 2–6 months |
| Transformer backlog (pre-existing) | Datacenter power delivery delays | 6–18 months |
| Electrical cable (XLPE/HDPE) +45% cost | Cost blowout; some re-scoping | 2–6 months |
| Transformer insulating oil +30–40% | Equipment cost inflation | Ongoing |
| Diesel backup fuel +44% | OpEx increase; no timeline impact | Ongoing |
| Epoxy resin (PCB/structural) +30% | Server manufacturing cost | Ongoing |
| DRAM: $3.76 → $9.71/GB | AI server build cost inflation | Ongoing |
| Energy cost +15–35% | OpEx blowout; ~$20M extra/100MW/year | Ongoing |
| Photoresist (Japan >40% naphtha from ME) | EUV/DUV lithography at risk; ~4–6mo to acute shortage; 12mo PCN requalification barrier | 4–6 months |

**Net assessment:** Hyperscaler capex budgets of $660–690B assume pre-war input costs. With material inflation running 20–60% across electrical, polymer, and semiconductor inputs, **effective purchasing power of committed capex has fallen ~15–25%** — meaning planned capacity will be delivered late and at higher cost, or scaled back.

---

## The Underlying Thesis (Moody's Framing)

The AI economy's physical layer — chips, servers, fiber, power — depends on a surprisingly concentrated set of materials, many of which flow through or near the Persian Gulf:

| Input | Gulf/Middle East dependency | Current status |
|-------|---------------------------|----------------|
| Helium (chip fab cooling/processing) | Qatar = 30% of world supply | **Offline; 3–5yr repair** |
| Bromine (DRAM/NAND etch) | Israel = 35–40% of world supply | At risk; prices +200% |
| LNG (power generation for fabs) | Qatar = 20% of global LNG | **Offline at Ras Laffan** |
| Naphtha (epoxy, plastics, photoresist solvents) | Gulf = 70–80% of Asia's supply; Japan >40% from ME | **Blocked at Hormuz** |
| Diesel (datacenter backup generation) | Gulf crude feed global refining | +44% |
| Fiber cable jacketing (HDPE) | Gulf naphtha → ethylene → HDPE | +45% |
| Photoresist / PGME / PGMEA | Japan naphtha → propylene → PO → solvents | Shortage developing; 4–6mo runway |

**All seven inputs are simultaneously disrupted by a single 21-mile-wide chokepoint.**

---

## Sources

- [Iran war threatens Gulf AI infrastructure and submarine cables — Rest of World](https://restofworld.org/2026/us-iran-war-gulf-ai-submarine-cables/)
- [Iran war impact on hyperscalers' Middle East AI buildout — CNBC](https://www.cnbc.com/2026/03/11/iran-war-hyperscalers-huge-middle-east-ai-data-center-plans.html)
- [Iran war threatens US datacenters — Futuriom](https://www.futuriom.com/articles/news/iran-war-threatens-u-s-datacenters/2026/03)
- [Supply chain cracks constrain AI boom — Axios](https://www.axios.com/2026/04/23/ai-iran-supply-chain)
- [Tech hyperscalers Q1 earnings after Iran war — CNBC](https://www.cnbc.com/2026/04/28/tech-hyperscalers-q1-earnings-after-iran-war-lifts-energy-ai-prices.html)
- [The great data center delay — Manufacturing Dive](https://www.manufacturingdive.com/news/opinion-omdia-ai-semiconductor-chip-scarcity/817172/)
- [The bromine chokepoint: how Middle East strife could halt memory chip production — War on the Rocks](https://warontherocks.com/the-bromine-chokepoint-how-strife-in-the-middle-east-could-halt-production-of-the-worlds-memory-chips/)
- [Iran war semiconductor supply chain: helium, bromine — Tim Harper](https://timharper.net/iran-war-semiconductor-supply-chain-impact/)
- [Middle East conflict and South Korea's 97.5% bromine reliance on Israel — BigGo Finance](https://finance.biggo.com/news/3bPwj50ByH9TLH69g_F-)
- [Iran war and rising energy prices threaten semiconductor demand — CNBC](https://www.cnbc.com/2026/03/10/iran-war-semiconductor-memory-chip-impact.html)
- [Why RAM costs are exploding — LVGL](https://lvgl.io/blog/insight-ram-shortage-2026)
- [Iran war, Hormuz closure hit helium and semiconductor supply — Foreign Policy](https://foreignpolicy.com/2026/04/27/iran-war-hormuz-strait-helium-semiconductors-chips-supply-chain-prices/)
- [How Iran war threatens the AI economy — The American Prospect](https://prospect.org/2026/04/13/how-iran-war-threatens-ai-economy-semiconductors-supply-chain-strait-hormuz/)
- [The AI economy runs on helium; $650B problem — Fortune](https://fortune.com/2026/04/22/helium-forecast-outlook-iran-war-moodys/)
- [Asia's AI playbook gets a reality check — Fortune](https://fortune.com/2026/04/02/asia-ai-boom-energy-costs-iran-war-chip-supply-chain-hormuz/)
- [AWS teams working around the clock after drone strikes — CNBC](https://www.cnbc.com/2026/04/07/aws-iran-threats-us-tech-data-centers.html)
- [Iran threatens Amazon, Google, Microsoft assets — Euronews](https://www.euronews.com/next/2026/04/01/enemy-technology-infrastructure-iran-threatens-amazon-google-and-microsoft-assets-in-middl)
- [Data centers caught in crossfire of Iran war — Semafor](https://www.semafor.com/article/03/03/2026/data-centers-are-caught-in-the-crossfire-of-the-iran-war)
- [US data center boom hitting a transformer crunch — Bloomberg](https://www.bloomberg.com/news/newsletters/2026-04-01/us-data-center-boom-relies-on-hard-to-find-electrical-equipment)
- [Data center construction delays and $90B electrical equipment shortage](https://nextfinancial.substack.com/p/why-data-center-construction-delays)
- [Hyperscaler capex hits $690B — Introl](https://introl.com/blog/hyperscaler-capex-690-billion-microsoft-azure-power-bottleneck-2026)
- [Beneath the Strait: Iran threatens Gulf data centers and undersea cables — Stimson Center](https://www.stimson.org/2026/beneath-the-strait-iran-could-threaten-gulf-data-centers-undersea-cables/)
- [Japan photoresist suppliers flag shortage amid 40% Middle East naphtha reliance — TrendForce](https://www.trendforce.com/news/2026/04/24/news-japan-photoresist-suppliers-flag-shortage-amid-40-middle-east-naphtha-reliance-risks-for-chipmakers/)
