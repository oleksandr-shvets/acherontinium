# Velocity Matrix (VeloMatrix) — Research Status

**Status date:** 2026-12-27  
**Overall maturity:** Formal framework under development; operational validation incomplete  
**Canonical next task:** VM-M01-C matrix-consistency testing

---

## 1. Executive status

VeloMatrix has a defined kinematic and relativistic matrix formulation. A relativistic Gram matrix built from observer four-velocities provides an algebraic route to reconstructing a metric when the relevant four-velocity frame is known. The main unresolved issue is whether the required data can be obtained through an operationally independent measurement protocol, rather than through assumptions or calibrations that already encode the metric being reconstructed.

The reported Minkowski reconstruction error of approximately $7.77\times10^{-16}$ demonstrates numerical consistency in the tested setup. It does not establish independent metric measurement, experimental validation, or a derivation of gravity.

## 2. Workstream status

| Workstream | Current state | Evidence / limitation | Next milestone |
|---|---|---|---|
| VM-1: Kinematic matrix | Formulated | $V=dX/dt$; application-specific matrix dimensions and conventions must be declared | Document canonical data layout and invariants |
| VM-2: Relational velocities | Formulated | $R_{ij}=v_i-v_j$ and relativistic pairwise inner products | Specify operational measurement and uncertainty model |
| Relativistic Gram matrix | Algebraically specified | $\mathbb V_{ab}=-g_{\mu\nu}u_a^\mu u_b^\nu/c^2$ | Audit sign, normalization, rank, and signature conventions |
| Minkowski reconstruction | Numerically checked | Reported numerical error: approximately $7.77\times10^{-16}$; not an independent measurement | Publish reproducible test and clarify input dependencies |
| VM-M01-A Doppler reconstruction | Formalized; not physically conducted | Protocol exists at the formal level; no experimental result | Implement and conduct the measurement procedure |
| VM-M01-C matrix consistency | Next accepted test | Rank, signature, symmetry, noise, and observer-subset stability | Run controlled synthetic and then measured-data tests |
| Metric-independent measurement | Open | Independence from metric-based calibration/inference is not demonstrated | Build an explicit operational-independence audit |
| URG-05 metric-free / dual / holonomy reconstruction | Exploratory | Potential interface with URG; not a completed metric reconstruction or gravity derivation | Formalize reconstruction assumptions and compare against GR cases |
| Minkowski-to-curved-spacetime extension | Incomplete | Schwarzschild and full-GR correspondence remain unfinished | Derive and test a curved-spacetime example |
| Inertia, mass, and gravity emergence | Unproved | No derivation currently establishes these effects from VeloMatrix | Keep as hypotheses; identify required dynamical postulates |

## 3. Immediate priorities

### P0 — Freeze conventions

- Declare the metric signature and four-velocity normalization.
- Distinguish the sign-reversed matrix $\mathbb V=-U^{\mathsf T}gU/c^2$ from the un-negated Gram matrix.
- For signature $(-,+,+,+)$, record that full-rank $\mathbb V$ has inertia $(1+,3-)$; the un-negated matrix has $(3+,1-)$. Avoid mixing these conventions in tests.

### P1 — Complete VM-M01-C

- Test symmetry and numerical conditioning.
- Verify rank no greater than four for data generated in a four-dimensional tangent space.
- Verify the convention-correct Lorentzian inertia.
- Stress-test noise, observer selection, and calibration perturbations.
- Report false-positive and failure cases, not only successful reconstructions.

### P2 — Audit operational independence

Trace every input used by VM-M01-A from raw observable to inferred matrix. Identify where assumptions about the metric, synchronization, clock rates, coordinate frames, or calibration enter. State which quantities are directly observed and which are model-dependent.

### P3 — Conduct the Doppler experiment

Only after the protocol and uncertainty model are fixed should the workstream report an experimental reconstruction. Distinguish synthetic validation from physical measurement.

### P4 — Extend geometric tests

Develop a curved-spacetime example, beginning with a clearly specified target such as a Schwarzschild exterior. Compare reconstructed and reference geometric quantities, and state the assumptions required for each comparison.

### P5 — Formalize the URG interface

Specify how VeloMatrix's local reconstruction, if operationally validated, would feed into URG's Level-1 causal-metric description. Do not infer Brans–Dicke field equations or UARS emergence from the Gram-matrix identity alone.

## 4. Relationship to URG and UARS

VeloMatrix is a complementary mathematical track, not a replacement for URG and not yet a component derived from UARS. It investigates the operational reconstruction of geometry from motion relations. URG investigates the gravitational dynamics of an effective Level-1 metric and the still-open bridge from UARS Level 0 to Level 1.

The URG-05 metric-free, dual, and holonomy work may provide a shared research interface. The connection remains exploratory until definitions, measurement assumptions, and reconstruction maps are written explicitly.

## 5. Claims register

| Claim | Current classification |
|---|---|
| Velocity matrices can represent kinematic systems | Definition / mathematical representation |
| Pairwise four-velocity inner products form a Gram matrix | Mathematical identity, conditional on a metric and four-velocities |
| The tested Minkowski reconstruction is numerically consistent | Numerical check in the tested setup |
| The metric can be measured independently of metric-based assumptions | Open; not established |
| Doppler reconstruction has been experimentally demonstrated | Not established; VM-M01-A is formalized but not physically conducted |
| VeloMatrix reconstructs Schwarzschild or full GR geometry | Incomplete |
| Mass or gravity emerges from the velocity matrix | Unproved hypothesis |
| VeloMatrix derives URG or the UARS L0-to-L1 map | Not established |

---

**Current decision:** prioritize measurement independence and VM-M01-C. Do not promote geometric emergence, mass/gravity emergence, or URG integration from hypothesis to result until the corresponding tests and derivations are complete.
