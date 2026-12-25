# Twine agency pilot: structure and language of a choice text

A small pilot that compares what an interactive story lets the reader do (its structure) with what its language says the reader can do (its wording). It uses one short story, *Terms and Conditions*, built in Twine (Harlowe 3.3.9).

## The idea

Each text gets two maps:

1. **Structure map:** passages as nodes and links as arrows. This shows how many real routes and endings exist.
2. **Language map:** how the text addresses "you", and its modal verbs and commands ("you may", "you can", "you must").

Where the two disagree, the story promises freedom it does not give.

## Result for this story

| Measure | Value |
|---|---|
| Passages | 8 |
| Links | 11 |
| Endings | 2 (Accepted, Exit) |
| Routes from Start | 6 (5 lead to Accepted, 1 to Exit) |
| Broken links | none |

The language counts show "you may" 2, "you can" 3, "you must" 1, "choose / chosen / choice" 3, "decide" 1, "control" 1, and "freely / entirely up to you" 2. The text repeats the language of choice, while five of the six routes end in the same place.

![Structure map of Terms and Conditions](terms_map.png)

## Files

- `terms_and_conditions.html`: the story, exported from Twine (Build > Publish to File).
- `twine_map.py`: reads a Twine HTML export, prints its structure and language counts, and draws the map.
- `terms_map.png`: the map the script produces.
- `pilot_gephi_sized.png`: the same graph drawn in Gephi. Dot size shows how many arrows point in, so Accepted is the largest.

## How to run

You need Python 3 and `matplotlib`.

```
pip install matplotlib
python3 twine_map.py terms_and_conditions.html
```

The script prints the counts above and saves `terms_map.png`. It assumes the story has no loops and uses `[[Text->Target]]` links.

## Limits

This is a one-story pilot, written to test the method. It counts a few fixed phrases and does not yet measure anything across many works.

## Author

Samaneh Zahedipour
