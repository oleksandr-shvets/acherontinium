# UARS Relational Gravity (URG) — Current-State Report

**As of:** 2026-12-27  
**Project:** Acherontinium  
**Research domain:** Relational Gravity  
**Status:** Research hypothesis; Level-1 baseline specified, UARS emergence bridge open  
**Basis:** The supplied URG README draft and the URG project decisions/context available in this conversation.

---

## 1. Executive assessment

URG has moved beyond its initial variable-propagation-speed sketch. Its current working baseline is a
massless Jordan-frame Brans–Dicke (BD) scalar–tensor model with universal metric coupling of matter.
This gives the research a concrete and mathematically recognizable Level-1 model to test.

The conceptual UARS claim remains separate: Level 0 is an atemporal relational substrate, while
Level 1 is a conditional effective causal-metric description. The map from Level 0 to Level 1 has
not been derived. Consequently, the BD equations are currently a selected phenomenological
implementation of the URG interpretation, not equations derived from UARS.

**Overall assessment:** conceptual framing is coherent and the Level-1 baseline is specified, but
the distinctive UARS-to-gravity mechanism and an independently testable URG prediction remain open.

## 2. Current architecture

| Layer | Current position | Maturity |
|---|---|---|
| UARS Level 0 | Atemporal relational substrate; no primitive physical spacetime | Foundational hypothesis |
| L0→L1 interface | Conditional emergence of effective events, causal order, clocks, propagation, and metric description | Not derived |
| Level 1 | Effective causal-metric description; geometry may be dynamic or curved | Conceptual framework |
| URG baseline | Massless Jordan-frame Brans–Dicke model | Specified working model |
| Observable sector | PPN and weak-field tests, with further strong-field/GW/cosmological tests pending | Partially assessed |\n| VeloMatrix interface | Relational velocity matrix and operational geometry reconstruction | Formal framework; experimental independence and GR extension open |

URG does not assert that spacetime is the Level-0 substrate, nor that the effective Level-1 geometry
must be static. It also does not assume a varying *locally measured* vacuum speed of light.

## 3. Related research track: Velocity Matrix (VeloMatrix)

VeloMatrix is a complementary mathematical project, not a completed derivation within URG. It studies whether motion relations among observers can be organized into a relativistic Gram matrix and whether that information can support an operational reconstruction of local geometry.

The relativistic matrix is

$\mathbb V_{ab}=-\frac{1}{c^2}g_{\mu\nu}u_a^\mu u_b^\nu.$

For a known invertible four-velocity frame, this is an algebraic identity that permits metric reconstruction. It does not prove that the metric has been measured independently of metric-dependent calibration or inference.

**Current VeloMatrix status:**

- VM-M01-A Doppler-based reconstruction is formalized but not physically conducted.
- VM-M01-C matrix-consistency testing is the accepted next task.
- Minkowski reconstruction has a reported numerical error of approximately $7.77\times10^{-16}$ in the tested setup; this is numerical consistency, not experimental validation.
- Metric-independent measurement remains unresolved; Schwarzschild/full-GR reconstruction and mass/gravity emergence remain incomplete or unproved.

The possible connection is through URG-05, which explores metric-free, dual, and holonomy reconstruction. This interface is exploratory: VeloMatrix does not currently derive the URG Brans–Dicke baseline, and URG does not yet supply a formal derivation of the VeloMatrix reconstruction programme.

See [the VeloMatrix theory note](../research/velocity-matrix/VELOCITY_MATRIX_THEORY.md) and [the VeloMatrix research status](../research/velocity-matrix/VELOCITY_MATRIX_STATUS.md).

## 4. Selected Level-1 model

The selected baseline uses:

- Positive scalar field $\phi$.
- Constant Brans–Dicke coupling $\omega_{\mathrm{BD}}>-3/2$.
- Zero scalar potential.
- Universal coupling of matter to the Jordan-frame metric.
- Units $c=1$ and signature $(-+++)$.

The action is

\[
S=\frac{1}{16\pi}\int d^4x\sqrt{-g}
\left[\phi R-\frac{\omega_{\mathrm{BD}}}{\phi}
\nabla_\mu\phi\nabla^\mu\phi\right]+S_m[g_{\mu\nu},\psi].
\]

The supplied README records the corresponding metric and scalar equations:

\[
G_{\mu\nu}=\frac{8\pi}{\phi}T_{\mu\nu}
+\frac{\omega_{\mathrm{BD}}}{\phi^2}
\left(\nabla_\mu\phi\nabla_\nu\phi-\frac12g_{\mu\nu}(\nabla\phi)^2\right)
+\frac{1}{\phi}\left(\nabla_\mu\nabla_\nu\phi-g_{\mu\nu}\Box\phi\right),
\]

\[
\Box\phi=\frac{8\pi T}{2\omega_{\mathrm{BD}}+3}.
\]

Matter, clocks, and electromagnetic signals couple to the same Jordan metric. Test bodies follow
its geodesics. In this setup the locally measured vacuum light speed is the metric light speed;
coordinate propagation speeds may vary with coordinates and metric components.

## 5. What has been achieved

### 4.1 Conceptual correction

