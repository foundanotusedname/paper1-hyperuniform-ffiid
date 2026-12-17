# Formal proofs

This Lean 4.19.0 project uses Mathlib4 v4.19.0 at the revision
pinned in the Lake manifest. It contains the declarations indexed
below and their transitive project source dependencies.

Run these commands from this directory with the toolchain selected
by the included elan configuration. Lake uses Git to fetch the pinned
dependencies. The cache command fetches prebuilt Mathlib objects.

~~~sh
lake exe cache get
lake build
lake env lean Pilot.lean
~~~

The last command prints the axiom dependencies of each manuscript
entry point. Across those declarations the dependencies are
propext, Quot.sound and Classical.choice.

The 560 imported project modules match the SHA-256
records from the audited build selection_densityend17_0_build. The index records the
base manuscript, source hashes, and kernel audit provenance.
[Proof index and provenance](proof-index.json)

## Prediction and coding

- Paper1Full.TorusCoupling.prediction_diverges · [TorusCoupling.lean](Pilot/Paper1Full/TorusCoupling.lean#L585)
- Paper1Full.TorusCoupling.coding_moment · [TorusCoupling.lean](Pilot/Paper1Full/TorusCoupling.lean#L615)
- Paper1Full.Resampling.block_factor_variance_limit · [Resampling.lean](Pilot/Paper1Full/Resampling.lean#L498)
- Paper1Full.BlockUpper.matching_upper · [BlockUpper.lean](Pilot/Paper1Full/BlockUpper.lean#L26)
- Paper1Full.BlockInfimum.fixed_density · [BlockInfimum.lean](Pilot/Paper1Full/BlockInfimum.lean#L15)

## Critical tails

- Paper1Tail.Pivotal.critical_tails · [PivotalSharp.lean](Pilot/Paper1Tail/PivotalSharp.lean#L12)
- Paper1Tail.Merge.critical_half_density · [QuartetSharp.lean](Pilot/Paper1Tail/QuartetSharp.lean#L32)
- Paper1Tail.critical_planar · [PlanarLatticeSharp.lean](Pilot/Paper1Tail/PlanarLatticeSharp.lean#L16)
- Paper1Tail.CriticalFactor.hyperuniform · [PlanarReadRigidity.lean](Pilot/Paper1Tail/PlanarReadRigidity.lean#L14)
- Paper1Tail.CriticalFactor.simultaneous_moments · [PlanarReadMoments.lean](Pilot/Paper1Tail/PlanarReadMoments.lean#L66)
- Paper1Tail.CriticalFactor.planar_rigidity · [PlanarReadRigidity.lean](Pilot/Paper1Tail/PlanarReadRigidity.lean#L27)

## Real densities and closure

- Paper1.Closure.real_density_and_closure · [RealTopology.lean](Pilot/Paper1Closure/RealTopology.lean#L55)

## Inverse filtering and cyclic factors

- Paper1Phase.Spectral.extended_obstruction · [SpectralFilterExtended.lean](Pilot/Paper1Phase/SpectralFilterExtended.lean#L16)
- Paper1Phase.Spectral.binary_spectral_phase · [SpectralFilterBinary.lean](Pilot/Paper1Phase/SpectralFilterBinary.lean#L14)
- Paper1Phase.Spectral.lattice_spectral_equality · [SpectralFilterLattice.lean](Pilot/Paper1Phase/SpectralFilterLattice.lean#L14)
- Paper1.RankPhase.every_density · [RankPhaseEvery.lean](Pilot/Paper1Phase/RankPhaseEvery.lean#L13)
- Paper1.RankPhase.rational_phase · [RankPhaseRational.lean](Pilot/Paper1Phase/RankPhaseRational.lean#L50)

## Fixed-cardinality box laws

- Paper1.Boxes.prop_boxes · [Proposition.lean](Pilot/Paper1Boxes/Proposition.lean#L96)
- Paper1.Boxes.witness_nonempty · [Proposition.lean](Pilot/Paper1Boxes/Proposition.lean#L108)
- Paper1.Boxes.half_density_example · [Proposition.lean](Pilot/Paper1Boxes/Proposition.lean#L115)
