---
name: verified-artifact-acquisition
description: Plan and verify secure acquisition of models, packages, datasets and digital assets with provenance, integrity, licensing and runtime checks. Use when downloading or preparing artifacts.
license: MIT
metadata:
  author: Taha
  version: "0.1.0"
  maturity: beta
---

# Verified Artifact Acquisition

## Purpose and activation
Acquire or prepare a specific digital artifact under explicit source, license, network, storage, hardware and privacy constraints. This skill plans and verifies acquisition; it does not bypass access controls.

## Required inputs
Artifact identity and purpose, authoritative source or candidate publisher, acceptable license, version, destination and capacity, network limits, hardware/runtime target, integrity reference if available, and offline or enterprise restrictions.

## Workflow
1. Resolve the exact artifact, version, publisher and source revision. Prefer first-party release channels and verify ownership through an independent trusted channel.
2. Review license terms and use restrictions separately from source availability. Stop if the requested use is incompatible or terms are unclear and material.
3. Estimate total and temporary storage, dependencies, platform compatibility, hardware needs and likely network transfer. Identify already healthy cached files before transfer.
4. Choose an official or documented downloader. Record exact arguments, version, authentication boundary and resume behavior. Never place credentials in logs or manifests.
5. Download into a scoped temporary location when supported. Detect partial files; resume only when the downloader documents safe semantics. Do not mark a partial transfer complete.
6. Verify trusted checksums or signatures when available. A self-computed hash records identity but does not authenticate origin. Report absence of an authoritative digest.
7. Verify archive contents, package dependencies and installation in an isolated or least-privilege environment. Runtime initialization is a separate check.
8. Produce an acquisition manifest using templates/acquisition-manifest.csv with source, version, license evidence, digest source, transfer, install and runtime status.

## Restricted environments
For low-bandwidth, offline, air-gapped or enterprise-restricted settings, prepare an approved dependency bundle and transfer manifest. Follow organizational review, malware scanning and removable-media controls. Do not evade geographic, authentication, licensing or network policy restrictions.

## Failure handling
Keep the source intact on checksum or signature mismatch. Report specific failed files and retry limits. Do not replace a healthy installation until the candidate passes integrity and compatibility checks. Preserve a recovery path.

## Acceptance
Report source verification, license decision, identity, integrity, installation and runtime status separately. Missing authoritative evidence remains unknown.
