# CLIP

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/CLIP/blob/main/notebooks/CLIP_Experiment.ipynb)

## Overview

Scores how well an image matches a list of text descriptions, without training a classifier for those labels.

- **Task:** Image–text matching / zero-shot classification
- **Pretrained checkpoint:** `openai/clip-vit-base-patch32`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/CLIP/blob/main/notebooks/CLIP_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Recorded sample zero-shot classification (one image)

The supplied Colab run used `openai/clip-vit-base-patch32` to compare the image with five candidate text descriptions.

| Rank | Candidate description | Softmax score |
|---:|---|---:|
| 1 | a golden retriever dog | 99.901% |
| 2 | a plate of food | 0.091% |
| 3 | a sports car | 0.007% |
| 4 | a mountain landscape | 0.000% |
| 5 | a city skyline | 0.000% |

- **Top-ranked description:** `a golden retriever dog`
- **Run reference:** [Saved CLIP Colab run Gist](https://gist.github.com/JohnJoel4/b2f1e6d6c46af643c17b690059a31407)

**Interpretation:** For this image and this particular set of five candidate descriptions, CLIP strongly preferred `a golden retriever dog`. These are softmax scores normalized across the supplied candidates; they are not calibrated probabilities or dataset-level accuracy. Changing the candidate descriptions can change the score distribution and ranking. This single-image result does not establish general classification accuracy.

**Evaluation status:** Qualitative one-image smoke test only. A broader evaluation should use a labeled image set and varied candidate prompts, then report accuracy and prompt sensitivity separately.

## Limitations

CLIP compares only the candidate descriptions you provide. Scores are relative to that candidate set and are not calibrated probabilities.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook contains a reproducible pretrained zero-shot image/text comparison workflow. A qualitative single-image observation is documented below; broader evaluation remains future work.
