# Design of the follow-up analysis

The original two-verse results were known before this design was written. The 32-step grid comes from an earlier post-composition pitch alignment check. The analysis below is a new, local specification written before evaluating the energy and autocorrelation tests. It has no independent timestamp. The compositions, authors' notes and publication story are outside the test.

## Inputs and convention

Use the two original co-aligned, 48 kHz stereo PCM stems with no guide, fade, effects, bell or level normalization. The score, the clean reference stems and the length of a complete loop are known. Use integer addition before playback gain. A positive shift advances a read head. Index one loop by 32 equal steps. A common rotation preserves the relationship.

## Original check and extra controls

Independently enumerate the two possible movers, the two possible entry verses, and the two single-part half-turn repairs. Verify identity in each unmarked pair and distinguishability when only entry changes. Count the repairs that restore the pre-change phase and those that restore only the relationship. Check the original bell and doors from the browser player. For an extra decision test with the two original verse boundaries known, include already-aligned examples. Test whether full silence at either note 3 or 6 in the first heard verse indicates that a repair is needed. Test moving both or neither on the broken examples.

## New grid test

Enumerate all 32 × 32 phase pairs, including 32 aligned pairs. The input for the two numerical rules is a whole mixed loop beginning at an unknown grid position. Precompute two separate reference tables on the 32 mixes with the flute at phase zero.

1. Exact sum of squared channel samples over one loop.
2. Exact circular autocorrelation of the mixture at lag one grid step, divided by its energy, summing products separately within channels. No floating point comparisons. This statistic is invariant under ideal common nonzero gain.

For each rule count distinct keys, largest collision class, exact unique offset recoveries and abstentions. A collision is UNKNOWN. Do not select a different lag, resolve ties by hidden identity or fit a cutoff. Negative controls use the intentionally incorrect assumption that the phases are always equal, and an operation advancing both phases by one step. Compare with correcting either part, using only the recovered difference. Check both corrections against exact common rotations of the original duet. Evaluate level sensitivity by rounding the energy divided by the combined isolated-stem energy to 1%, 0.1% and 0.01% increments using half-up rounding. Record the smallest exact separation of either key in the finite table.

## Attribution

Enumerate 2 movers × 31 possible nonzero advances × 32 common entry steps. Compare unrestricted advances with the case where the advance is disclosed and fixed. Predict that each nonaligned phase pair has two explanations of opposite mover when the advance is hidden, and that only the half-turn remains ambiguous with a specified advance. This concerns exact phase pairs. Test whether the measured mixed-loop features supply the needed relative phase. Do not count each rotation as a separate statistical trial.

This is a deterministic calibration on one known duet, without listener, learning, history-of-access or novelty claims. Report collisions and failures, including all controls.
