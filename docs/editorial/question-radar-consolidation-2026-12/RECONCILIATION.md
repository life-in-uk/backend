# Question Radar: reconciliation of the 85 raw records

Each raw record from the three rounds and where it went. No original evidence was deleted: merged records keep their threads inside the consolidated item, and the original reports are preserved unchanged in [`sources/`](sources/) (SHA-256 below).

| Raw record | Consolidated item(s) | Disposition |
|---|---|---|
| R1-1 | QR-001 | Lead record of merged QR-001 (New Guide) |
| R1-2 | QR-002 | New Guide |
| R1-3 | QR-003 | Lead record of merged QR-003 (New Guide) |
| R1-4 | QR-001 | Merged into QR-001 (lead record R1-1); evidence kept |
| R1-5 | QR-003 | Merged into QR-003 (lead record R1-3); evidence kept |
| R1-6 | QR-004 | Lead record of merged QR-004 (New Guide) |
| R1-7 | QR-005 | New Guide |
| R1-8 | QR-006 | New Guide |
| R1-9 | QR-007 | Lead record of merged QR-007 (New Guide) |
| R1-10 | QR-008 | New Guide |
| R1-11 | QR-004 | Merged into QR-004 (lead record R1-6); evidence kept |
| R1-12 | QR-009 | Lead record of merged QR-009 (New Guide) |
| R1-13 | QR-063 | Lead record of merged QR-063 (New Guide) |
| R1-14 | QR-010 | New Guide |
| R1-15 | QR-011 | New Guide |
| R1-16 | QR-012 | New Guide |
| R1-17 | QR-013 | New Guide |
| R1-18 | QR-014 | Deferred or insufficient evidence |
| R1-19 | QR-015 | New Guide |
| R1-20 | QR-016 | New Guide |
| R1-21 | QR-017 | Deferred or insufficient evidence |
| R1-22 | QR-018 | New Guide |
| R1-23 | QR-019 | New Guide |
| R1-24 | QR-020 | Deferred or insufficient evidence |
| R1-25 | QR-021 | Policy watch or time-sensitive update |
| R1-26 | QR-022 | New Guide |
| R1-27 | QR-023 | New Guide |
| R1-28 | QR-024 | New Guide |
| R1-29 | QR-025 | New Guide |
| R1-30 | QR-026 | New Guide |
| R1-31 | QR-027 | New Guide |
| R1-32 | QR-028 | Deferred or insufficient evidence |
| R1-33 | QR-029 | Duplicate or merged candidate |
| R1-34 | QR-030 | New Guide |
| R1-35 | QR-009 | Merged into QR-009 (lead record R1-12); evidence kept |
| R1-36 | QR-031 | New Guide |
| R1-37 | QR-032 | New Guide |
| R1-38 | QR-033 | New Guide |
| R1-39 | QR-034 | Deferred or insufficient evidence |
| R1-40 | QR-035 | Deferred or insufficient evidence |
| R1-41 | QR-036 | New Guide |
| R1-42 | QR-037 | Deferred or insufficient evidence |
| R1-43 | QR-038 | Policy watch or time-sensitive update |
| R1-44 | QR-039 | Deferred or insufficient evidence |
| R1-45 | QR-040 | Deferred or insufficient evidence |
| R1-46 | QR-041 | Existing Guide improvement |
| R1-47 | QR-042 | New Guide |
| R1-48 | QR-043 | New Guide |
| R1-49 | QR-007 | Merged into QR-007 (lead record R1-9); evidence kept |
| R1-50 | QR-044 | Deferred or insufficient evidence |
| R1-51 | QR-045 | Existing Guide improvement |
| R1-52 | QR-064 | Merged into QR-064 (lead record R2-4); evidence kept |
| R1-53 | QR-046 | New Guide |
| R1-54 | QR-047 | Existing Guide improvement |
| R1-55 | QR-048 | Deferred or insufficient evidence |
| R1-56 | QR-049 | Existing Guide improvement |
| R1-57 | QR-050 | Existing Guide improvement |
| R1-58 | QR-051 | Existing Guide improvement |
| R1-59 | QR-052 | Duplicate or merged candidate |
| R1-60 | QR-053 | Duplicate or merged candidate |
| R1-61 | QR-054 | Duplicate or merged candidate |
| R1-62 | QR-055 | New Guide |
| R1-63 | QR-056 | Existing Guide improvement |
| R1-64 | QR-057 | Existing Guide improvement |
| R1-65 | QR-058 | Existing Guide improvement |
| R1-66 | QR-059 | Existing Guide improvement |
| R1-67 | QR-065 | Lead record of merged QR-065 (Duplicate or merged candidate) |
| R1-68 | QR-060 | Existing Guide improvement |
| R1-69 | QR-061 | Duplicate or merged candidate |
| R1-70 | QR-062 | Duplicate or merged candidate |
| R1-71 | QR-066 | Merged into QR-066 (lead record R2-7); evidence kept |
| R2-1 | QR-067, QR-068 | Split into QR-067 (New Guide) and QR-068 (Policy watch or time-sensitive update) |
| R2-2 | QR-069 | New Guide |
| R2-3 | QR-070 | New Guide |
| R2-4 | QR-064 | Lead record of merged QR-064 (New Guide) |
| R2-5 | QR-071 | Deferred or insufficient evidence |
| R2-6 | QR-072 | Deferred or insufficient evidence |
| R2-7 | QR-066 | Lead record of merged QR-066 (Deferred or insufficient evidence) |
| R3-1 | QR-073 | Existing Guide improvement |
| R3-2 | QR-074 | New Guide |
| R3-3 | QR-075 | New Guide |
| R3-4 | QR-063 | Merged into QR-063 (lead record R1-13); evidence kept |
| R3-5 | QR-064 | Merged into QR-064 (lead record R2-4); evidence kept |
| R3-6 | QR-065 | Merged into QR-065 (lead record R1-67); evidence kept |
| R3-7 | QR-076 | Cross-linking opportunity |

