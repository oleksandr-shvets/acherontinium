# Velocity Matrix (VeloMatrix) — Theory Note

**As of:** 2026-12-27  
**Domain:** Relational kinematics / operational geometry / mathematical physics  
**Status:** Research framework; geometric and gravitational emergence remain hypotheses  
**Relationship to URG:** A complementary mathematical research track, not yet a derived component of URG

---

## 1. Purpose and scope

Velocity Matrix (VeloMatrix) is a mathematical framework for describing systems through velocity data and relations among moving observers. Its central research question is whether a sufficiently rich collection of relational velocity measurements can support the reconstruction of geometric information, potentially including a local metric and its transport properties.

VeloMatrix is a distinct mathematical project. It should not be conflated with the separate satirical-conceptual “ВелоМатриця” universe.

The proposed conceptual chain is:

$$\text{velocity data}\;\longrightarrow\;\text{relational matrix}\;\longrightarrow\;\text{geometric structure}\;\longrightarrow\;\text{possible inertial/gravitational interpretation}.$$

The later arrows are research hypotheses. The framework has not established that mass or gravity emerges from velocity relations.

## 2. Kinematic level

For a collection of trajectories represented by a position matrix $X(t)$, define the velocity matrix

$$V(t)=\frac{dX(t)}{dt}.$$

The exact dimensions and indexing of $X$ and $V$ depend on the system being modelled and must be stated in each application. For individual observer or body velocities $v_i$, define pairwise relational velocities

$$R_{ij}=v_i-v_j.$$

This level is ordinary kinematics organized in matrix form. A matrix representation alone does not imply new physics; the value of the framework depends on invariant content, operational measurability, and reconstruction results.

## 3. Relativistic relational matrix

For four-velocities $u_a^\mu$ and a spacetime metric $g_{\mu\nu}$, define the relativistic velocity Gram matrix by

$$\mathbb V_{ab}=-\frac{1}{c^2}g_{\mu\nu}u_a^\mu u_b^\nu.$$

With metric signature $(-,+,+,+)$ and normalized timelike four-velocities satisfying $g_{\mu\nu}u_a^\mu u_a^\nu=-c^2$, the diagonal entries are $\mathbb V_{aa}=1$. The off-diagonal entries encode pairwise relativistic inner products (equivalently, relative Lorentz-factor information for the relevant observer pairs).

If $U$ is the matrix whose columns are four linearly independent four-velocities, then

$$\mathbb V=-\frac{1}{c^2}U^{\mathsf T}gU.$$

When $U$ is invertible and the metric convention and normalization are known, this relation can be algebraically inverted:

$$g=-c^2(U^{-1})^{\mathsf T}\mathbb V U^{-1}.$$

This identity demonstrates a reconstruction route when the four-velocity frame is already known. It does **not**, by itself, show that the metric can be independently measured without metric-dependent calibration or assumptions. The operational independence of the measurements is a central open problem.

For the stated $(-,+,+,+)$ convention, the matrix $\mathbb V$ has the sign-reversed Lorentzian inertia $(1+,3-)$ when $U$ is full rank. Any project test that reports signature should state whether it is testing $\mathbb V$ or the un-negated Gram matrix $U^{\mathsf T}gU/c^2$; these have opposite overall signs.

## 4. Levels of the framework

- **VM-1 — Kinematic:** represent motion using position and velocity matrices.
- **VM-2 — Relational:** represent pairwise motion through relational velocities and relativistic inner products.
- **VM-3 — Geometric emergence:** investigate whether relational measurements reconstruct metric, transport, holonomy, and curvature information.

VM-1 and VM-2 provide mathematical representations. VM-3 is the research frontier; its validity depends on operationally independent measurements and explicit reconstruction theorems.

## 5. Operational measurement programme

The canonical experimental workstream is **VM-M01 — Operational Reconstruction of the Velocity Matrix**.

### VM-M01-A — Doppler-based reconstruction

The Doppler-based reconstruction procedure has been formalized. It has not yet been physically conducted. A formal measurement protocol is not evidence that the target matrix has been experimentally reconstructed.

### VM-M01-C — Matrix-consistency test

The accepted next test is a consistency analysis of the reconstructed matrix. It should examine, at minimum:

1. symmetry and numerical stability;
2. rank constraints expected from a four-dimensional tangent space;
3. Lorentzian signature under an explicitly stated sign convention;
4. sensitivity to calibration, noise, observer selection, and non-independent measurement inputs;
5. whether the inferred matrix is stable under changes of the observer subset.

For $N$ sampled observers in a four-dimensional tangent space, the exact Gram construction has rank at most four. The expected inertia depends on the overall sign convention, as specified in Section 3.

## 6. Relation to URG

VeloMatrix and UARS Relational Gravity (URG) address different but potentially complementary questions:

- **VeloMatrix:** can operationally measured relations among observers' motions reconstruct local geometric information?
- **URG:** given an effective Level-1 causal-metric description, what gravitational dynamics and observable constraints apply, and can that description be related to the UARS Level-0 substrate?

The URG-05 workstream explores metric-free, dual, and holonomy-based reconstruction questions that may connect to VeloMatrix. This is a research interface, not a completed derivation. A successful local metric reconstruction would not by itself derive the Brans–Dicke dynamics, explain gravitational mass, or establish the UARS Level-0-to-Level-1 emergence map.

## 7. Scientific limitations

- The matrix identity based on a supplied metric and supplied four-velocities is an algebraic Gram reconstruction, not independent metric detection.
- The reported Minkowski reconstruction numerical error of approximately $7.77\times10^{-16}$ is a numerical consistency result for the tested reconstruction setup; it is not experimental validation or evidence of metric-independent measurement.
- Metric-independent measurement remains unresolved.
- Schwarzschild reconstruction and full correspondence with general relativity remain incomplete.
- The emergence of inertia, mass, or gravity from the velocity matrix remains unproved.

## 8. Research principles

1. Separate definitions, algebraic identities, numerical checks, operational measurements, and physical interpretations.
2. State the metric signature and four-velocity normalization in every relativistic calculation.
3. Do not call a reconstruction metric-independent if the measurement protocol uses the target metric in calibration or inference.
4. Treat rank and signature as falsifiable consistency conditions, not as proof of the theory.
5. Keep any proposed connection to URG explicit and conditional until a formal bridge is derived.

---

**Summary:** VeloMatrix is a relational-kinematic framework with a defined relativistic Gram-matrix construction and a developing operational programme. Its geometric-emergence and gravity claims remain open research hypotheses.
