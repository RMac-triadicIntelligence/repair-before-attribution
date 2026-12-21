# Reproduction guide

Extract the entire directory. Run the commands below from this directory. The supplied results are read-only during a check. The verification programs require no network access. The private conversations and earlier fiction are unnecessary.

## Verify the mathematics against the audio

Python 3.10 or later is sufficient for the first check.

```sh
python3 verify.py
```

The standard-library replay first verifies the file manifest. It then sums the original PCM samples directly in four half-turn configurations, tests all four allowed actions and measures circular silence. An independent implementation uses the two tracks separately to check the grid. Define C(k) as the inner product of the flute with the hum advanced by k steps. Write B for the sum of separate energies, A for the sum of separate lag-one products. Expanding the mixed products gives

- E(d) = B + 2 C(d)
- R(d) = [A + C(d+1) + C(d−1)] / E(d)

This second path reconstructs the exact calibrated numbers without rendering any of the grid mixtures. It checks each stored prediction, repair flag and history against the implied relationships.

## Rerender every phase pair

Use Python 3.12 and NumPy 2.3.5 for the reference environment. The second command repeats the first check and renders the complete grid on a temporary copy. It compares all five newly generated output files byte for byte with the stored ones.

```sh
python3 -m pip install numpy==2.3.5
python3 verify.py --full
```

To produce new files in a different folder, run `python3 tools/grid.py ../new-results`. Verify.py checks the manifest before replay. The table was defined using the same recordings it evaluates. Its full rotation test is an exhaustive check of implementation and invariance for this duet.

## Optional browser replay of the original works

The original interactive players are separate from the follow-up. For this check use a trusted local copy of [the original repository](https://github.com/RMac-triadicIntelligence/a-light-left-on) with its original research and docs directories. The program executes the Python verification code in that checkout. The five version-specific player digests appear in results/browser-replay.json. The two WAVs must match the ones in data.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 verify.py --player ../a-light-left-on
```

Set the environment variable CHROMIUM to an installed Chromium path to use that executable. The reference run used Playwright 1.62.0 with the Chromium version recorded in the JSON. Browser builds can differ in timing and rounding. The browser test compares offline audio, with no microphone or human listening test. A version-only change is reported but ignored when comparing measurements.

## Record map

| File | What it contains |
|---|---|
| DESIGN.md | Follow-up specification, after the original results were known |
| data/First.wav and data/Second.wav | Original flute and hum from docs/sky |
| results/relationship.json | All eight single turns, controls and circular silence |
| results/calibration.csv | 32 offsets, energies, exact ratios and decimal display values |
| results/grid.csv | All 1,024 ordered positions, measurements, predictions and repair checks |
| results/histories.csv | 1,984 one-mover histories, from starting position to observed pair |
| results/disclosed.csv | Attribution counts when the advance is given |
| results/summary.json | Aggregates, gap rule, collisions and controls |
| results/crosscheck.json | Independent algebraic audit |
| results/original-measurements.json and browser-replay.json | WAV and browser replays of the original work |
| SHA256SUMS | File integrity list, excluding itself |

Grid indices start at zero. The column difference means hum position minus flute position modulo 32. In grid.csv a flag of 1 means the corresponding correction produced the whole exact reference at the other part’s phase. For difference zero the correction is the identity. The half-turn file uses 0 and 1 as verse indices, corresponding to steps 0 and 16. The original player measurements instead number verses 1 and 2.

The exact numbers cover the sum of both tracks over one full loop without clipping, noise, added voices or post-processing. The diagnostic statistics analyze one playback channel pair and do not inspect the hidden mover. The repair mechanism requires separate access to both original playback tracks. All follow-up tests are new analysis of the same recordings.

## The interactive example and the PDF

Open ChatGPTRepair_Before_Attribution.html in a browser with JavaScript enabled. It contains the same audio and the 32 energy keys. No microphone or network connection is used. The plot shows both parts for illustration. The lookup sums squared samples of the mixture across both stereo channels. The player uses those measurements before applying playback volume.

Run `python3 tools/test_player.py` with Playwright and Chromium as described above to exercise the new demo offline. This script checks its controls, playback and computed relationships at three simulated viewport widths, then evaluates all phase pairs. Do not use Python's optimization flag as these UI tests use assertions.

The optional build commands overwrite the local player and PDF. In a working copy, run `python3 tools/build_player.py .` and `python3 tools/note.py`. The PDF script uses NumPy, ReportLab 4.4.10 and the fonts Lora, IBM Plex Sans, DM Mono and DejaVu Sans. Its first lines list expected font paths under FONT_ROOT. The delivered PDF already embeds the needed subsets. The manuscript includes manually typeset results for this version only.
