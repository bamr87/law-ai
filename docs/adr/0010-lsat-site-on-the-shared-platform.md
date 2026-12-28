# 0010 — The LSAT site is made by the platform that other courses share

> GitHub Pages serves a site that study, a small program with a repository of its own, makes from the approved bank. It replaces the Next.js export in `lsat-static/`, and makes the LPIC-1 course's site too.

- **Status**: proposed (2026-12-28; ratified by merging this PR)

## Context

The fleet has two courses, for the LSAT and for LPIC-1. This repository's static site had most of what both need, and was written for the three sections of this test: another course could not use it. It also needed 280 kB of lock file, a build with a few hundred packages, a snapshot of the bank in the repository, and a workflow that refreshed the snapshot.

The maintainer asked for one learning platform across the fleet, and chose a repository of its own for it.

## Decision

1. **[study](https://github.com/bash-365/study) makes the published site** from one course file. Its first decision record has what was looked at before, and why it was built.
2. **`lsat-site/course.py` writes that file from the approved bank**, at build time. There is no snapshot. The review of questions stays as it is: what is not approved is not in the bank.
3. **`lsat-site/study.lock` pins a release by its SHA-256.** Building needs Node and Python, and no npm.
4. **`lsat-static/` stays in the repository, unpublished**, because the design sync and the parity audit read its components. Retiring it is BL-20261228-01.

## Consequences

- The site gains timed sections, a review that brings back what was missed, a day-by-day plan until the test, search, pages that can be linked and read without JavaScript, and the format of August 2027.
- An explanation names the choice that the reader sees. On the former site, and still in the lab, 176 of 211 questions had a letter that shuffling did not follow (BL-20261228-02).
- Old addresses and stored progress carry over.
- The site and the lab no longer share components. They share the bank, the library and the playbooks.
- Until `lsat-static/` is retired, its tests and its snapshot still have to pass.

## Alternatives Considered

- **Make `lsat-static/` general, and let LPIC-1 use it**: bashOS would depend on this repository, and on npm. Rejected.
- **Keep both sites**: each improvement is made twice, which is why the courses had drifted apart. Rejected.

## Supersedes / Superseded by

- Supersedes the delivery part of specs 025 and 046 (the Next.js export and its snapshot) for the published site.
- Superseded by: none
