# Bayesian networks for Quranic reading classification

Code and supporting results for *Acoustic evidence and probability quality in Bayesian networks for Quranic reading classification*, by Linda Smail, Zayed University. The study evaluated 30,357 clips from 310 encoded reciter groups across five reciter-disjoint outer folds.

## Check the reported results

From this directory, run `python -m pip install numpy` and then `python verify_results.py`. The script checks all four manuscript tables against archived predictions and saved graph fits. Expect 107 numerical checks. This step needs no audio, model training or GPU.

- `cohort-and-folds.zip` contains the analyzed manifest, fold assignments, fold audit and feature provenance.
- `fixed-results.zip` contains the six fixed-model comparisons, pooled out-of-fold probabilities, fold graphs and model parameters.
- `nested-results.zip` contains nested model scores, pooled predictions, partial-evidence results, graph summaries and the saved outer and bootstrap fits used in table verification.

The archived fixed run is `70a5b768de697e49` and the nested run is `5fc23be127449b93`. The SHA-256 of the uncompressed manifest is `a9d58ce7f7c93b263028995699d699eb90e714cdd91aedc25b2cc70f4ae16b11`.

The fixed-results ZIP uses LZMA compression. Python's verification script opens it automatically, and 7-Zip can extract it manually.

## Rerun the notebooks

1. Create a Python 3.12 environment, install `requirements.txt`, and start Jupyter in the repository root. The original feature environment used PyTorch 2.9.1 with CUDA 12.8. Paper 3 uses the engineered acoustic feature branch, which can run on CPU.
2. Obtain [AQQD V3.0 from Harvard Dataverse](https://doi.org/10.7910/DVN/A8GM5Y) (repository version 5.0). Use the manifest to identify the exact files and layout. Put the `AQQD V1.0`, `R000`, and `R1000` folders under `data/`, or point `AQQD_AUDIO_ROOT` to their parent directory.
3. Run notebooks 01 and 02 to audit the audio, reproduce the fold assignments and export the 657 acoustic features.
4. Run notebook 06 to fit the fixed Naive Bayes, TAN, BIC network, Markov blanket Naive Bayes and two logistic regression controls.
5. Run notebook 07 for nested Naive Bayes, TAN, BIC and BDeu, the class-frequency baseline, independent inference checks, the reciter bootstrap and the partial-evidence analysis. If a rerun produces a new fixed run identifier, set `BASELINE_ID` in notebook 07 to that run's identifier. Rebuilt runs can have a different identifier because input checksums or recorded package builds differ.

The archives contain the original results. Notebook reruns write to the local `results/` directory.
