# UARS Relational Gravity (URG)

### A Level-1 Physical Interpretation of Causal Propagation and Effective Geometry

**Part of the UARS Theory**

Status: Research Hypothesis  
Version: 0.3.0  
Domain: Theoretical Physics / Relational Gravity / General Relativity

---

## 1. Abstract

UARS Relational Gravity (URG) is a proposed physical interpretation at Level 1 of the UARS programme. Level 0 is the atemporal relational substrate; Level 1 is a conditional effective causal-metric description. URG investigates whether gravitational effects at Level 1 can be represented through field dynamics and effective geometry. Its selected baseline is a metric scalar–tensor model; a physically varying local signal speed is not assumed.

URG does not assume that spacetime is the Level-0 substrate or that the effective Level-1 geometry is static. URG v1 is the relational-ontology interpretation of its selected Brans–Dicke baseline. Observable differences from GR in v1 are Brans–Dicke model effects, not new effects derived from UARS; the L0-to-L1 map remains open.

The central hypothesis is:

> At Level 1, gravitational fields may be represented by coupled matter and metric/scalar dynamics that determine effective causal propagation and geometry. This representation is conditional on the emergence of Level 1 from the atemporal Level-0 substrate, a derivation that remains open.

URG v1 tests whether the specified Brans–Dicke baseline recovers established GR predictions within observational bounds. It has no independent URG field equations.

This is a research hypothesis, not an established physical theory.

## Current Research State (2026-12-27)

**Selected Level-1 baseline:** massless Jordan-frame Brans–Dicke scalar–tensor gravity with constant
$\omega_{\mathrm{BD}}>-3/2$, zero scalar potential, positive $\phi$, and universal
Jordan-metric coupling of matter.

**What is established within the present URG working model**

- The Level-1 baseline has been made concrete by specifying an action and its field equations.
- Matter follows Jordan-metric geodesics; the scalar is sourced by the trace of the matter stress tensor.
- The baseline gives $\gamma=(\omega_{\mathrm{BD}}+1)/(\omega_{\mathrm{BD}}+2)$ and
  $\beta=1$.
- The commonly quoted Cassini uncertainty-scale constraint is translated into the approximate
  bound $\omega_{\mathrm{BD}}\gtrsim4.35\times10^4$. This is not a 95% confidence interval.
- The fixed-spatial-metric, lapse-only $c_g$ ansatz is retained only as a rejected/restricted toy
  model: its weak-field $\gamma=0$ is incompatible with the light-deflection benchmark.

**What has not been established**

- No derivation of Level 1 from the atemporal UARS Level-0 substrate exists yet.
- No independent URG field equations or novel observable effect have been derived. The current
  Level-1 predictions are Brans–Dicke predictions.
- The selected model has not been demonstrated to satisfy the full set of solar-system,
  binary-pulsar, strong-field, gravitational-wave, and cosmological constraints.
- A source-dependent scalar-radiation amplitude, detector strain, and binary waveform have not
  been calculated.
- The README refers to `derivations.md`; the current-state update does not independently certify
  that file's contents or reproduce its calculations.

**Immediate research priorities**

1. Audit the derivations and conventions (action variation, signs, units, PPN definitions, and
   Cassini constraint interpretation).
2. Complete a transparent weak-field solution and compare all relevant PPN observables.
3. Test the model against independent binary-pulsar and gravitational-wave constraints.
4. Develop strong-field and cosmological solutions, or document where the massless constant-coupling
   baseline is excluded.
5. Formulate a mathematically explicit L0-to-L1 emergence map; do not identify the Brans–Dicke
   baseline with a derivation from UARS.
6. Only then assess whether a distinct, testable URG prediction exists beyond the selected
   Brans–Dicke model.

The current baseline is therefore a **constrained phenomenological Level-1 implementation of the
URG interpretation**, not yet a derived UARS gravity theory or a validated alternative to GR.



---

## 2. Foundational Hypothesis

URG proposes a distinction between:

1. **Level-0 substrate** — the atemporal UARS relational ontology, with no primitive physical spacetime.
2. **Level-1 causal relations** — an effective order connecting emergent physical events.
3. **Causal propagation** — signal behavior described at Level 1.
4. **Gravitational influence** — a proposed field-dependent modification of Level-1 propagation conditions.
5. **Effective geometry** — a metric description reconstructed at Level 1, which may be curved.

In this framework, gravitational effects may be represented by variations in causal-propagation conditions at Level 1, without treating spacetime geometry as primitive at Level 0.

The hypothesis does not assume that spacetime is merely an illusion or that physical geometry is unobservable.

