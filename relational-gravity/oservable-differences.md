# URG — Observable Differences and Experimental Constraints

### Research Note 01 | UARS Theory

**Subject:** Distinguishing UARS Relational Gravity from General Relativity  
**Status:** Theoretical Investigation  
**Version:** 0.1.0  
**Date:** December 2026

**Version note:** This note documents the earlier lapse-only, fixed-spatial-metric toy model. URG v1 has since been specified as a relational interpretation of the massless Jordan-frame Brans–Dicke L1 baseline; it introduces no independent gravity equations. The lapse-only model remains excluded by the light-deflection test and is not the URG v1 baseline. See [`relational-gravity/readme.md`](readme.md) and [`FORMALIZATION.md`](../FORMALIZATION.md).

---

## 1. Research Objective

The central objective is to determine whether UARS Relational Gravity (URG) makes experimentally distinguishable predictions from standard General Relativity (GR).

The working hypothesis is:

> UARS Level 0 is an atemporal relational substrate. Conditional on an emergent Level 1, URG investigates whether gravitational effects can be represented through field-dependent signal propagation and effective geometry. The L0-to-L1 derivation remains open.

The current model decision is that URG v1 supplies an ontological interpretation of Brans–Dicke dynamics at L1. Differences from GR are conditional Brans–Dicke effects; no novel deviation is derived from UARS. A future model with distinct dynamics would require a separately specified version and its own observational tests.

---

## 2. Coordinate Speed vs. Physical Speed

This distinction is fundamental to the entire investigation.

Consider a static metric:

\[
ds^2=-N^2(\mathbf{x})c^2dt^2+h_{ij}dx^idx^j
\]

For light:

\[
ds^2=0
\]

Consequently:

\[
\frac{d\ell}{dt}=Nc
\]

where:

\[
d\ell^2=h_{ij}dx^idx^j
\]

This gives a position-dependent coordinate propagation speed:

\[
c_{\text{coord}}(\mathbf{x})=N(\mathbf{x})c
\]

However, a local observer measures proper time:

\[
d\tau=Ndt
\]

Therefore:

\[
\boxed{c_{\text{local}}=\frac{d\ell}{d\tau}=c}
\]

**Conclusion:** A gravitationally dependent coordinate speed of light does not establish that the locally measured physical speed of light varies.

Standard GR already permits position-dependent coordinate propagation speeds.

For URG to make a genuinely different prediction, it must specify an observable physical effect that cannot be eliminated through a coordinate transformation or a change of units.

---

## 3. Existing Experimental Constraints

### 3.1. Cassini: Shapiro Delay and Light Propagation

**Experiment:** Cassini Solar Conjunction Experiment (2003).

The experiment measured the frequency shift of radio signals travelling between Earth and the Cassini spacecraft as they passed close to the Sun.

Result:

\[
\gamma-1=(2.1\pm2.3)\times10^{-5}\quad(1\sigma)
\]

Here, \(\gamma\) is the Parameterized Post-Newtonian (PPN) parameter.

General Relativity predicts:

\[
\gamma=1
\]

