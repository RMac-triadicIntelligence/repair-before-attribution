#!/usr/bin/env python3
"""Check alignment and attribution from two original, uncompressed WAVs.

Run python3 tools/half_turn.py [data] > relationship.json
Only the two stems are inputs. No players or earlier measurement files are read.
"""

import argparse
from array import array
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys
import wave

RATE = 48_000
FRAMES = 522_240
CHANNELS = 2
NAMES = ("flute", "hum")
FILES = ("First.wav", "Second.wav")
DIGESTS = (
    "f58f92d1fdb9f4e012dc1ed8d04611476f76b6b52f8edbf567210df99fcf8031",
    "de16642cc6c71cc01ee1c6a6c425bc7cd722c5d886898597ea8ad4de54866ebc",
)


def require(ok, explanation):
    if not ok:
        raise ValueError(explanation)


def read_stem(path):
    with wave.open(str(path), "rb") as w:
        require(w.getparams()[:5] == (CHANNELS, 2, RATE, FRAMES, "NONE"),
                "Unexpected WAV format or duration in " + path.name)
        samples = array("h", w.readframes(FRAMES))
    require(len(samples) == CHANNELS * FRAMES, "Short PCM stream")
    if sys.byteorder != "little":
        samples.byteswap()
    return samples


def turn(samples):
    """Move a full verse from the start of the loop to its end."""
    m = len(samples) // 2
    return samples[m:] + samples[:m]


def longest_silence(samples):
    """Maximal circular run with both PCM channels zero. No score timing needed."""
    longest = prefix = run = 0
    for i in range(0, len(samples), 2):
        if samples[i] or samples[i + 1]:
            run = 0
        else:
            run += 1
            if run == i // 2 + 1:
                prefix = run
            longest = max(longest, run)
    return min(FRAMES, max(longest, prefix + run))


def phase_key(f, h):
    return str(f) + str(h)


def examine(sky):
    first, second = [read_stem(sky / name) for name in FILES]
    variants = ((first, turn(first)), (second, turn(second)))
    mixed, silence = {}, {}
    for f, h in product(range(2), repeat=2):
        key = phase_key(f, h)
        # Keep the unscaled sum in wide integers. No clipping, DSP or rounding.
        mix = array("i", (a + b for a, b in zip(variants[0][f], variants[1][h])))
        mixed[key] = mix
        silence[key] = longest_silence(mix)
        require((silence[key] >= RATE) == (f != h),
                "One-second silence test failed for " + key)

    pairs = {}
    for a, b in combinations(mixed, 2):
        diff = sum(x != y for x, y in zip(mixed[a], mixed[b]))
        require(diff > 0, "Unexpected collision between phase pairs " + a + " and " + b)
        pairs[a + "_vs_" + b] = diff

    # Construct each history in time order, including both toggles as a control.
    references = (mixed["00"], mixed["11"])
    heard, rows = {}, []
    for moved, entry in product(range(2), repeat=2):
        stems = [first, second]
        stems[moved] = turn(stems[moved])
        if entry == 1:
            stems = [turn(stem) for stem in stems]
        phase = phase_key(int(entry != (moved == 0)), int(entry != (moved == 1)))
        row = {"shifted": NAMES[moved], "entry": entry, "unmarked_phase": phase}
        outcomes = {}
        for action, which in (("none", ()), ("flute", (0,)), ("hum", (1,)), ("both", (0, 1))):
            played = stems.copy()
            for i in which:
                played[i] = turn(played[i])
            trial = array("i", (a + b for a, b in zip(*played)))
            aligned = trial in references
            require(aligned == (len(which) == 1), "Unexpected repair result")
            actual = next(k for k, v in mixed.items() if v == trial)
            outcomes[action] = {"phase": actual, "aligned": aligned}
            if action == "none":
                require(actual == phase, "History mismatch")
                heard[moved, entry] = trial
            elif action == "both":
                require(trial == turn(heard[moved, entry]), "Double shift mismatch")
        row["actions"] = outcomes
        rows.append(row)

    swaps = []
    for entry in (0, 1):
        a, b = heard[0, entry], heard[1, 1 - entry]
        differences = sum(x != y for x, y in zip(a, b))
        require(differences == 0, "Swapped histories are distinguishable")
        swaps.append({"flute_shifted_entry": entry, "hum_shifted_entry": 1 - entry,
                      "different_channel_samples": differences})

    digests = [sha256((sky / name).read_bytes()).hexdigest() for name in FILES]
    require(tuple(digests) == DIGESTS, "The input WAVs differ from the release")
    return {
        "wav_sha256": dict(zip(FILES, digests)),
        "frames_per_second": RATE,
        "frames_per_loop": FRAMES,
        "channel_samples_per_mix": CHANNELS * FRAMES,
        "phase_key": "Flute then hum. 0 starts in verse one and 1 starts in verse two.",
        "test": "At least one second of exact stereo silence anywhere in the circular mix.",
        "longest_silent_run_frames": silence,
        "pairwise_different_channel_samples": pairs,
        "indistinguishable_unmarked_histories": swaps,
        "histories": rows,
        "aligned_after_single_shift_out_of_8":
            sum(r["actions"][n]["aligned"] for r in rows for n in NAMES),
        "aligned_after_shifting_both_out_of_4":
            sum(r["actions"]["both"]["aligned"] for r in rows),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sky", type=Path, nargs="?", help="Directory containing the two WAVs")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    choices = [Path("docs/sky"), here / "sky", here / "docs/sky", here.parent / "docs/sky",
               here.parent / "data"]
    sky = args.sky or next((p for p in choices if all((p / n).is_file() for n in FILES)), None)
    if sky is None:
        parser.error("Pass the directory containing First.wav and Second.wav")
    print(json.dumps(examine(sky), indent=2))


if __name__ == "__main__":
    main()