## Arithmetic

- Raw records: 85 (Round 1: 71, Round 2: 7, Round 3: 7).
- Lead or sole records: 74; merged into another item: 10; split: 1 (R2-1 into two items).
- Unique items: 76 = 85 raw − 10 merged into another item + 1 extra item from the R2-1 split.

## Source snapshot hashes

| File | SHA-256 | Origin |
|---|---|---|
| sources/round-1-CANDIDATES.md | `33ab423f3b240af2b4de5a0cbf8ffd3dbee01b95dfd74dbe5e08eaa72cd761a0` | PR #98 head be32100 (identical on editorial/question-radar-98-closeout 859bb58) |
| sources/round-1-NEXT-BATCH.md | `146c7771b1d87fdec0fcd600fd613542ea30150b99ec0c25d940b0cdc6c9cb0e` | PR #98 head be32100 |
| sources/round-1-REPORT.md | `bf47c9f01a33f622ec0566923490889c8efd453eacb578ede53c4415d36bf375` | PR #98 head be32100 |
| sources/round-1-SOURCES.md | `8fa5c3949828e6032afee4ce9e0d11c1c556b9b27ef59abab131863d19ea52c4` | PR #98 head be32100 |
| sources/round-2-ROUND-2.md | `8b258b1c1fe2b1a8f62bb544b5fab1f9ff588acce55f701d98d4644d4fb64127` | Uncommitted ROUND-2.md in the PR #98 closeout worktree (byte-identical copy) |
| sources/round-3-ROUND-3.md | `cce4c2c04031db96fda5532ac85ea3c43814e3a3e04915b0574834744b868e9c` | Uncommitted ROUND-3.md in the PR #98 closeout worktree (byte-identical copy) |