**Source:** [Bertotti, Iess & Tortora, “A test of general relativity using radio links with the Cassini spacecraft,” Nature (2003)](https://www.nature.com/articles/nature01997). The paper reports the quoted central value and $1\sigma$ uncertainty; later summaries often quote the uncertainty scale $|\gamma-1|\lesssim2.3\times10^{-5}$, which is not a 95% interval.

**Implication for URG:**

The initial metric ansatz is:

\[
ds^2=-N^2c^2dt^2+d\ell^2
\]

with a fixed Euclidean spatial metric.

In the weak-field PPN approximation, this corresponds to:

\[
\gamma=0
\]

Standard GR requires:

\[
\gamma=1
\]

This is a major problem for the simplest URG formulation.

Changing only the temporal component of the metric while keeping the spatial geometry Euclidean does not reproduce observed gravitational light propagation.

In particular, it predicts only half the GR light deflection in the weak-field approximation.

**Research conclusion:** The simplest static-spatial-metric model is inconsistent with Cassini observations.

This does not exclude more sophisticated relational formulations.

### 3.2. MICROSCOPE: Equivalence Principle

**Experiment:** MICROSCOPE Mission, final results published in 2022.

The experiment compared the free-fall accelerations of titanium and platinum test masses.

Measured Eötvös parameter:

\[
\eta=
[-1.5\pm2.3_{\text{stat}}\pm1.5_{\text{syst}}]
\times10^{-15}
\]

No violation of the Weak Equivalence Principle was detected.

**Source:** [Physical Review Letters — MICROSCOPE Mission](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.129.121102)

**Implication for URG:**

If the propagation limit depends on gravitational fields, we must establish whether this dependence is universal.

For example:

\[
c_g=c_g(\Phi)
\]

must not introduce composition-dependent gravitational responses that violate the equivalence principle.

A viable URG formulation must explain why different materials and physical systems experience the same gravitational acceleration to the experimentally established precision.

### 3.3. Gravitational Redshift

Modern atomic clocks provide increasingly precise measurements of gravitational time dilation.

A 2023 laboratory experiment compared atomic clocks distributed across a vertical distance of approximately one centimetre.

Measured frequency gradient:

\[
(-12.4\pm0.7_{\text{stat}}\pm2.5_{\text{sys}})
\times10^{-19}/\text{cm}
\]

The result was consistent with GR.

**Source:** [Physical Review Letters — Gravitational Redshift at the Centimeter Scale](https://pmc.ncbi.nlm.nih.gov/articles/PMC10423269/)

**Implication for URG:**

Our model must reproduce:

\[
\frac{\Delta f}{f}\approx\frac{\Delta\Phi}{c^2}
\]

in the weak gravitational field approximation.

The important question is whether this effect emerges from changes in causal propagation or whether URG requires an independent mechanism governing clock frequencies.

### 3.4. Gravitational Waves: GW170817

One of the strongest experimental constraints comes from the simultaneous observation of gravitational waves and electromagnetic radiation from a binary neutron star merger.

**Event:** GW170817 / GRB 170817A.

Observed time difference:

\[
\Delta t=1.74\pm0.05\text{ s}
\]

The inferred constraint on the difference between gravitational-wave speed and light speed was:

\[
-3\times10^{-15}
<
\frac{v_g-c}{c}
<
7\times10^{-16}
\]

under the assumptions used in the original analysis.

**Source:** [LIGO Scientific Collaboration — GW170817](https://dcc.ligo.org/LIGO-P1700308/public)

**Implication for URG:**

If gravity is fundamentally a modification of causal propagation conditions, how do gravitational disturbances propagate?

We must distinguish:

- Electromagnetic propagation.
- Gravitational-wave propagation.
- Maximum causal propagation speed.

URG cannot simply assume that these three are identical without providing a theoretical justification.

### 3.5. Lorentz Invariance

Modern Michelson–Morley-type experiments have tested the isotropy of the speed of light with extraordinary precision.

A 2015 experiment constrained orientation-dependent relative frequency changes to approximately:

\[
10^{-18}
\]

with no significant violation detected.

**Source:** [Nature Communications — Test of Lorentz Invariance](https://www.nature.com/articles/ncomms9174)

**Implication for URG:**

A gravitationally dependent local propagation limit could introduce violations of local Lorentz invariance.

However, this depends on the underlying mathematical formulation.

A scalar gravitational dependence that preserves local Lorentz symmetry may be possible in a suitably constructed theory.

URG must specify its transformation properties.

---

## 4. Summary of Experimental Constraints

| Experiment | Observable | Experimental constraint | URG requirement |
|---|---|---|---|
| Cassini | PPN spatial curvature | \(\gamma-1=(2.1\pm2.3)\times10^{-5}\) | Reproduce \(\gamma\approx1\) |
| MICROSCOPE | Weak equivalence principle | Approximately \(10^{-15}\) | Universal gravitational response |
| Atomic clocks | Gravitational redshift | Approximately \(10^{-18}\) frequency measurements | Reproduce gravitational clock-rate differences |
| GW170817 | Gravitational-wave speed | Difference from light speed constrained to approximately \(10^{-15}\) | Explain propagation-speed agreement |
| Michelson–Morley | Lorentz invariance | Approximately \(10^{-18}\) frequency sensitivity | Preserve local Lorentz invariance |

These are not direct tests of URG. They are existing constraints that any viable implementation must satisfy.

---

## 5. Potential Observable Differences Between URG and GR

### 5.1. Gravitational Dependence of Locally Measured Propagation Speed

The most direct prediction would be:

\[
c_{\text{local}}=c_g(\Phi)
\]

If physically measurable, this represents a deviation from standard GR.

Potential experiments:

- Optical cavity comparisons at different gravitational potentials.
- Atomic clock and optical frequency comparisons.
- Interferometric measurements at different elevations.
- Satellite-based frequency and propagation experiments.

However, a varying dimensional constant is not independently observable without specifying measurement standards.

Experiments must measure dimensionless quantities, such as frequency ratios or ratios of propagation speeds to other physical reference scales.

**Potential discriminator:** A reproducible gravitational-potential-dependent variation in a dimensionless observable associated with local light propagation.

### 5.2. Frequency-Dependent Gravitational Propagation

An additional hypothesis could be:

\[
c_g=c_g(\Phi,\omega)
\]

This could produce:

- Frequency-dependent propagation delays.
- Gravitational dispersion.
- Different propagation characteristics for different frequency bands.

GR in vacuum does not predict this type of gravitational dispersion for electromagnetic waves in the standard classical framework.

Potential experiments:

- Multi-frequency radio astronomy.
- Pulsar timing.
- Gamma-ray burst observations.
- Broadband gravitational-wave observations.

This would be an additional hypothesis, not a necessary consequence of variable \(c_g(\Phi)\).

### 5.3. Differences Between Electromagnetic and Gravitational Propagation

URG could investigate whether:

\[
c_{\text{EM}}(\Phi)\neq c_{\text{GW}}(\Phi)
\]

or whether both are governed by a common propagation function:

\[
c_{\text{EM}}(\Phi)
=
c_{\text{GW}}(\Phi)
=
c_g(\Phi)
\]

The latter is the simpler assumption and is strongly constrained by GW170817.

A deviation could potentially be observable through simultaneous electromagnetic and gravitational-wave observations.

### 5.4. Strong-Field Gravitational Propagation

Black holes provide a different testing environment.

URG should investigate:

- Photon trajectories near black holes.
- Photon spheres.
- Black-hole shadow dimensions.
- Gravitational time delays.
- Propagation near event horizons.

A variable propagation limit could produce different predictions for the photon sphere or black-hole shadow if its functional dependence differs from the GR metric.

The Event Horizon Telescope observations provide a possible observational framework for such comparisons.

### 5.5. Gravitational-Wave Propagation Over Cosmological Distances

If gravitational propagation is governed by a gravitationally dependent causal limit, cosmological observations could reveal accumulated deviations.

Potential observables:

- Gravitational-wave luminosity distances.
- Electromagnetic versus gravitational-wave arrival times.
- Frequency-dependent propagation.
- Modified gravitational-wave dispersion.

These observations could potentially distinguish URG from GR even if local weak-field predictions are nearly identical.

This requires an explicit dynamical model.

---

## 6. Critical Mathematical Problem: PPN Parameter Gamma

This is the most important finding of the preliminary investigation.

Compare the weak-field metric of GR with the initial URG ansatz.

### 6.1. General Relativity

In isotropic coordinates:

\[
ds^2=
-\left(1-\frac{2U}{c^2}\right)c^2dt^2
+
\left(1+\frac{2\gamma U}{c^2}\right)d\ell^2
\]

For GR:

\[
\gamma=1
\]

### 6.2. Initial URG Formulation

The proposed metric:

\[
ds^2=
-\left(1-\frac{2U}{c^2}\right)c^2dt^2
+
d\ell^2
\]

Therefore:

\[
\gamma=0
\]

But Cassini measurements require:

\[
\gamma\approx1
\]

This means the simplest URG model fails an existing experimental test.

We should not ignore this result.

### 6.3. Revised Relational Interpretation

A possible research strategy is to distinguish the atemporal Level-0 substrate from the effective Level-1 geometry reconstructed from causal propagation.

Define:

\[
h_{ij}^{(0)}
\]

as a candidate Level-1 fixed spatial metric in the restricted ansatz under study; it is not the Level-0 UARS substrate.

Define:

\[
g_{ij}^{\text{eff}}
\]

as the effective spatial geometry reconstructed from causal propagation.

The distinction becomes:

\[
\boxed{
h_{ij}^{(0)}=\text{constant}
}
\]

while:

\[
g_{ij}^{\text{eff}}
=
F_{ij}(\Phi,\text{causal relations})
\]

This allows the fundamental substrate to remain static while its effective geometric representation changes.

However, it introduces an important question:

Are we genuinely replacing spacetime curvature with a relational mechanism, or simply reconstructing the same curved metric from a different mathematical foundation?

That is precisely what the research must establish.

---

## 7. Experimental Research Priorities

| Priority | Investigation | Purpose |
|---|---|---|
| P0 | Schwarzschild metric reconstruction | Determine whether URG can reproduce GR |
| P1 | PPN parameter gamma | Test spatial propagation effects |
| P2 | Gravitational redshift | Test clock-rate predictions |
| P3 | Local Lorentz invariance | Constrain physical variable-c models |
| P4 | Gravitational-wave propagation | Test causal propagation universality |
| P5 | Black-hole photon trajectories | Explore strong-field deviations |
| P6 | Cosmological propagation | Search for accumulated deviations |

The first priority is mathematical rather than experimental.

There is no reason to develop a new experimental prediction before establishing that the underlying model can reproduce known gravitational observations.

---

## 8. Conclusions

The preliminary investigation produces three important conclusions.

### Conclusion 1 — Coordinate Variation Is Insufficient

A gravitationally dependent coordinate speed of light already appears naturally in standard GR.

Therefore, it cannot independently establish URG as a new physical theory.

### Conclusion 2 — The Legacy Lapse-Only Toy Metric Is Experimentally Excluded

A fixed Euclidean spatial metric combined with a variable temporal component gives:

\[
\gamma=0
\]

whereas experiments require:

\[
\gamma\approx1
\]

### Conclusion 3 — The Relational Substrate Hypothesis Remains Open

A distinction between the atemporal Level-0 substrate and emergent Level-1 geometry may provide a mathematically viable direction.

However, we must establish whether it produces new physical predictions or merely reformulates GR.

---

## 9. Next Research Question

The central objective of URG Research Stage 02:

> Can the complete effective spacetime metric of General Relativity be reconstructed from causal propagation relations at Level 1, and can that Level-1 structure be derived from the atemporal Level-0 substrate?

Three mathematical approaches deserve investigation:

1. **Optical Geometry** — Reconstructing gravitational propagation through effective refractive properties of vacuum.
2. **Relational Geometry** — Deriving effective metric properties from causal relations between events.
3. **Emergent Spatial Geometry** — Recovering the spatial component of the GR metric from relational propagation constraints.

The third approach investigates whether effective spatial geometry can emerge at Level 1 from relational structure at Level 0. No spatial geometry is assumed to be part of the Level-0 substrate.

---

## 10. Research Position

URG has not yet demonstrated a measurable deviation from GR.

The legacy scalar propagation-speed model with fixed Euclidean spatial geometry does not reproduce existing observations. The selected Brans–Dicke baseline is assessed separately in the current formalization.

The next step is to determine whether a more general relational propagation model can reproduce the PPN parameters and, subsequently, whether it predicts experimentally distinguishable effects.

---

**Project:** Acherontinium  
**Research Domain:** Relational Gravity  
**Concept:** UARS Relational Gravity (URG)  
**Document:** Observable Differences and Experimental Constraints  
**Status:** Preliminary Research  
**Version:** 0.1.0