Instead, it questions whether geometric curvature is fundamental or an effective description of a deeper relational structure.

---

## 3. Fundamental Principles

### 3.1. Level-0 Atemporality and Level-1 Effective Geometry

The Level-0 UARS substrate is atemporal and does not presuppose physical space or spacetime.

The Level-1 effective geometry may be dynamic or curved. Whether it can be derived from Level 0 is open.

The fixed-spatial-metric ansatz studied below is one restricted Level-1 model, not a definition of UARS or a universal URG postulate.

### 3.2. Primacy of Causal Relations

Physical events are connected through causal relationships.

The causal structure is treated as a fundamental component of physical reality rather than merely a mathematical consequence of spacetime geometry.

### 3.3. Matter Coupling and Propagation

The concrete L1 baseline selected for URG is massless Jordan-frame Brans–Dicke scalar–tensor gravity with universal metric coupling of matter. In this baseline, matter, clocks, and electromagnetic signals couple to the same effective metric. The locally measured vacuum light speed is therefore the metric light speed; a coordinate propagation speed may vary with coordinates and the metric.

This choice replaces the earlier ungrounded postulate of a physically varying local propagation limit as the immediate baseline. A distinct model with varying locally measured speed would need additional fields or non-universal couplings and separate observational tests.

### 3.4. Effective Geometric Description

Observed gravitational phenomena may be described geometrically even if the underlying mechanism is relational.

Consequently, spacetime curvature could represent an effective description of variations in causal propagation.

### 3.5. Physical Observability

URG must distinguish between coordinate-dependent effects and physically measurable variations.

A change in coordinate speed of light alone does not establish a variation in the locally measured physical speed of light.

This distinction is fundamental to the development and experimental evaluation of the hypothesis.

---

## 4. Concrete L1 Model: Massless Jordan-Frame Brans–Dicke

The selected baseline makes URG's L1 dynamics concrete while leaving its L0 emergence question open. In units $c=1$ and signature $(-,+,+,+)$, choose a positive scalar $\phi$, constant coupling $\omega_{\mathrm{BD}}>-3/2$, zero scalar potential, and universal coupling of matter to the Jordan metric:

$$S=\frac{1}{16\pi}\int \mathrm{d}^4x\sqrt{-g}\left[\phi R-\frac{\omega_{\mathrm{BD}}}{\phi}\nabla_\mu\phi\nabla^\mu\phi\right]+S_{\mathrm m}[g_{\mu\nu},\psi].$$

Variation gives

$$G_{\mu\nu}=\frac{8\pi}{\phi}T_{\mu\nu}+\frac{\omega_{\mathrm{BD}}}{\phi^2}\left(\nabla_\mu\phi\nabla_\nu\phi-\frac12 g_{\mu\nu}(\nabla\phi)^2\right)+\frac{1}{\phi}\left(\nabla_\mu\nabla_\nu\phi-g_{\mu\nu}\Box\phi\right),\qquad \Box\phi=\frac{8\pi T}{2\omega_{\mathrm{BD}}+3}.$$

Here $T_{\mu\nu}$ is the matter stress tensor and $T=g^{\mu\nu}T_{\mu\nu}$. Test bodies follow Jordan-metric geodesics; the scalar field is sourced by the trace $T$. The corresponding PPN parameters are $\gamma=(\omega_{\mathrm{BD}}+1)/(\omega_{\mathrm{BD}}+2)$ and $\beta=1$. Cassini reported $\gamma-1=(2.1\pm2.3)\times10^{-5}$ at $1\sigma$; using the commonly quoted $|\gamma-1|\lesssim2.3\times10^{-5}$ scale gives $\omega_{\mathrm{BD}}\gtrsim4.35\times10^4$ for massless constant-coupling BD. This is an approximate uncertainty-scale limit, not a 95% interval. The Shapiro-delay formula and weak-field scalar profile are calculated in [`derivations.md`](../derivations.md). The scalar-profile bound is not a gravitational-wave strain prediction; source-dependent scalar radiation remains uncomputed.

This is a chosen and constrained L1 model, not a derivation from UARS Level 0. It does not implement a varying locally measured speed of light. The earlier lapse-only ansatz

$$ds^2=-c_g^2(\Phi)dt^2+h_{ij}dx^i dx^j$$

is retained only as a restricted toy model; its fixed spatial metric gives $\gamma=0$ in the weak-field parameterization and fails the observed light-deflection benchmark. It is not the selected baseline.

---

## 5. GR References, Calibration, and Model Outputs

URG compares its specified L1 model with GR; the categories below keep established GR results, observationally chosen inputs, and outputs of the selected model distinct.

