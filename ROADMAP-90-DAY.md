# 90-Day Execution Plan

**Planning window:** 2026-12-26 through 2027-03-25  
**Status:** Planning targets; not guaranteed delivery dates.

This plan sequences public readiness, engineering verification, project qualification, and release decisions across HuffmanMainNode and GateSmashers. It does not convert planned work into a delivery promise.

## Principles

- Evidence determines status; announcements do not.
- A target date may move when engineering or security review requires it.
- No release is considered complete without versioned source, tests, release notes, and verification appropriate to scope.
- Linux and Windows are the supported CI runner families for this program. Do not add macOS runners unless this policy is explicitly revised.
- Token deployment is not a prerequisite for software development, use, or contribution.

## Milestones

| Window | Dates | Focus | Exit evidence |
|---|---|---|---|
| 1 | Dec 26, 2026–Jan 8, 2027 | Public identity, project boundaries, documentation, registry and contribution-path review. | Links verified; statuses reconciled; contribution instructions discoverable. |
| 2 | Jan 9–Jan 24, 2027 | Stabilize private reconstruction Parts 01–02; diagnose CI, lint, tests, packaging, and installation. | Clean install and repeatable Linux/Windows checks; test results recorded; blockers documented. |
| 3 | Jan 25–Feb 23, 2027 | Build next components in dependency order; qualify GateSmashers candidates; invite focused reviews. | Implementation and test evidence; written admission decisions; maintainer and license checks. |
| 4 | Feb 24–Mar 25, 2027 | Consolidate release candidates; publish maintenance decisions and next-cycle roadmap. | Versioned artifacts only where gates pass; release evidence; public status report. |

## Workstreams

### A. Public portfolio and project boundaries
- Keep HuffmanMainNode as the creator identity and portfolio.
- Keep GateSmashers as an independent movement with its own admission and governance records.
- Maintain reciprocal links without implying shared ownership of every project or repository.
- Keep token concepts, financial support, and software participation distinct.

### B. Private 13-part reconstruction
- Preserve the original 13-part roadmap and independent component versioning.
- Treat Part 01 Umbrella Hub and Part 02 CLAUS-0 as the only components with initial functional implementations currently recorded.
- Treat Parts 03–08 and 13 as not started until implementation evidence exists.
- Treat Parts 09–12 as blueprint-stage until implementation evidence exists.
- Diagnose the current failing CI runs from their actual logs before claiming the cause is fixed.
- Do not publish releases until installation, tests, lint, packaging, and release contents are verified.

### C. GateSmashers Generation 01
- Target 13 qualified builds; do not force admission to meet the number.
- Review purpose, source provenance, license, ownership, maintainership, implementation, tests, security, and contribution path.
- Keep proposed, under review, admitted, in development, released, maintained, paused, and archived statuses distinct.
- Publish evidence for every admission and release decision.

### D. Contributor onboarding
- Break work into bounded issues with acceptance criteria.
- Identify first contributions that can be completed and reviewed safely.
- Provide exact reproduction steps for defects.
- Credit accepted contributions accurately and consistently.

## Release gate

A project may be called released only when its maintainers can point to:
1. A defined version and changelog.
2. Source at the corresponding tag or immutable revision.
3. A successful, relevant verification record.
4. Reproducible installation or execution instructions.
5. Known limitations and security notes.
6. Correctly named release assets, if assets are published.

Passing documentation validation alone does not prove software correctness or security.

## Reporting cadence

Publish a concise status update at the end of each milestone window. Each report should list:
- Completed work with links to evidence.
- Work still in progress.
- Blockers and changed assumptions.
- CI and test status, with platform scope.
- Releases made, if any, and the exact tags.
- Next milestone's priorities.

## Revision policy

This plan may be revised when evidence, capacity, or risk changes. Record material revisions with a date and reason. Do not silently rewrite missed targets as if they had been met.