The earlier idea of treating gravity immediately as a physically varying local propagation limit
was narrowed. A coordinate-dependent speed is not, by itself, evidence that a locally measured
physical speed varies.

### 4.2 A concrete baseline

The project selected a standard scalar–tensor action and recorded its field equations. This enables
well-defined comparisons with GR and existing constraints.

### 4.3 PPN constraint translation

For the massless constant-coupling BD baseline, the README gives

\[
\gamma=\frac{\omega_{\mathrm{BD}}+1}{\omega_{\mathrm{BD}}+2},
\qquad \beta=1.
\]

Using the commonly quoted Cassini uncertainty-scale value
$|\gamma-1|\lesssim2.3\times10^{-5}$ gives approximately

\[
\omega_{\mathrm{BD}}\gtrsim4.35\times10^4.
\]

This is an approximate scale inferred from the quoted uncertainty, **not a 95% confidence interval**.
It is an observational constraint on the chosen BD model, not a parameter derived from UARS.

### 4.4 Earlier toy model demoted

The lapse-only ansatz

\[
ds^2=-c_g^2(\Phi)dt^2+h_{ij}dx^idx^j
\]

with fixed spatial metric remains only as a restricted toy model. Its weak-field PPN value
$\gamma=0$ fails the observed light-deflection benchmark. It is not the selected URG baseline.

## 6. What the current model does and does not establish

**It does establish, at the level of the selected model:**

- A definite action and a stated set of field equations.
- Universal Jordan-metric matter coupling.
- The model's PPN expressions for $\gamma$ and $\beta$.
- A useful approximate Cassini-scale lower bound on $\omega_{\mathrm{BD}}$.
- Luminal vacuum characteristics for tensor and scalar modes in the stated massless model.

**It does not establish:**

- A derivation of the Level-1 model from UARS Level 0.
- New field equations independent of Brans–Dicke theory.
- A novel observable deviation from GR.
- Full viability against solar-system, binary-pulsar, strong-field, gravitational-wave, or
  cosmological data.
- A source-dependent scalar-radiation amplitude, detector strain, or binary waveform.
- That the scalar weak-field profile is a gravitational-wave strain prediction.

The README refers to a separate `derivations.md` for weak-field calculations. That file was not part
of the supplied source material for this report, so its detailed derivations have not been audited
here.

## 7. Open research questions

1. What mathematical structure maps the atemporal Level-0 relational substrate to Level-1 causal
   order, clocks, propagation, and effective metric geometry?
2. Can the selected massless constant-coupling BD model survive the combined solar-system,
   binary-pulsar, gravitational-wave, and cosmological constraints?
3. What scalar radiation or polarization is allowed, and what source-dependent signal follows for
   realistic systems?
4. Can any extension represent field-dependent propagation while preserving local constraints and
   universal matter coupling where required?
5. Is the effective metric reconstructible from causal structure plus additional volume information,
   and what are the precise reconstruction assumptions?
6. What prediction, if any, distinguishes URG from the underlying BD baseline and from GR?

## 8. Recommended next work, in dependency order

| Priority | Work item | Expected output |
|---|---|---|
| P0 | Audit `derivations.md` against the action and conventions | Verified derivation note with assumptions and checks |
| P1 | Complete weak-field metric and PPN audit | Explicit $\gamma,\beta$, deflection, Shapiro delay, redshift, and orbit comparison |
| P2 | Check independent observational sectors | Constraint matrix covering solar system, binary pulsars, GW propagation/radiation, cosmology |
| P3 | Solve representative strong-field systems | Clearly scoped compact-object and binary results, or documented exclusions |
| P4 | Formalize the UARS L0→L1 map | Definitions, assumptions, and a derivation or explicit no-go/unknown result |
| P5 | Identify discriminating predictions | A falsifiable observable not merely inherited from BD |

The order matters: do not present a UARS derivation or novel URG prediction before the relevant
mathematical work exists.

## 9. Suggested repository/document structure

- `README.md` — concise project definition, selected baseline, current status, limitations, and roadmap.
- `derivations.md` — detailed calculations, with assumptions and reproducibility checks.
- `RESEARCH_STATUS.md` — dated research-state report and decision log.
- Future notes should separate (a) UARS foundational claims, (b) assumptions of the chosen
  Level-1 model, (c) standard consequences of Brans–Dicke theory, and (d) genuinely new URG results.

## 10. Scientific positioning

URG should continue to be presented as a speculative research hypothesis. It does not currently
constitute an experimentally validated alternative to GR. Its near-term value is to provide a
disciplined route for investigating whether an effective geometric description of gravity can be
related to a more fundamental relational ontology.

A result that the selected BD baseline is excluded by a class of observations would be a useful
research result, not a failure of the broader UARS programme. The framework should preserve that
distinction and avoid treating agreement with GR/BD benchmarks as evidence for the un-derived
Level-0 mechanism.

---

**Report conclusion:** URG currently has a defined Level-1 BD baseline and a clearly identified
conceptual gap: the L0→L1 emergence mechanism. The next milestone is a verified derivation and
observational audit, followed by formalization of the emergence interface. No claim of GR
equivalence, superiority, or a novel URG effect is warranted at this stage.