| Quantity | GR reference / test | Status in the selected Brans–Dicke baseline |
|---|---|---|
| Light deflection and lensing | Weak-field PPN deflection | The equations predict $\gamma_{\mathrm{PPN}}=(\omega_{\mathrm{BD}}+1)/(\omega_{\mathrm{BD}}+2)$; observational agreement requires the Cassini-compatible range. |
| Shapiro time delay | Positive weak-field delay | The one-way weak-field logarithmic delay is derived in `derivations.md`; a fit to Cassini's two-way data and solar-plasma nuisance model remains future work. |
| Redshift | Ratio of static clock lapse factors | Derived for the model in the weak field; a strong-field source solution is still needed. |
| Orbits | Newtonian limit and post-Newtonian periapsis advance | Test-body geodesics and the PPN periapsis expression follow from the Jordan metric; strong-field binary dynamics is not covered. |
| Gravitational waves | Luminal tensor-wave speed | Tensor and scalar characteristics are luminal in vacuum for the massless model; extra scalar radiation is allowed, but its source-dependent amplitude is not calculated here. |
| Scalar sector | Scalar field and polarization/radiation | The static weak-field profile is bounded by $|\delta\phi|/\phi_0\lesssim4.9\times10^{-11}$ at the solar photosphere using the conventional Cassini-scale coupling limit; this is not a detector strain or a binary waveform prediction. |

The coupling $\omega_{\mathrm{BD}}$ is a free model input. The commonly quoted Cassini uncertainty-scale value $|\gamma-1|\lesssim2.3\times10^{-5}$ gives $\omega_{\mathrm{BD}}\gtrsim4.35\times10^4$ for massless constant-coupling BD; this approximate limit is not a 95% interval. Choosing a value in that range is observational calibration, not a value derived from UARS. The PPN formulas, Shapiro delay, redshift, orbit, and scalar profile are known consequences of Brans–Dicke theory, not novel results of URG. The earlier lapse-only $c_g$ toy model does not reproduce the GR benchmarks and remains a restricted ansatz.

---

## 6. Relationship to Relational Geometry

An important mathematical foundation of URG is the relationship between causal structure and spacetime geometry.

In Lorentzian geometry, causal structure determines the conformal class of the metric, while additional volume information is needed to recover the full metric.

This provides a useful research direction:

1. Investigate causal relations independently of metric curvature.
2. Determine whether propagation limits can reconstruct the relevant causal structure.
3. Investigate the additional information required to recover an effective metric.
4. Compare the reconstructed geometry with GR solutions.

The central question is whether gravitational geometry can emerge from a more fundamental description of causal relations and their propagation constraints.

---

## 7. Relationship to UARS Theory

URG is a specialized physical research direction within the broader Universal Atemporal Relational Substrate (UARS) programme.

The conceptual relationship is:

| UARS component | URG interpretation |
|---|---|
| UARS Level 0 | Atemporal relational substrate; no primitive spacetime |
| Emergence interface | Open mapping from Level 0 to Level 1 |
| Level 1 | Effective events, causal order, clocks, propagation, and metric description |
| URG interpretation | Proposed field-dependent propagation account of gravitation at Level 1 |
| Effective geometry | Potentially curved Level-1 metric description |

URG investigates whether gravitational phenomena can be understood as manifestations of constraints on causal relations.

This creates a conceptual connection between the relational foundations of UARS and the physical description of gravity.

It does not assume that the physical spacetime of Outer Civilizations and the achronous substrate of Inner Civilizations are mathematically identical.

---

## 8. Relationship to Velocity Matrix (VeloMatrix)

Velocity Matrix (VeloMatrix) is a complementary mathematical research track that investigates whether kinematic and relativistic relations among moving observers can support an operational reconstruction of local geometric information. It is not currently a derived component of URG, and its proposed emergence of inertia, mass, or gravity remains unproved.

Its relativistic relational matrix is defined by

$$\mathbb V_{ab}=-\frac{1}{c^2}g_{\mu\nu}u_a^\mu u_b^\nu.$$

For a known invertible four-velocity frame $U$, this is a Gram-matrix identity that can be algebraically inverted to recover the metric. That identity does not by itself establish metric-independent measurement: whether the required matrix can be obtained without metric-dependent calibration is the central operational question.

The current VeloMatrix work status is:

