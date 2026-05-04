# Research Doc 13: Helium Shortage — Supply, Uses, and Impact on MRI and Semiconductors

**Report date:** April 28, 2026

---

## Why Helium Is Irreplaceable

Helium (He) is the second-lightest element and the coldest-boiling liquid known (-269°C / -452°F at 1 atm — just 4 degrees above absolute zero). These properties make it unique and irreplaceable in several critical industrial applications. Unlike most gases, **there is no synthetic substitute for helium** — its quantum properties are inherent to the element.

Helium is a **non-renewable resource in practical terms**: it escapes Earth's atmosphere permanently once released, and geological helium accumulates over billions of years. When it is vented or wasted, it is gone.

---

## Global Helium Supply — Who Produces It and Where

Helium is extracted as a byproduct of **natural gas production** — specifically from gas fields with unusually high helium concentrations (most natural gas has <0.1% He; commercial helium fields have 0.3–7%).

### World Production Breakdown (2025–2026)

| Country | Share of global supply | Primary source | Status |
|---------|----------------------|----------------|--------|
| **United States** | ~41% | Kansas, Wyoming, Texas fields; Federal Helium Reserve (BLM) | Producing; largest single source |
| **Qatar** | **~30–33%** | Ras Laffan — extracted from North Field LNG | **OFFLINE since March 2026** |
| **Russia** | ~9–10% | Amur Gas Processing Plant (Gazprom) | Sanctioned; limited Western access |
| **Algeria** | ~7–8% | Skikda LNG complex | Producing but limited capacity |
| **Australia** | ~3–5% | Emerging; new projects | Modest volumes |
| **Poland, Canada, others** | ~5% | Small operations | Limited scale |

**The critical vulnerability:** The US and Qatar together supply **~70–75% of world helium**. Russia supplies another 10% — but is sanctioned for most Western buyers. Qatar's 30% is now **offline**. This means effectively **~40% of globally accessible helium supply has been removed**, with no short-term substitute.

### Qatar's Ras Laffan Helium — Unique Scale

Qatar's helium is produced at Ras Laffan alongside LNG — the helium is separated from the North Field natural gas stream during liquefaction. This means:

1. Helium production at Ras Laffan is **inseparable from LNG operations** — if LNG is offline, helium is offline
2. The March 18 missile strike on LNG Trains S4 and S6 also **directly damaged helium production lines**
3. QatarEnergy halted helium production "shortly after the war erupted" (Fortune)
4. **Ras Laffan Helium (RLH-1 and RLH-2 plants)** — the world's largest helium liquefaction facilities — are offline indefinitely, tied to the 3–5 year LNG train repair timeline

**Known global helium reserves (billion cubic meters):**

| Country | Reserves |
|---------|---------|
| Qatar | **10.1 Bcm** (largest in world) |
| Algeria | 8.2 Bcm |
| Russia | 6.8 Bcm |
| Canada | 2.0 Bcm |
| China | 1.1 Bcm |

Qatar holds the world's largest helium reserves — and they are locked inside a damaged facility for years.

---

## Helium Price Spike

| Timeframe | Price (per thousand cubic feet, MCF) | Change |
|-----------|--------------------------------------|--------|
| Pre-war (Feb 2026) | ~$300/MCF | baseline |
| Post-outbreak (weeks) | ~$600/MCF | +100% |
| April 2026 | ~$900/MCF | **+200%** |
| Analyst warning (if disruption through end of 2026) | **~$2,000/MCF** | +567% |

**Moody's assessment cited in Fortune:** The Iran war has created a **"$650 billion problem"** for the AI economy, which runs substantially on helium-dependent semiconductor manufacturing.

---

## What Helium Is Used For — and Why Nothing Else Works

### Use #1: MRI Scanners (~30% of world helium consumption)

Magnetic Resonance Imaging machines use **superconducting magnets** cooled to near absolute zero by liquid helium. The superconducting state allows the enormous electrical currents needed for MRI magnetic fields to flow without resistance.

| MRI helium fact | Detail |
|----------------|--------|
| Helium per MRI machine | ~1,500–2,000 liters of liquid helium per machine |
| Operating temperature | 4 Kelvin (–269°C) — only achievable with liquid helium |
| Refill frequency | Every 1–3 years (varies by machine design) |
| Alternative coolant | **None** — helium's boiling point is unique; no other substance liquefies at this temperature |
| Dry (cryogen-free) MRI | Emerging technology; small fraction of installed base; not a near-term solution at scale |

**Global installed MRI base:** ~50,000–60,000 MRI scanners worldwide. A helium shortage does not immediately shut them down — they have existing cryostat reserves — but **machines that need refilling face delays, and new MRI installations are halted**.

