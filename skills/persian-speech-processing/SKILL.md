---
name: persian-speech-processing
description: Evaluate Persian text-to-speech and speech-to-text workflows for intelligibility, naturalness, pronunciation, mixed-language handling, privacy, latency and reproducibility.
license: MIT
metadata:
  author: Taha
  version: "0.1.0"
  maturity: beta
---

# Persian Speech Processing

## Purpose and activation
Plan or evaluate Persian speech workflows, including ASR, TTS and text normalization. Do not invent measured audio quality or assume low word error rate means natural or useful speech.

## Inputs
Task and audience, Persian variety or dialect, scripts and languages, approved audio/text data, model/runtime/version, hardware, latency and quality targets, consent basis, license and deployment constraints.

## Workflow
1. Separate ASR, TTS and normalization objectives. Define intended use, error cost and minimum quality gates.
2. Build a representative, consented evaluation set across speakers, accents, microphones, noise, code-switching, numerals, dates and abbreviations. Document provenance and exclusions.
3. For ASR, assess transcription accuracy plus named entities, numbers, punctuation, diarization if required, robustness and human correction effort.
4. For TTS, assess intelligibility, pronunciation, naturalness, prosody, speaker consistency, code-switching and listener preference with a blinded rubric where feasible.
5. Evaluate local/hosted runtime, memory, throughput, real-time factor, latency, hardware support, license and data handling.
6. Run positive/negative controls, repeat stochastic runs and report uncertainty. Separate automatic metrics from human judgments.
7. Keep voice recordings and speaker identifiers private; obtain consent and apply retention/access controls. Use synthetic or public licensed fixtures for repository examples.

## Deliverables
Evaluation contract, dataset ledger, exact configuration, metric definitions, human-review rubric, results with uncertainty, failure examples and deployment limitations.

## Limits
Do not clone or identify a voice without appropriate authorization and consent. Model cards and advertised language support are not measured quality evidence.