- VM-M01-A Doppler-based reconstruction is formalized but has not been physically conducted.
- VM-M01-C matrix-consistency testing is the accepted next step, including symmetry, rank, Lorentzian signature, noise sensitivity, and observer-subset stability.
- Minkowski reconstruction has a reported numerical error of approximately $7.77\times10^{-16}$ in the tested setup; this is a numerical consistency result, not experimental validation or independent metric detection.
- Metric-independent measurement, Schwarzschild/full-GR reconstruction, and the emergence of inertia, mass, or gravity remain open.

The interface with URG is exploratory. VeloMatrix asks whether geometry can be reconstructed from operational motion relations; URG asks what gravitational dynamics apply to an effective Level-1 metric and how that level could emerge from UARS Level 0. The URG-05 metric-free, dual, and holonomy work may connect these questions, but no formal bridge has yet been established.

See [`VELOCITY_MATRIX_THEORY.md`](../research/velocity-matrix/VELOCITY_MATRIX_THEORY.md) and [`VELOCITY_MATRIX_STATUS.md`](../research/velocity-matrix/VELOCITY_MATRIX_STATUS.md) for the separate theory and status notes.

---

## 9. Research Objectives

The development of URG is divided into several research stages.

### Stage 1 — Conceptual Formalization

- Specify the conditional L0-to-L1 interface.
- Formalize causal propagation and distinguish coordinate speeds from local measurements.
- Distinguish physical propagation limits from coordinate effects.
- Define the relationship between causal structure and effective geometry.

### Stage 2 — Mathematical Reconstruction

- Work out solutions of the selected Brans–Dicke field equations.
- Compare the weak- and strong-field metric with GR solutions.
- Determine the allowed coupling range from observations.

### Stage 3 — Physical Consistency

Evaluate compatibility with:

- Local Lorentz invariance.
- The equivalence principle.
- Gravitational redshift.
- Light deflection.
- Shapiro time delay.
- Orbital dynamics.
- Gravitational waves.

### Stage 4 — Experimental Constraints

Identify observable differences between URG and standard GR.

Investigate existing experimental constraints and determine whether the hypothesis predicts measurable deviations.

### Stage 5 — Generalization

Investigate whether the framework can describe:

- Rotating gravitational systems.
- Non-static gravitational fields.
- Gravitational radiation.
- Strong-field gravity.
- Cosmological gravitational phenomena.

---

## 10. Open Research Questions

The following questions remain unresolved.

1. Can the L0-to-L1 emergence interface be derived from UARS?
2. Does the specified Brans–Dicke baseline remain viable across solar-system, binary-pulsar, and cosmological tests?
3. What observationally allowed scalar-radiation or polarization signal distinguishes it from GR?
4. What extensions, if any, can represent field-dependent propagation without violating local constraints?
5. Is the effective metric an emergent representation of causal propagation or an independent physical structure?

These questions define the research program.

---

## 11. Fundamental Research Principle

URG does not seek to reject the experimental success of General Relativity.

Its purpose is to investigate whether the geometric description of gravity can be reconstructed from a more fundamental relational model.

The distinction is between:

**Geometric interpretation:**

Matter and energy determine spacetime curvature, and curvature governs physical motion.

**Relational interpretation:**

Matter and energy influence causal propagation conditions, and the resulting causal structure admits an effective geometric description.

The physical validity of the second interpretation must be established through mathematical consistency and experimental agreement.

---

## 12. Core Statement

> UARS Level 0 is atemporal. Conditional on an emergent Level 1, URG investigates whether gravitational effects can be represented by field-dependent causal propagation and effective geometry. The Level-0/Level-1 bridge remains undriven, and the Level-1 geometry may be curved.

---

## 13. Status and Scientific Position

UARS Relational Gravity is a speculative theoretical research hypothesis.

It is not currently an experimentally validated alternative to General Relativity.

Its scientific viability depends on:

- Mathematical consistency.
- Recovery of established GR predictions.
- Compatibility with existing experimental constraints.
- Identification of testable predictions.
- Independent verification.

The objective is to develop a rigorous mathematical framework before making claims about physical equivalence or superiority.

---

## 14. Terminology

| Term | Definition |
|---|---|
| URG | UARS Relational Gravity |
| Jordan metric | Effective L1 metric to which matter is universally coupled in the selected baseline |
| Causal Relation | Physical causal connection between events |
| Causal Propagation | Realization of causal influence |
| $c_g$ | Coordinate-dependent signal speed parameter where used; not a varying locally measured light speed in the selected baseline |
| Effective Geometry | Geometric representation of causal relationships |
| Gravitational Constraint | Modification of causal propagation conditions |

---

**Project:** Acherontinium  
**Research Domain:** Relational Gravity  
**Concept:** UARS Relational Gravity (URG)  
**Status:** Research Hypothesis  
**Version:** 0.2.0