**Impact:**
- MRI scan costs rising sharply
- New hospital MRI installations delayed or cancelled
- Elective MRI scans being rationed in some markets
- Hospitals with aging cryostats at risk of magnet quenching (sudden helium boil-off event requiring full refill and recalibration — expensive and time-consuming)

### Use #2: Semiconductor Manufacturing (~24% and growing)

The semiconductor industry's use of helium has grown dramatically with the shift to smaller process nodes (7nm, 5nm, 3nm, 2nm) for AI chips:

| Application | Why helium | What happens without it |
|-------------|-----------|------------------------|
| **Ion implantation** | Carrier gas for dopant ions; helium's inertness prevents contamination | Chip doping process fails or contaminates |
| **Photolithography** | Used in EUV/DUV lithography systems to maintain optical alignment; purge gas prevents laser-air interaction | Chip patterning precision degrades |
| **Plasma etching** | Carrier gas in etch chambers; cooling the wafer back side | Overheating wafers; poor etch uniformity |
| **Fiber optic manufacturing** | Cooling and pressurization during fiber draw | Fiber quality degrades |
| **Leak detection** | Helium's small atom size makes it ideal for testing vacuum system integrity | Longer manufacturing downtime for leak checks |
| **Wafer cooling** | Back-side helium cooling keeps wafers at precise temperatures during processing | Thermal gradients damage fine features |

**Key point:** TSMC, Samsung, Intel, and every leading-edge chip fab require helium continuously. There is **no substitute** for most of these functions — neon can be used for some laser applications, but helium's unique thermal and inertness properties in ion implantation and wafer cooling are irreplaceable at current process nodes.

**Semiconductor industry helium consumption is growing** as each successive chip generation requires more processing steps. The AI chip boom (NVIDIA H100/H200/B100, Google TPUs, custom ASICs) has driven record chip fab utilization — and record helium demand — going into 2026.

### Use #3: Scientific Research (~10%)

- Particle accelerators (CERN, Fermilab, domestic labs): superconducting magnets use liquid helium
- NMR spectrometers (chemistry labs, pharmaceutical R&D): superconducting magnets
- Quantum computing research: many qubit technologies require near-absolute-zero temperatures
- Space program: rocket fuel pressurization, cryogenic testing

**Impact:** Research institutions rationing helium; some experiments suspended; NMR labs at universities with limited supply warning of experiment pauses.

### Use #4: Other Industrial Applications (~36%)

| Application | Use | Impact |
|-------------|-----|--------|
| Welding (aerospace, precision) | Shielding gas for TIG welding of aluminum and titanium | Aerospace and precision fabrication costs up |
| Airships / weather balloons | Lift gas | Non-critical for economy |
| Fiber optic cable manufacturing | Cooling during draw process | Telecom infrastructure cost increase |
| Cryogenic cooling (industrial) | Various cooling applications | Industry-specific disruption |
| Pressurization of liquid hydrogen systems | Rocket propulsion | Space launch costs up |
| Barcode scanners (retail) | Helium-neon lasers (older systems) | Minor; mostly phased out |

---

## The Ras Laffan Connection: Same Strike, Two Crises

The March 18 Iranian strike on LNG Trains S4 and S6 at Ras Laffan simultaneously:
- Removed 12.8 MT/year of LNG capacity (Doc 07)
- Took offline **~30% of global helium supply**

These are not two separate events — they are **one strike, two cascading crises** from the same facility. The same 3–5 year turbine-constrained repair timeline that applies to LNG Trains S4/S6 also applies to the helium extraction and liquefaction equipment co-located in the complex.

---

## Supply Response: Can the US Fill the Gap?

The United States produces ~41% of world helium from:
- **Federal Helium Reserve** (Cliffside, TX) — a strategic reserve being wound down legislatively; Congress authorized continued operation but volumes are finite
- **Private plants** in Kansas, Wyoming, Oklahoma — at or near capacity
- **New New Mexico projects** (three opened 2025): additional supply, but limited scale

**Can US ramp up?** Marginally. US production is already near practical limits. New helium wells require:
- Finding fields with >0.3% He concentration
- Cryogenic separation equipment (18–24 month lead time)
- Gas production infrastructure

**Net assessment:** The US can add perhaps 5–10% more helium supply in 12–18 months. Qatar's 30% cannot be replaced in any reasonable timeframe.

**Algeria** (7–8%) is producing at capacity. Australia's emerging projects add minor volumes. Russia's 10% is effectively unavailable to Western buyers.

