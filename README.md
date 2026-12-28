# Awesome Proofs

**[180 projects](https://ukituki.github.io/awesome-proofs/)** using the [Lean proof assistant](https://lean-lang.org/) across 17 subjects, from constitutional amendments to quantum physics.

[Explore the site](https://ukituki.github.io/awesome-proofs/) · [Browse collections](https://ukituki.github.io/awesome-proofs/collections/) · [Download JSON](projects.json) · [Contribute](CONTRIBUTING.md)

## Contents

- [Start with a question](#start-with-a-question)
- [Reading lists](#reading-lists)
- [Subjects](#subjects)
- [Sources and reuse](#sources-and-reuse)

## Start with a question

- Can a trade satisfy the NBA salary cap? [Cap Lab](https://github.com/lblommesteyn/cap-lab-lean) compares a Lean model with a JavaScript implementation.
- Can an amendment break an existing law? [LeanVidhan](https://github.com/Kuberwastaken/leanvidhan) replays changes to India's Constitution.
- How should you combine AI judges that make similar mistakes? [JudgeFolio](https://github.com/Chao1208/judgefolio) applies portfolio theory.

Open a scope link to share the project on WhatsApp, save its preview or copy a README badge linking to that entry.

## Reading lists

- [Rules you can run](https://ukituki.github.io/awesome-proofs/collections/rules-you-can-run/) · Follow a written rule from legal text to a decision about a concrete case.
- [Proofs for AI](https://ukituki.github.io/awesome-proofs/collections/proofs-for-ai/) · Explore judge weighting, causal inference, model selection and sampling.
- [Markets & incentives](https://ukituki.github.io/awesome-proofs/collections/markets-incentives/) · Explore trade, truthful reporting, corporate leverage and auction design.
- [Law in Poland](https://ukituki.github.io/awesome-proofs/collections/law-in-poland/) · Compare teams working from Polish legislation, across constitutional and procedural law.
- [Models of nature](https://ukituki.github.io/awesome-proofs/collections/models-of-nature/) · See where mathematical assumptions meet physical and empirical observations.
- [Competing interpretations](https://ukituki.github.io/awesome-proofs/collections/competing-interpretations/) · Study what follows when a legal, philosophical or linguistic assumption changes.
- [Learning Lean](https://ukituki.github.io/awesome-proofs/collections/learning-lean/) · Start with textbook exercises, then explore how teams tackle larger proofs.
- [From model to software](https://ukituki.github.io/awesome-proofs/collections/from-model-to-software/) · Look at how formal models relate to deployed code through testing, compilation or proofs.

## Subjects

- **Law & policy** · [Law](#law) (46) · [Tax & trade](#tax--trade) (10)
- **Natural sciences** · [Physics](#physics) (8) · [Chemistry](#chemistry) (4) · [Life sciences](#life-sciences) (5) · [Earth science](#earth-science) (2)
- **Economics & finance** · [Economics](#economics) (16) · [Finance](#finance) (8)
- **Computing** · [Algorithms](#algorithms) (6) · [Hardware](#hardware) (6) · [Software](#software) (25)
- **AI & statistics** · [AI](#ai) (9) · [Statistics](#statistics) (6)
- **Mathematics** · [Mathematics](#mathematics) (14)
- **Society & culture** · [Society](#society) (6) · [Humanities](#humanities) (4) · [Philosophy](#philosophy) (5)

Entries describe what authors model and what they report checking. Some projects contain open questions, partial proofs or teaching exercises. We have not independently rebuilt the proofs. Select a project name to read its source or use the scope link to see assumptions and limitations.

## Law

- [African Law in Lean](https://github.com/lexifina/lean-africa-law) — Represents dated provisions from multiple African jurisdictions in a common model. [Scope](https://ukituki.github.io/awesome-proofs/p/african-law-in-lean/)
- [Australian Commonwealth Law](https://github.com/l0cka/lean-aus-law) — Audits the structure of Australian federal legislation using official compilations. [Scope](https://ukituki.github.io/awesome-proofs/p/australian-commonwealth-law/)
- [Austrian Law in Lean](https://github.com/haraldschilly/austrian-law-lean) — Checks Austrian statutes for conflicts, missing cases and exceptions that can never apply. [Scope](https://ukituki.github.io/awesome-proofs/p/austrian-law-in-lean/)
- [BNS Lean Check](https://github.com/pragyaangaur/BNS-Lean-Check) — Checks how India’s criminal code links definitions, sections and penalty clauses. [Scope](https://ukituki.github.io/awesome-proofs/p/bns-lean-check/)
- [boe2lean](https://github.com/alektebel/boe2lean) — Translates articles of Spain’s Workers’ Statute into Lean and tracks which rules can be expressed precisely. [Scope](https://ukituki.github.io/awesome-proofs/p/boe2lean/)
- [Brazilian Federal Law](https://github.com/lexifina/lean-brazil-law) — Tracks citations that became stale when amendments changed numbering. [Scope](https://ukituki.github.io/awesome-proofs/p/brazilian-federal-law/)
- [Canadian Law in Lean](https://github.com/richardsondx/lean-canadian-law) — Parses English and French federal acts and regulations, keeping repealed sections visible. [Scope](https://ukituki.github.io/awesome-proofs/p/canadian-law-in-lean/)
- [chiLEAN](https://github.com/maria-rcks/chiLEAN) — Reconstructs changes to Chile’s Constitution by replaying the amendments since 1980. [Scope](https://ukituki.github.io/awesome-proofs/p/chilean/)
- [Czech Law in Lean](https://github.com/thewulf7/lean-cz-law) — Uses official Czech legislative data to look for inconsistencies in statutes. [Scope](https://ukituki.github.io/awesome-proofs/p/czech-law-in-lean/)
- [Dutch Law in Lean](https://github.com/degrootruben/lean-dutch-law) — Computes which tagged references fail for each instrument. [Scope](https://ukituki.github.io/awesome-proofs/p/dutch-law-in-lean/)
- [DVNS Law](https://github.com/domgag96/dvns-law) — The authors report 1,647 findings across Italian national and regional legislation, including references to repealed provisions. [Scope](https://ukituki.github.io/awesome-proofs/p/dvns-law/)
- [EU Law in German](https://github.com/pzauner/eu-law-lean) — Turns selected European Union provisions into definitions and proofs of their consequences. [Scope](https://ukituki.github.io/awesome-proofs/p/eu-law-in-german/)
- [EU Law Lean](https://github.com/ValentinStrach/eu-law-lean) — Encodes selected compensation and time-limit rules. [Scope](https://ukituki.github.io/awesome-proofs/p/eu-law-lean/)
- [Food Law Lean](https://github.com/bryanquocle/food-law-lean) — Checks which US federal regulations and exemptions apply to a food processor. [Scope](https://ukituki.github.io/awesome-proofs/p/food-law-lean/)
- [German Federal Law](https://github.com/0hEve/lean-german-law) — Checks whether citations resolve inside a structural model of German legislation. [Scope](https://ukituki.github.io/awesome-proofs/p/german-federal-law/)
- [Gödel Americas](https://github.com/santiberis/godel-americas) — Compares constitutional amendment procedures through a model of political transitions. [Scope](https://ukituki.github.io/awesome-proofs/p/godel-americas/)
- [Hukum Indonesia](https://github.com/thoriqakbar0/hukum-id-lean) — Compiles selected rules from Indonesian legislation into deterministic calculations. [Scope](https://ukituki.github.io/awesome-proofs/p/hukum-indonesia/)
- [ICCPR in Lean](https://github.com/lszoszk/iccpr-lean) — Compares five authentic language versions of the International Covenant on Civil and Political Rights. [Scope](https://ukituki.github.io/awesome-proofs/p/iccpr-in-lean/)
- [Japanese Law Kernel](https://github.com/JUCK-Kurohasu/law-jp-lean) — Checks relationships among Japanese statutes retrieved from the e-Gov API. [Scope](https://ukituki.github.io/awesome-proofs/p/japanese-law-kernel/)
- [Kenya’s Constitution](https://github.com/DarthDanAmesh/CoK2010inLean4) — Expresses numerical requirements in Kenya’s 2010 Constitution as arithmetic statements. [Scope](https://ukituki.github.io/awesome-proofs/p/kenyas-constitution/)
- [KrLaw](https://github.com/CodeBBakGoSu/krlaw) — Audits South Korean legislation and records confidence separately from the evidence behind each finding. [Scope](https://ukituki.github.io/awesome-proofs/p/krlaw/)
- [Lean China Law](https://github.com/lean-cn-law/lean-cn-law) — Combines broad checks on statutes with selected executable models. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-china-law/)
- [LeanVidhan](https://github.com/Kuberwastaken/leanvidhan) — Replays India’s constitutional history by treating 106 amendments as 710 individual edits. [Scope](https://ukituki.github.io/awesome-proofs/p/leanvidhan/)
- [LegalLean](https://github.com/edu-ap/legal-lean) — Represents obligations, evidence and exceptions in a shared vocabulary for legal reasoning. [Scope](https://ukituki.github.io/awesome-proofs/p/legallean/)
- [Mexican Law in Lean](https://github.com/CoyStan/lean-mexican-law) — Maps 824 Mexican federal and state statutes and groups selected proofs into 20 modules. [Scope](https://ukituki.github.io/awesome-proofs/p/mexican-law-in-lean/)
- [Montréal Bylaws](https://github.com/hristovassilev/lean-montreal-law) — Examines how municipal bylaws assign fines and define eligibility. [Scope](https://ukituki.github.io/awesome-proofs/p/montreal-bylaws/)
- [New York Apartment Law](https://github.com/jkuncheria/nyc-apartment-law-lean) — Searches for the least livable apartment allowed by a model of 15 New York housing rules. [Scope](https://ukituki.github.io/awesome-proofs/p/new-york-apartment-law/)
- [New Zealand Employment Law](https://github.com/djcopp/nz-law-lean) — Checks links in New Zealand employment legislation using the official XML documents. [Scope](https://ukituki.github.io/awesome-proofs/p/new-zealand-employment-law/)
- [Nomystria](https://github.com/michalasobczak/nomystria-polskie-prawo-lean) — Checks references across the Constitution and 1,176 statutes in a 5 November 2026 snapshot. [Scope](https://ukituki.github.io/awesome-proofs/p/nomystria/)
- [PL Law Verify](https://github.com/Mati46p/pl-law-verify) — Builds a hierarchy of Polish statutory provisions from parliamentary records and checks it for inconsistencies. [Scope](https://ukituki.github.io/awesome-proofs/p/pl-law-verify/)
- [pllex](https://github.com/ok-co/pllex) — Converts Polish statutory text into typed duties, permissions and prohibitions. [Scope](https://ukituki.github.io/awesome-proofs/p/pllex/)
- [Polish Constitution](https://github.com/tajo48/lean-pl-konstytucja) — Turns the text of Poland’s 1997 Constitution into data for checking its internal references. [Scope](https://ukituki.github.io/awesome-proofs/p/polish-constitution/)
- [Polish Law Lean](https://github.com/mateuszkardas/polish-law-lean) — Checks broken references and the statutory basis for Polish regulations. [Scope](https://ukituki.github.io/awesome-proofs/p/polish-law-lean/)
- [PolishLawLean](https://github.com/marekkowalczyk/polish-law-lean) — Represents formal prerequisites for Polish civil procedure alongside published court decisions. [Scope](https://ukituki.github.io/awesome-proofs/p/polishlawlean/)
- [Portugalean](https://github.com/microchipgnu/portugalean) — Assigns stable identifiers down to article subdivisions. [Scope](https://ukituki.github.io/awesome-proofs/p/portugalean/)
- [PrecedentLean](https://github.com/vinicius-pi/PrecedentLean-Capstone) — Asks whether a ruling can be justified under every remaining reading of earlier decisions. [Scope](https://ukituki.github.io/awesome-proofs/p/precedentlean/)
- [Romanian Law in Lean](https://github.com/lexifina/lean-romania-law) — Distinguishes a repealed provision from a referenced act for which no consolidated text was available. [Scope](https://ukituki.github.io/awesome-proofs/p/romanian-law-in-lean/)
- [San Francisco Law](https://github.com/CyrusNuevoDia/lean-san-francisco-law) — Tests city election rules against examples that combine time limits and exceptions. [Scope](https://ukituki.github.io/awesome-proofs/p/san-francisco-law/)
- [SeldenLean](https://github.com/vinicius-pi/SeldenLean) — Studies precedents that agree on a decision but disagree about which facts supported it. [Scope](https://ukituki.github.io/awesome-proofs/p/seldenlean/)
- [Swedish Statute Book](https://github.com/GustavFredrikson/lean-swedish-law) — Checks citations across the Swedish statute book against provisions still in force. [Scope](https://ukituki.github.io/awesome-proofs/p/swedish-statute-book/)
- [Swiss Federal Law](https://github.com/swissspidy/lean-ch-law) — Audits Swiss federal legislation and sends suspected errors through individual review. [Scope](https://ukituki.github.io/awesome-proofs/p/swiss-federal-law/)
- [Taiwan’s Constitution](https://github.com/madeyexz/taiwan-law-lean) — Models successive versions of temporary provisions and additional articles. [Scope](https://ukituki.github.io/awesome-proofs/p/taiwans-constitution/)
- [Team Mirai · Japanese Law](https://github.com/team-mirai/jp-law-lean) — Checks cited provisions in a snapshot of nearly 9,000 Japanese legal instruments. [Scope](https://ukituki.github.io/awesome-proofs/p/team-mirai-japanese-law/)
- [Turkish Law in Lean](https://github.com/mfurkanakinci/lean-turkish-law) — Pairs a graph of Turkish statutory references with executable legal calculations. [Scope](https://ukituki.github.io/awesome-proofs/p/turkish-law-in-lean/)
- [UK Social Security](https://github.com/alecgard/uk-law-as-lean) — Looks for rules that conflict in UK social security legislation. [Scope](https://ukituki.github.io/awesome-proofs/p/uk-social-security/)
- [US Law in Lean](https://github.com/lexifina/lean-us-law) — Checks citations across US federal and state law and tracks different kinds of drafting errors. [Scope](https://ukituki.github.io/awesome-proofs/p/us-law-in-lean/)

## Tax & trade

- [Brazilian Tax Reform](https://github.com/kalbornoz-vibe/br-tax-lean) — Parses legislation into stable nodes, uses an LLM to triage candidates and models selected calculations in integer cents. [Scope](https://ukituki.github.io/awesome-proofs/p/brazilian-tax-reform/)
- [California & Federal Tax](https://github.com/Trinkle23897/lean-us-ca-tax) — Combines US federal and California tax calculations for the same household. [Scope](https://ukituki.github.io/awesome-proofs/p/california-federal-tax/)
- [El Salvador Tax Code](https://github.com/jnmarti/lean-tax-sv) — Represents six titles of a historical compilation of El Salvador’s tax code. [Scope](https://ukituki.github.io/awesome-proofs/p/el-salvador-tax-code/)
- [Impôts Lean](https://github.com/benfavre/impots-lean) — Connects French tax calculations to the legal provisions and administrative guidance behind them. [Scope](https://ukituki.github.io/awesome-proofs/p/impots-lean/)
- [Lean Tax Models](https://github.com/lexifina/lean-tax-models) — Composes tax models for 202 countries and territories using shared definitions of payments and entities. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-tax-models/)
- [Retirement Tax Proofs](https://github.com/peyton-thalman/retirement-tax-proofs) — Identifies where overlapping US tax rules can create sharp increases in a retiree’s marginal rate. [Scope](https://ukituki.github.io/awesome-proofs/p/retirement-tax-proofs/)
- [TradeLean](https://github.com/sonyabytes/trade-lean) — Relates a minimum regional value share to a maximum non-originating share under a common value basis. [Scope](https://ukituki.github.io/awesome-proofs/p/tradelean/)
- [UK Tax & Benefits](https://github.com/devitltduk/uk-tax-lean) — Computes UK tax and benefits for a model household in integer pence. [Scope](https://ukituki.github.io/awesome-proofs/p/uk-tax-benefits/)
- [US Tax Lean](https://github.com/nlaanait/us-tax-lean) — Pairs a model of IRC §351 with a JSON evaluator, an inventory of statutory clauses and mutation tests. [Scope](https://ukituki.github.io/awesome-proofs/p/us-tax-lean/)
- [USMCA in Lean](https://github.com/santiberis/lean-usmca) — Models selected rules from the North American trade agreement, including automotive origin requirements. [Scope](https://ukituki.github.io/awesome-proofs/p/usmca-in-lean/)

## Physics

- [Lean4PHYS](https://github.com/ShirleyLIYuxin/Lean4PHYS) — Tests whether language models can solve university physics problems in Lean. [Scope](https://ukituki.github.io/awesome-proofs/p/lean4phys/)
- [Lightlike](https://github.com/LightLikeProject/lightlike) — Brings together mathematical results behind quantum gravity, including spin foams and the geometry of general relativity. [Scope](https://ukituki.github.io/awesome-proofs/p/lightlike/)
- [PhysicsAI](https://github.com/gecrooks/PhysicsAI) — Pairs theoretical physics papers with Lean proofs and numerical checks. [Scope](https://ukituki.github.io/awesome-proofs/p/physicsai/)
- [PhysicsLogic](https://github.com/xiyin137/PhysicsLogic) — Reconstructs how papers in theoretical physics reach their conclusions from stated assumptions. [Scope](https://ukituki.github.io/awesome-proofs/p/physicslogic/)
- [Physlib](https://github.com/leanprover-community/physlib) — A community library collects reusable definitions, calculations and proofs organised around physics topics. [Scope](https://ukituki.github.io/awesome-proofs/p/physlib/)
- [Quantum Information Lectures](https://github.com/rodolfor-s/lean-quinfo-lectures) — Pairs quantum information lectures with Lean demonstrations and student projects. [Scope](https://ukituki.github.io/awesome-proofs/p/quantum-information-lectures/)
- [QuantumLib](https://github.com/Timeroot/Lean-QuantumInfo) — Combines work on quantum error correction, quantum information and computing around a shared Lean library. [Scope](https://ukituki.github.io/awesome-proofs/p/quantumlib/)
- [Thomas–Fermi–Choquard Uniqueness](https://github.com/OurGoldbachProofs/thomas-fermi-choquard-uniqueness) — Formalizes in Lean 4 that two nonnegative global ground states of the Thomas–Fermi–Choquard equation at the same admissible parameters agree almost everywhere after a translation. [Scope](https://ukituki.github.io/awesome-proofs/p/thomas-fermi-choquard-uniqueness/)

## Chemistry

- [Chemical Theories in Lean](https://github.com/ATOMSLab/LeanChemicalTheories) — Uses the mathematics of adsorption to show how chemical assumptions become formal proofs. [Scope](https://ukituki.github.io/awesome-proofs/p/chemical-theories-in-lean/)
- [FormalChem](https://github.com/FormalChem/FormalChem) — Organises reusable proofs in chemistry around a common mathematical library called ChemPaperLib. [Scope](https://ukituki.github.io/awesome-proofs/p/formalchem/)
- [FQChem](https://github.com/the-matter-lab/fqchem) — Links quantum chemistry papers to the Lean statements and proofs that reconstruct their results. [Scope](https://ukituki.github.io/awesome-proofs/p/fqchem/)
- [Stereolib](https://github.com/graviterra/stereolib) — Checks procedures for assigning labels to molecules based on their three-dimensional structure. [Scope](https://ukituki.github.io/awesome-proofs/p/stereolib/)

## Life sciences

- [BioLean](https://github.com/dbolser/BioLean) — Connects biological claims to ontology terms and publication identifiers, then checks how the claims fit together. [Scope](https://ukituki.github.io/awesome-proofs/p/biolean/)
- [DELPHI](https://github.com/fractastical/delphi) — Connects source-cited biological claims in a graph that software agents can query. [Scope](https://ukituki.github.io/awesome-proofs/p/delphi/)
- [EcoLib](https://github.com/jdhart81/ecolib) — Collects mathematical results from conservation science in a reusable Lean library. [Scope](https://ukituki.github.io/awesome-proofs/p/ecolib/)
- [LeanBio](https://github.com/fractastical/leanbio) — Organises proposed mathematical laws of biology across ecology, physiology and other disciplines. [Scope](https://ukituki.github.io/awesome-proofs/p/leanbio/)
- [Phylogenetic Inference](https://github.com/formal-phylogenetics/lean4-phylo-statistics) — Asks how much data it takes to recover an evolutionary tree and when inference can fail. [Scope](https://ukituki.github.io/awesome-proofs/p/phylogenetic-inference/)

## Earth science

- [Climate Science in Lean](https://github.com/richardsondx/lean-climate-science) — Defines quantities used to model energy balance, carbon stocks and climate feedbacks. [Scope](https://ukituki.github.io/awesome-proofs/p/climate-science-in-lean/)
- [Geophysics in Lean](https://github.com/richardsondx/lean-geophysics-climate) — Checks scaling relationships in simple models of magnetic fields, geothermal gradients and climate response. [Scope](https://ukituki.github.io/awesome-proofs/p/geophysics-in-lean/)

## Economics

- [AppliedModelingLib](https://github.com/nikhgarg/AppliedModelingLib) — Helps researchers translate economics papers into Lean and review the resulting proofs. [Scope](https://ukituki.github.io/awesome-proofs/p/appliedmodelinglib/)
- [Crawford–Sobel](https://github.com/Arthur742Ramos/crawford-sobel-lean) — Studies how a sender’s bias affects how much information reaches a receiver. [Scope](https://ukituki.github.io/awesome-proofs/p/crawfordsobel/)
- [EconCSLib](https://github.com/gametheoryinlean/EconCSLib) — Connects game theory, fair division, matching and auctions in a shared library for computational economics. [Scope](https://ukituki.github.io/awesome-proofs/p/econcslib/)
- [Game Theory in Lean](https://github.com/elazarg/GameTheory) — Models simultaneous and sequential games and includes algorithms for finding pure Nash equilibria. [Scope](https://ukituki.github.io/awesome-proofs/p/game-theory-in-lean/)
- [Hansen Books](https://github.com/djachoc/hansen-books-lean) — Links 3,673 records in drafts of Bruce Hansen’s textbooks. [Scope](https://ukituki.github.io/awesome-proofs/p/hansen-books/)
- [International Economics](https://github.com/LeanEconomics/InternationalEconomics) — Reconstructs models of cross-border trade, sovereign borrowing and exchange rates from Obstfeld and Rogoff. [Scope](https://ukituki.github.io/awesome-proofs/p/international-economics/)
- [Investment Guarantees](https://github.com/Arthur742Ramos/investment-guarantees-lean) — Studies incentive-compatible payments when market participants can invest. [Scope](https://ukituki.github.io/awesome-proofs/p/investment-guarantees/)
- [LeanEconomics](https://github.com/LeanEconomics/LeanEconomics) — Studies when a market with households facing uncertain earnings has a unique equilibrium interest rate. [Scope](https://ukituki.github.io/awesome-proofs/p/leaneconomics/)
- [LeanMicroeconomics](https://github.com/LeanEconomics/LeanMicroeconomics) — Formalizes microeconomic theory textbooks in Lean 4, including Kreps, Mas-Colell, Whinston and Green, Tirole, Osborne and Rubinstein, and Krishna. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-microeconomics/)
- [MathEconLib](https://github.com/matheconlib/matheconlib) — Builds shared definitions for auctions, strategic games and market equilibrium. [Scope](https://ukituki.github.io/awesome-proofs/p/matheconlib/)
- [Melitz Model in Lean](https://github.com/BjarneKnauf/melitz-lean) — Formalizes the static, free-entry Melitz (2003) model of trade with heterogeneous firms, proving that the closed and open economies each have a unique equilibrium and deriving the gains from trade. [Scope](https://ukituki.github.io/awesome-proofs/p/melitz-lean/)
- [Monetary Economics](https://github.com/LeanEconomics/MonetaryEconomics) — Connects Lean proofs about inflation and monetary policy to the equations in macroeconomics textbooks. [Scope](https://ukituki.github.io/awesome-proofs/p/monetary-economics/)
- [Open-Source Game Theory](https://github.com/ColombanD/open-source-game-theory) — Studies how cooperation changes when agents can inspect one another’s programs and search for proofs about them. [Scope](https://ukituki.github.io/awesome-proofs/p/open-source-game-theory/)
- [Private Forecast](https://github.com/Arthur742Ramos/private-forecast) — Formalises the incentive cost of reproducing outcomes across independent markets. [Scope](https://ukituki.github.io/awesome-proofs/p/private-forecast/)
- [Roberts’ Theorem](https://github.com/Arthur742Ramos/roberts-theorem-lean) — Shows when a mechanism that rewards truthful reporting must choose by weighted scores plus fixed offsets. [Scope](https://ukituki.github.io/awesome-proofs/p/roberts-theorem/)
- [Verified Economics](https://github.com/Salt-555/verified-economics) — Pairs readable claims on trade, prices and money with formal statements and assumptions. [Scope](https://ukituki.github.io/awesome-proofs/p/verified-economics/)

## Finance

- [American Put Convexity](https://github.com/robertmartin8/AmericanPutConvexity) — Proves that the logarithm of the exercise boundary of an American put option is convex when the dividend yield does not exceed the positive interest rate. [Scope](https://ukituki.github.io/awesome-proofs/p/american-put-convexity/)
- [Capital Structure](https://github.com/mzfrank/lean-capital-structure) — Murray Frank revisits classic capital structure models and asks whether greater profitability implies more borrowing. [Scope](https://ukituki.github.io/awesome-proofs/p/capital-structure/)
- [DeFi Kernel](https://github.com/CharlesHoskinson/defiformal) — Models financial operations as composable steps with permissions and balance checks. [Scope](https://ukituki.github.io/awesome-proofs/p/defi-kernel/)
- [Formal MathFin](https://github.com/formal-applied-math/formal-mathfin) — Covers mathematical results behind derivative pricing, portfolio choice and risk measurement. [Scope](https://ukituki.github.io/awesome-proofs/p/formal-mathfin/)
- [Formal Quant](https://github.com/roigecode/formal-quant) — Tracks how a financial policy passes evaluation and which exact program is then authorised to run. [Scope](https://ukituki.github.io/awesome-proofs/p/formal-quant/)
- [MathFinLib](https://github.com/formal-applied-math/mathfinlib) — A library of mathematical finance built on Mathlib, covering stochastic calculus, no-arbitrage theory, derivative pricing, fixed income, portfolio choice, risk measures and actuarial mathematics. [Scope](https://ukituki.github.io/awesome-proofs/p/mathfinlib/)
- [ReinsuranceLean](https://github.com/LAguilon/ReinsuranceLean) — Calculates how claims consume reinsurance coverage and how reinstatements restore it. [Scope](https://ukituki.github.io/awesome-proofs/p/reinsurancelean/)
- [US Equity Market Microstructure](https://github.com/MiquelNoguerAlonso/Formal-Verification) — Models how exchange rules allocate trades among competing orders in US equity markets. [Scope](https://ukituki.github.io/awesome-proofs/p/us-equity-market-microstructure/)

## Algorithms

- [AlgoLib](https://github.com/cslib-community/AlgoLib) — Provides executable algorithms and reusable definitions that follow textbook formulations. [Scope](https://ukituki.github.io/awesome-proofs/p/algolib/)
- [CLRS Lean](https://github.com/TankTechnology/CLRS-Lean) — Pairs selected chapters of Introduction to Algorithms with executable definitions and proofs. [Scope](https://ukituki.github.io/awesome-proofs/p/clrs-lean/)
- [Edmonds’ Blossom](https://github.com/oe-parks/Blossom) — Explores how to find the largest possible set of disjoint edges in a graph. [Scope](https://ukituki.github.io/awesome-proofs/p/edmonds-blossom/)
- [Functional Algorithms Design](https://github.com/cslib-community/fad) — Reworks examples from Algorithm Design with Haskell as Lean programs and proofs. [Scope](https://ukituki.github.io/awesome-proofs/p/functional-algorithms-design/)
- [Lean Quorum](https://github.com/starkbbk/lean-quorum) — Studies when two groups of voters must agree even if some participants misbehave. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-quorum/)
- [Lean Yjs](https://github.com/iasakura/lean-yjs) — Proves when two replicas of a collaboratively edited sequence converge despite different edit orders. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-yjs/)

## Hardware

- [Bare-metal Lean](https://github.com/unbalancedparentheses/lean4-baremetal) — Runs Lean programs directly on RISC-V hardware using a custom runtime. [Scope](https://ukituki.github.io/awesome-proofs/p/bare-metal-lean/)
- [Hesper](https://github.com/Verilean/hesper) — Lets developers write GPU shaders and tensor operations in Lean for WebGPU and CUDA. [Scope](https://ukituki.github.io/awesome-proofs/p/hesper/)
- [Lachesis](https://github.com/builtin-pb/Lachesis) — Models NVIDIA's PTX instruction set to prove that compiled GPU kernels, FlashAttention-4 among them, are free of races, undefined behaviour and hangs. [Scope](https://ukituki.github.io/awesome-proofs/p/lachesis/)
- [OpenVM](https://github.com/openvm-org/openvm-fv) — Checks whether OpenVM’s arithmetic circuits implement the intended RISC-V instructions. [Scope](https://ukituki.github.io/awesome-proofs/p/openvm/)
- [SP1 Hypercube](https://github.com/succinctlabs/sp1-lean) — Proves that rows satisfying a circuit’s constraints compute the expected RISC-V result. [Scope](https://ukituki.github.io/awesome-proofs/p/sp1-hypercube/)
- [Sparkle HDL](https://github.com/Verilean/sparkle) — Describes digital circuits as Lean functions that can be simulated and compiled to SystemVerilog. [Scope](https://ukituki.github.io/awesome-proofs/p/sparkle-hdl/)

## Software

- [Anneal](https://github.com/google/anneal) — Checks Rust programs against specifications, with verification obligations stated in Lean 4 and checked by its kernel. [Scope](https://ukituki.github.io/awesome-proofs/p/anneal/)
- [Cedar](https://github.com/cedar-policy/cedar-spec) — Models how Cedar policies decide whether to allow an action. [Scope](https://ukituki.github.io/awesome-proofs/p/cedar/)
- [code-proof](https://github.com/facebookresearch/code-proof) — An agent skill that uses Lean 4 to find bugs in real code and to prove their absence in C. [Scope](https://ukituki.github.io/awesome-proofs/p/code-proof/)
- [CSLib](https://github.com/leanprover/cslib) — Develops shared foundations for computer science and software verification in Lean. [Scope](https://ukituki.github.io/awesome-proofs/p/cslib/)
- [Dolev–Yao Cascade Protocols in Lean](https://github.com/lean-crypto-proofs/dolev-yao-lean) — Proves in Lean 4 the theorems on two-party cascade protocols (Theorems 1, 2 and 6) from Dolev and Yao's 1983 paper on the security of public key protocols. [Scope](https://ukituki.github.io/awesome-proofs/p/dolev-yao-lean/)
- [Harmonia](https://github.com/substratum-labs/harmonia) — Provides building blocks for modelling distributed systems with delayed messages and restarts. [Scope](https://ukituki.github.io/awesome-proofs/p/harmonia/)
- [Lean MLIR](https://github.com/opencompl/lean-mlir) — Helps compiler developers prove that local rewrites preserve the meaning of programs. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-mlir/)
- [Lean Token](https://github.com/Seinarukiro2/lean-token) — Models 28 token instructions and compares fixed and random scenarios against the existing program. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-token/)
- [lean-clarity](https://github.com/jakob-btc/lean-clarity) — Runs unchanged Clarity smart contracts in a Lean 4 model of Clarity versions 1 to 7 and lets users prove properties that hold for all inputs. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-clarity/)
- [Leanified Hoare Logic](https://github.com/facebookresearch/leanified-hoare-logic) — Defines a small imperative language with a formal semantics in Lean 4, four proof methods, a verification-condition generator, and an evaluation protocol with benchmarks for LLM provers. [Scope](https://ukituki.github.io/awesome-proofs/p/leanified-hoare-logic/)
- [Metaprogramming in Lean](https://github.com/leanprover-community/lean4-metaprogramming-book) — Teaches how to write programs that inspect expressions and automate proofs in Lean. [Scope](https://ukituki.github.io/awesome-proofs/p/metaprogramming-in-lean/)
- [Nyxis](https://github.com/NyxFoundation/nyxis) — A backend framework where the developer writes only a Cedar schema and policies, and Lean proves that no sequence of HTTP requests lets a user exceed their permissions. [Scope](https://ukituki.github.io/awesome-proofs/p/nyxis/)
- [OpenSSL TLS 1.3 in Lean](https://github.com/AxiomMath/lean-openssl) — Specifies the TLS 1.3 client in OpenSSL 4.1.0 and the cryptography it uses, with an RSA-PSS security proof. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-openssl/)
- [Perennial](https://github.com/mit-pdos/perennial) — Verifies functions in Go programs translated into Lean by the Goose toolchain. [Scope](https://ukituki.github.io/awesome-proofs/p/perennial/)
- [QueryBridge](https://github.com/anachronisticmonk/QueryBridge) — Translates supported jq expressions over JSON into SQL over corresponding relational data. [Scope](https://ukituki.github.io/awesome-proofs/p/querybridge/)
- [Raft Lean Squad](https://github.com/dsyme/raft-lean-squad) — Models how a Raft cluster maintains agreement as it elects leaders and appends entries. [Scope](https://ukituki.github.io/awesome-proofs/p/raft-lean-squad/)
- [Roblox Creator Docs](https://github.com/Vikmanou/lean-roblox-creator-docs) — Proves the exact output of checks over a pinned documentation snapshot. [Scope](https://ukituki.github.io/awesome-proofs/p/roblox-creator-docs/)
- [Shannon's Secrecy Systems in Lean](https://github.com/lean-crypto-proofs/secrecy-systems-lean) — Formalizes the theorems of Shannon's 1949 paper Communication Theory of Secrecy Systems in Lean 4, with a counterexample to Theorem 2 as printed. [Scope](https://ukituki.github.io/awesome-proofs/p/secrecy-systems-lean/)
- [Signal Code Verification](https://github.com/google-deepmind/code-verification) — Proves security properties of compiled AArch64 machine code from Signal’s libsignal library. [Scope](https://ukituki.github.io/awesome-proofs/p/signal-code-verification/)
- [Solana Transaction v2 Wire Format in Lean](https://github.com/0xNyk/txv2-lean) — Models the wire format of Solana transactions v1 and v2 in Lean 4, proving a decode-after-encode round trip and size bounds for transactions with ML-DSA-44 signers. [Scope](https://ukituki.github.io/awesome-proofs/p/txv2-lean/)
- [Solidity Lean](https://github.com/paradigmxyz/solidity-lean) — Defines an executable semantics of single-contract Solidity programs in Lean. [Scope](https://ukituki.github.io/awesome-proofs/p/solidity-lean/)
- [Specpack HTTP](https://github.com/tribrach-dev/specpack-http) — Encodes HTTP status handling and retry limits as configurable rules. [Scope](https://ukituki.github.io/awesome-proofs/p/specpack-http/)
- [SQL Equiv](https://github.com/evelynmitchell/sql_equiv) — Provides a typed SQL evaluator and tools to prove that queries yield identical results across databases. [Scope](https://ukituki.github.io/awesome-proofs/p/sql-equiv/)
- [Veil](https://github.com/verse-lab/veil) — Lets users specify state transition systems, such as distributed protocols, and check safety and liveness properties by model checking or interactive proof. [Scope](https://ukituki.github.io/awesome-proofs/p/veil/)
- [xv6iris](https://github.com/mit-pdos/xv6iris) — Reasons about compiled instructions in the xv6 operating system and its user programs. [Scope](https://ukituki.github.io/awesome-proofs/p/xv6iris/)

## AI

- [FlashProve](https://github.com/anthropics/FlashProve) — A research prototype of zero-knowledge proofs that let a provider show how closely a language model's replies follow weights fixed in advance. [Scope](https://ukituki.github.io/awesome-proofs/p/flashprove/)
- [Formal Quantization](https://github.com/jxia3/formal-quantization) — Bounds how far a neural network’s outputs can move after rounding its weights to lower precision. [Scope](https://ukituki.github.io/awesome-proofs/p/formal-quantization/)
- [FormalSLT](https://github.com/Robby955/FormalSLT) — Studies how much confidence to place in measured model error after model selection or repeated evaluation. [Scope](https://ukituki.github.io/awesome-proofs/p/formalslt/)
- [JudgeFolio](https://github.com/Chao1208/judgefolio) — Uses portfolio theory to weight LLM judges whose errors may be correlated. [Scope](https://ukituki.github.io/awesome-proofs/p/judgefolio/)
- [Lean Machine Learning](https://github.com/LeanMachineLearning/LML) — Collects reviewed definitions and foundational theorems for machine learning research. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-machine-learning/)
- [LeanRegret](https://github.com/eladhazan/LeanRegret) — A Lean 4 library of machine-checked regret and convergence bounds for optimization, online learning and control, with formal statements, proofs and exercise solutions for three textbooks. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-regret/)
- [ProvenChance](https://github.com/facebookresearch/ProvenChance) — Connects executable samplers to distributions and numerical error bounds. [Scope](https://ukituki.github.io/awesome-proofs/p/provenchance/)
- [Steepest Descent](https://github.com/leloykun/steepest-descent-lean) — Derives convergence bounds for steepest descent and relates them to training hyperparameters. [Scope](https://ukituki.github.io/awesome-proofs/p/steepest-descent/)
- [TorchLean](https://github.com/lean-dojo/TorchLean) — Uses a shared Lean definition to run, differentiate and reason about neural networks. [Scope](https://ukituki.github.io/awesome-proofs/p/torchlean/)

## Statistics

- [CausalOptim](https://github.com/sachsmc/causaloptim-lean) — Formalises a method for bounding causal effects when observed data cannot determine a single answer. [Scope](https://ukituki.github.io/awesome-proofs/p/causaloptim/)
- [CausalSmith](https://github.com/Jiyuan-Tan/CausalSmith) — Uses a Lean library of causal inference results to check additional theorems proposed by an AI research system. [Scope](https://ukituki.github.io/awesome-proofs/p/causalsmith/)
- [Open Causal Science](https://github.com/snu-causality-lab/open-causal-science) — Links causal inference papers to reusable proofs with explicit assumptions and source versions. [Scope](https://ukituki.github.io/awesome-proofs/p/open-causal-science/)
- [SampCert](https://github.com/leanprover/SampCert) — A verified implementation of randomized algorithms for differential privacy, including the discrete Gaussian sampler and key results in zero-concentrated differential privacy. [Scope](https://ukituki.github.io/awesome-proofs/p/sampcert/)
- [Spatial Statistics in Lean](https://github.com/yuiseki/LeanSpatialStatistics) — Studies what a finite set of observations can reveal about a quantity that varies across space. [Scope](https://ukituki.github.io/awesome-proofs/p/spatial-statistics-in-lean/)
- [Statlib](https://github.com/stat-lib/statlib) — A community Lean library for mathematical statistics, built with the Institute for Computer-Aided Reasoning in Mathematics (ICARM) at CMU. [Scope](https://ukituki.github.io/awesome-proofs/p/statlib/)

## Mathematics

- [Analysis I in Lean](https://github.com/teorth/analysis) — Formalises Terence Tao’s Analysis I textbook in Lean, following the book’s arrangement of definitions and proofs. [Scope](https://ukituki.github.io/awesome-proofs/p/analysis-i-in-lean/)
- [Equational Theories](https://github.com/teorth/equational_theories) — Maps which simple algebraic identities imply one another. [Scope](https://ukituki.github.io/awesome-proofs/p/equational-theories/)
- [Fermat’s Last Theorem](https://github.com/ImperialCollegeLondon/FLT) — Develops the mathematical machinery for a formal proof of Fermat’s Last Theorem. [Scope](https://ukituki.github.io/awesome-proofs/p/fermats-last-theorem/)
- [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) — Translates mathematical conjectures into precise Lean statements for research and evaluation. [Scope](https://ukituki.github.io/awesome-proofs/p/formal-conjectures/)
- [Formal Papers](https://github.com/google-deepmind/formal-papers) — Collects AI-generated Lean translations of mathematics and computer science papers. [Scope](https://ukituki.github.io/awesome-proofs/p/formal-papers/)
- [Liquid Tensor Experiment](https://github.com/leanprover-community/lean-liquid) — Reconstructs a key result from Peter Scholze’s work on liquid vector spaces. [Scope](https://ukituki.github.io/awesome-proofs/p/liquid-tensor-experiment/)
- [Lévy Looptrees and Lévy Maps](https://github.com/igor-kortchemski/levy-looptrees-maps) — Formalizes in Lean 4 the 25 numbered results of Random Lévy looptrees and Lévy maps by Kortchemski and Marzouk, some in a corrected or adapted form. [Scope](https://ukituki.github.io/awesome-proofs/p/levy-looptrees-maps/)
- [Mathematics in Lean](https://github.com/leanprover-community/mathematics_in_lean) — Pairs a mathematics textbook with interactive exercises in the Lean editor. [Scope](https://ukituki.github.io/awesome-proofs/p/mathematics-in-lean/)
- [Mathlib](https://github.com/leanprover-community/mathlib4) — Provides the shared mathematical definitions and theorems used by many Lean 4 projects. [Scope](https://ukituki.github.io/awesome-proofs/p/mathlib/)
- [Natural Number Game](https://github.com/leanprover-community/NNG4) — Teaches Lean tactics through a browser game in which players prove facts about natural numbers. [Scope](https://ukituki.github.io/awesome-proofs/p/natural-number-game/)
- [Perfectoid Spaces](https://github.com/leanprover-community/lean-perfectoid-spaces) — Translates the definition of a perfectoid space into Lean’s type system. [Scope](https://ukituki.github.io/awesome-proofs/p/perfectoid-spaces/)
- [Polynomial Freiman–Ruzsa](https://github.com/teorth/pfr) — Formalises a proof of Marton’s conjecture about the structure of sets with small sumsets. [Scope](https://ukituki.github.io/awesome-proofs/p/polynomial-freimanruzsa/)
- [Prime Number Theorem](https://github.com/AlexKontorovich/PrimeNumberTheoremAnd) — Develops proofs about how frequently primes occur and the size of the approximation error. [Scope](https://ukituki.github.io/awesome-proofs/p/prime-number-theorem/)
- [Quantum Topology in Lean](https://github.com/formal-math-library/quantum-topology) — A Lean 4 library of quantum topology and nearby mathematics, including knots and braids, 3- and 4-manifolds, quantum groups, tensor categories and topological field theories. [Scope](https://ukituki.github.io/awesome-proofs/p/quantum-topology/)

## Society

- [Banks Set Manipulation](https://github.com/0xAttrition/banks-group-manipulation) — Gives an existence proof that a coalition with strict rankings can manipulate the Banks voting rule in the stated sense. [Scope](https://ukituki.github.io/awesome-proofs/p/banks-set-manipulation/)
- [Cap Lab](https://github.com/lblommesteyn/cap-lab-lean) — Checks NBA trades against salary matching, roster limits and draft pick rules. [Scope](https://ukituki.github.io/awesome-proofs/p/cap-lab/)
- [Maskin’s Implementation Theorem](https://github.com/Arthur742Ramos/maskin-nash-implementation-lean) — Asks when the equilibrium outcomes of a game match the outcomes a collective decision rule prescribes. [Scope](https://ukituki.github.io/awesome-proofs/p/maskins-implementation-theorem/)
- [Social Choice Theory in Lean](https://github.com/asouther4/lean-social-choice) — Formalises how individual preferences can be combined into collective choices. [Scope](https://ukituki.github.io/awesome-proofs/p/social-choice-theory-in-lean/)
- [SocialChoiceLean](https://github.com/DominikPeters/SocialChoiceLean) — Examines which fairness and incentive requirements a voting rule can satisfy together. [Scope](https://ukituki.github.io/awesome-proofs/p/socialchoicelean/)
- [Verified Social Choice](https://github.com/chasenorman/verified-encodings-social-choice) — Translates a question about incompatible voting requirements into a Boolean satisfiability problem. [Scope](https://ukituki.github.io/awesome-proofs/p/verified-social-choice/)

## Humanities

- [Lean Ketubah](https://github.com/matanyall/lean-ketubah) — Models a Jewish marriage contract, including payment bounds, witnesses and dates. [Scope](https://ukituki.github.io/awesome-proofs/p/lean-ketubah/)
- [Linglib](https://github.com/linglib-community/linglib) — Puts competing linguistic theories on a shared set of definitions so researchers can compare their predictions. [Scope](https://ukituki.github.io/awesome-proofs/p/linglib/)
- [Nietzsche in Lean](https://github.com/jonbaldie/nietzsche) — Pairs models of Nietzsche’s philosophical arguments with bibliographic records for 26 selected works. [Scope](https://ukituki.github.io/awesome-proofs/p/nietzsche-in-lean/)
- [Verified Talmud](https://github.com/firstpair/verifiedtalmud) — Models rival interpretations of the same Talmudic rules for property damage. [Scope](https://ukituki.github.io/awesome-proofs/p/verified-talmud/)

## Philosophy

- [EthicsIR](https://github.com/1105623876/EthicsIR) — Assumes that prior involvement changes the burden of justifying intervention. [Scope](https://ukituki.github.io/awesome-proofs/p/ethicsir/)
- [PhilLib](https://github.com/erikplato/phillib) — Uses a small model inspired by Kant to ask whether a conceivable action can defeat its own purpose. [Scope](https://ukituki.github.io/awesome-proofs/p/phillib/)
- [Philosophy in Lean](https://github.com/PrototypeVersions/PhilosophyInLean) — Lets readers remove premises from philosophical arguments to see which conclusions still follow. [Scope](https://ukituki.github.io/awesome-proofs/p/philosophy-in-lean/)
- [The First Principle](https://github.com/emad-ii/tfp) — Formalises selected results about inference, probability and updating beliefs. [Scope](https://ukituki.github.io/awesome-proofs/p/the-first-principle/)
- [YangmingLean](https://github.com/xi-zhao/yangming-lean) — Turns interpretations of Wang Yangming’s philosophy into 100 tasks about what follows from stated assumptions. [Scope](https://ukituki.github.io/awesome-proofs/p/yangminglean/)

## Sources and reuse

The catalogue draws on primary project documentation, selected Lean files and [Awesome Formal Law](https://github.com/lexifina/awesome-formal-law). Each [project record](projects.json) links to its evidence and records a review date.
See also the [Lean community project directory](https://leanprover-community.github.io/lean_projects.html).

The directory was compiled with AI assistance. [Cite the dataset](CITATION.cff).

The catalogue data, README and original editorial content are dedicated to the public domain under [CC0 1.0](LICENSE-DATA). Site code and scripts use the [MIT licence](LICENSE). Listed projects and their datasets retain their own terms. See [Contributing](CONTRIBUTING.md) to add a project or correct an entry.
