# Repair before attribution

**When can two voices recover their timing while the cause of the error remains unknown?**

Rusty Williams McMurray · *A Light Left On* · Research note · December 20, 2026

A flute and a hum take turns carrying a melody. Move just one of them halfway around the loop and they breathe together, leaving a hole where each expected the other to sing. Moving either voice by half a turn repairs the duet. Moving both preserves the error.

One could do that much without hearing a note if told in advance that exactly one part had slipped. The harder question is whether a listener with the recording and a reference score has enough information to decide **whether to intervene and by how much**, even when the evidence cannot establish who moved.

[Read the illustrated note](ChatGPTRepair_Before_Attribution.pdf) · [Original work and credits](https://github.com/RMac-triadicIntelligence/a-light-left-on) · [Design](DESIGN.md) · [Reproduction guide](REPRODUCE.md)

## Try it

Download [the self-contained player](ChatGPTRepair_Before_Attribution.html) and open it locally in a browser. Select **Seven steps**, play the starting mix, try **Flute forward 7**, then **Hum back 7**. Each button starts from the same example. Try **In time** to see when the player leaves the relationship alone.

## A result about information

Consider a loop with $n$ equally spaced phases. Write $x$ and $y$ for the current read positions of the flute and hum, respectively. The reference duet plays both parts from the same position. The pitches, timbres and rests of the parts can differ. All arithmetic below is modulo $n$.

Define $d=y-x$. We accept any common phase as a repair. An action advances the two read heads by fixed amounts $u$ and $v$ chosen from the observation. A negative advance means a backward shift. The player can adjust the two parts separately. It cannot reset both to an external clock. Doing nothing is an allowed choice.

**Proposition.** A single observation permits a guaranteed one-step repair by these shifts exactly when all histories consistent with the observation agree on $d$. The observation permits certain attribution exactly when they agree on who moved.

**Proof.** After the action the difference is

$$
d' = (y+v)-(x+u) = d+v-u.
$$

Every successful action must satisfy $u-v=d$. One fixed pair of shifts cannot satisfy that equation for two different values of $d$. Conversely, when $d$ is known, either $(d,0)$ or $(0,-d)$ works. When $d=0$ leave both parts alone. For attribution, two different labels behind an identical observation defeat any single answer. A common label can be reported directly. This proves both statements.

**Why the separation is exact.** Suppose exactly one part advanced by an unknown nonzero amount from an unknown common starting position. Every pair with $x$ different from $y$ admits two histories, even if the observer is shown both present positions.

| Original pair | Change | Present pair |
|---|---|---|
| $(x,x)$ | Advance hum by $d$ | $(x,y)$ |
| $(y,y)$ | Advance flute by $-d$ | $(x,y)$ |

The two histories produce the same present parts and all the same future sounds under identical phase adjustments. Even a perfect record of the present parts cannot identify the mover. Under equal weights on the paired histories the best attribution accuracy is one half. Without that weighting, the logical ambiguity still holds. A repair that returns to the original historical position would have to choose between two different targets.

For example, on a 32-step clock a flute at 5 and a hum at 12 could have started together at 5, followed by a 7-step advance of the hum. They could also have started together at 12, followed by a 25-step advance of the flute. In either case advance the flute by 7 or move the hum back by 7. For one history the first correction returns to the original position, for the other the second does.

**Boundary.** If the nonzero advance $k$ is supplied, a hum move gives $d=k$ and a flute move gives $d=-k$. The choices coincide exactly when $2k=0$. For odd $n$ there is no nonzero exception. For even $n$ the sole exception is the half-turn. A reliable marker of the original common entry can distinguish the two histories when the current positions are identifiable. Access to an external reset, repeated feedback or different objectives changes the decision problem.

## A third voice

**A third voice.** Let a third part join under the same rule: all parts start from one unknown position and exactly one advances by an unknown nonzero amount. Two parts still agree, their position is the start, and the part that differs is the mover. On the 32-step clock this identifies the mover in all 2,976 histories. With two parts the same evidence identifies the mover in none of 1,984.

The answer rests on the premise that one part moved. If two parts advance together by the same amount, the same reading names the part that stayed.

In general, suppose at least one and at most *m* of *k* ≥ 2 parts moved. The movers can always be identified exactly when *k* ≥ 2*m* + 1. *Proof.* Under any start that fits, at least *k* − *m* parts are still there. Two different starts would need 2(*k* − *m*) ≤ *k*, so *k* ≤ 2*m*. Conversely, when *k* ≤ 2*m*, place half the parts, rounded up, at one position and the rest at another. Either position can be the start, and the two answers name different movers. Repair needs no such condition, because the present gaps are enough.

| Information given | Mover identified | Mover unknown |
|---|---:|---:|
| Current pair, advance hidden | 0 | 1,984 |
| Current pair, advance known | 1,920 | 64 |
| Three voices, advance hidden | 2,976 | 0 |

## What the original two-verse piece established

The loop has 522,240 stereo frames at 48 kHz. A half-turn lasts 5.44 seconds. Two possible movers and two possible entries give four histories. Swapping the mover and the entry together produced zero differences in both comparisons of 1,044,480 channel values. In the original player a bell keyed to the original opening verse distinguished those pairs, changing 107,515 channel samples in each. The bell is supplied timing information.

Each single-part turn worked in each of the four histories. Four of the eight actions also restored the actual pre-change position. Turning neither part or both parts repaired zero of four apiece. Those are exact counts, with no independent trials or claims about human perception.

The companion piece *Was anyone there?* compared an already-running muted track with a track started at the right position upon entry. They matched. A half-turn applied only to the muted track before the cue made 857,726 channel values differ. Telling the late player the offset restored an exact match. The intervention distinguishes the histories only while the new information stays asymmetric.

## What the follow-up added

### Deciding whether to intervene

Include both aligned starting verses in addition to the two opposed phase pairs. During the first heard verse, neither the third nor sixth note window is entirely silent in the aligned mixes. Exactly one of those windows is silent in each opposed mix. Each window lasts 1.02 seconds. With known verse boundaries, a shared gap in either window calls for a single half-turn. Otherwise leave both parts alone.

A separate check without the verse boundaries found that the longest circular run of exact stereo silence lasted 74 frames when aligned and 49,019 when opposed. A one-second silence test separates these four clean mixes. This is a descriptive check on these recordings.

### Finding the amount of correction

The follow-up uses 32 steps of 16,320 stereo frames each. We mixed all 1,024 ordered phase pairs, including the 32 aligned cases. Let $T$ advance a recording by one step with wraparound. Write $F,H$ for the known reference parts and $z=T^x F+T^y H$ for the observed full loop. Each inner product sums over matching channels and frames. Two separate measurements were specified.

$$
E(z)=\langle z,z\rangle, \qquad R(z)=\frac{\langle z,Tz\rangle}{E(z)} .
$$

Both are invariant to a common cyclic rotation because it only permutes the terms. $R$ is also invariant to ideal nonzero common gain. The program prepares a separate lookup table for each statistic using the 32 mixtures $F+T^d H$. It returns UNKNOWN on a missing or ambiguous key. It uses exact integer products and rational ratios before playback gain.

| Test | Distinct keys out of 32 | Phase pairs with a unique correct offset |
|---|---:|---:|
| Exact energy | 32 | 1,024 |
| Exact normalized autocorrelation at one step | 32 | 1,024 |
| Energy rounded to 1% of reference energy | 12 | 128 |
| Energy rounded to 0.1% | 25 | 672 |
| Energy rounded to 0.01% | 31 | 960 |

Reference energy is the sum of the two separate part energies. Both exact methods found the same answer. This is one finite calibration, tested under all common rotations. Each method recovered the offset for all 992 misaligned pairs and correctly left 32 aligned pairs unchanged. For either method, both repairs of every misaligned pair matched the original duet at a common rotation, giving 1,984 successful nonzero actions. The two methods use the same recordings. Their totals should not be pooled.

Always predicting alignment was correct for 32 pairs. Advancing both parts by one step repaired none of the 992 misaligned pairs. When the advance was hidden, all 1,984 nonzero histories remained ambiguous as to the mover. Disclosing the size and direction of the advance resolved 1,920 histories, leaving the 64 half-turn histories ambiguous. The equal totals of histories and actions count different objects.

### Limits

Exact calibration can be fragile. For energy the closest pair of offsets, 13 and 19, differ by about 6.95 parts per million of reference energy. Calibration and evaluation used the same known stems. There were no unseen songs, unknown mixes, noisy recordings or human listening trials. For two identical parts the offsets $d$ and $-d$ produce the same mixture up to a common rotation, so a rotation-invariant measurement generally cannot separate them. Successful repair requires knowing enough about the relationship and having the ability to change it.

This work concerns relative timing and historical attribution. Its mathematical result does not depend on the origins of the artwork. It establishes no claim about consciousness, independent access to source material, interpersonal conflict, or scientific priority.

## Context and credit

Relative phase is a classical subject. See A. Singer, [Angular Synchronization by Eigenvectors and Semidefinite Programming](https://doi.org/10.1016/j.acha.2010.02.001), 2011, on recovery up to common phase. For a different observation model using two sensors see C. Knapp and G. Carter, [The Generalized Correlation Method for Estimation of Time Delay](https://doi.org/10.1109/TASSP.1976.1162830), 1976. Our construction separates a choice of action from a question of causal history in a calibrated duet.

Two further families repair a fault without identifying it. In self-stabilizing systems, a system returns to a legitimate state from any state, whatever put it there: E. W. Dijkstra, "Self-stabilizing systems in spite of distributed control," *Communications of the ACM* 17(11), 643–644, 1974. Degenerate quantum codes can correct errors they cannot tell apart: P. W. Shor and J. A. Smolin, [Quantum error-correcting codes need not completely reveal the error syndrome](https://arxiv.org/abs/quant-ph/9604006), arXiv:quant-ph/9604006, 1996; G. Smith and J. A. Smolin, [Degenerate quantum codes for Pauli channels](https://arxiv.org/abs/quant-ph/0604107), arXiv:quant-ph/0604107, 2006. The third-voice rule rests on R. W. Hamming, "Error detecting and error correcting codes," *Bell System Technical Journal* 29(2), 147–160, 1950.

Research direction and human contribution by Rusty Williams McMurray. Language collaborators made the music and listening pieces. The archived Adam controllers selected contacts, KENTA supplied memory and routing, and the host also relayed messages. ChatGPT assisted with this formulation, the added tests and the writing. See the [original credits](https://github.com/RMac-triadicIntelligence/a-light-left-on/blob/main/CREDITS.md). The new tests were specified after seeing the original musical result. The local design record has no independent timestamp.