**Gap summary:** ~30–35% of globally accessible helium supply is simply gone until Ras Laffan is repaired — a 3–5 year horizon.

---

## Economic and Strategic Implications

### AI and Semiconductor Supply Chain

The semiconductor industry cannot reduce helium use — each step requiring helium is physically necessary. Options:

1. **Helium recycling systems:** Some fabs have installed closed-loop helium recycling, capturing and re-liquefying used helium. This reduces consumption by 50–70% in equipped fabs but requires capital investment and is not universal.
2. **Rationing:** Allocate helium to highest-value chips first (AI accelerators before commodity chips)
3. **Higher prices passed to customers:** AI chip prices increase; cloud compute costs rise
4. **Production volume constraints:** Fabs without recycling systems may need to curtail throughput

**Moody's estimate:** $650 billion in economic value at risk across the AI economy from helium disruption.

### Healthcare System

- Hospital capital budgets for new MRI machines frozen
- Existing machines must be maintained with existing helium reserves or at premium cost
- Developing world hospitals most impacted — less ability to pay premium prices
- Research MRI programs deferred

### National Security

Helium is used in:
- Nuclear weapons manufacturing (pressurization, cooling)
- Classified military equipment
- Naval sonar systems
- Satellite and missile systems

The US Department of Defense has flagged helium as a critical defense material. Loss of Qatar supply tightens the strategic reserve picture.

---

## Helium Supply-Demand Summary

| Metric | Value |
|--------|-------|
| Global annual helium consumption | ~6–7 billion cubic feet (BCF) / year |
| Qatar's contribution | ~2 BCF/year (30–33%) — now offline |
| Russia (inaccessible to West) | ~600–700 MCF/year (10%) — sanctioned |
| Effective accessible supply gap | ~35–40% of normal |
| Price increase | +200% (to $900/MCF); could reach $2,000 |
| MRI sector impact | Costs rising; new installations halted |
| Semiconductor impact | Input costs rising; AI chip fabs under pressure |
| Recovery timeline | Tied to Ras Laffan LNG trains: **3–5 years** |

---

## Sources

- [Helium shortage threatens AI chips — MarketWise](https://marketwise.com/investing/iran-war-helium-shortage-semiconductor-ai-impact/)
- [Iran war disrupts helium and AI chipmakers — Scientific American](https://www.scientificamerican.com/article/the-iran-war-disrupts-global-helium-supply-and-artificial-intelligence-chip/)
- [AI economy runs on helium; Iran war creates $650B problem — Fortune](https://fortune.com/2026/04/22/helium-forecast-outlook-iran-war-moodys/)
- [Iran war cuts off Qatar helium; chip supply chains threatened — Fortune](https://fortune.com/2026/03/21/iran-war-helium-shortage-qatar-chip-supply-chains-ai-boom/)
- [Helium hitch: MRI scan delays — Al Jazeera](https://www.aljazeera.com/economy/2026/3/26/helium-hitch-why-us-israel-war-on-iran-could-cause-mri-scan-delays/)
- [Iran war triggered a helium shortage — NPR Short Wave](https://www.npr.org/2026/04/06/nx-s1-5770505/helium-shortage-iran-war)
- [Not just oil: helium and aluminum shortages — CBS News](https://www.cbsnews.com/news/iran-war-helium-aluminum-shortage-impact/)
- [Helium crisis puts US in control of semiconductor supply — The Oregon Group](https://theoregongroup.com/commodities/helium/helium-crisis-puts-us-in-control-of-semiconductor-supply-chain/)
- [Ras Laffan shock and helium fragility — Rare Earth Exchanges](https://rareearthexchanges.com/news/when-a-commodity-becomes-rare-the-helium-crisis-the-ras-laffan-shock-and-the-fragility-of-global-supply/)
- [The real helium crisis begins after the ceasefire — Santiago & Company](https://www.santiagocompany.com/insights/the-real-helium-crisis-begins-after-the-ceasefire/)
- [Beginner's guide: MRI gas and iPhone chip helium — FAF.ae](https://www.faf.ae/home/2026/4/28/beginners-101-guide-the-conflict-over-mri-gas-and-your-iphone-chip-helium-shortage)
- [Global helium production by country — Visual Capitalist](https://www.visualcapitalist.com/ranked-global-helium-production-by-country/)
- [USGS Mineral Commodity Summaries 2026 — helium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-helium.pdf)
- [Ras Laffan Helium operations — QatarEnergy](https://www.qatarenergylng.qa/english/Operations/Ras-Laffan-Helium)
- [Helium under pressure — Qatar Financial Centre](https://www.qfc.qa/en/media-centre/blog/list/helium-under-pressure)
