# The LSAT study site

> How https://bamr87.github.io/law-ai/ is made: the approved question bank and library, exported to one file and built by a pinned release of the study platform.

```bash
lsat-site/build /tmp/lsat && python3 -m http.server -d /tmp/lsat -b 127.0.0.1 8002    # look at it
lsat-site/course.py > course.json                                                      # only the course file
STUDY=<study>/dist lsat-site/build /tmp/lsat                                           # with your own build of study
```

It needs Python 3.12, Node 22 or later, and nothing installed. The first build downloads the release.

![A question with its explanation](../docs/images/lsat-site-desktop-explanation.png)

## What is where

| Path | What it is |
| --- | --- |
| `course.py` | Reads the bank and the library in `backend/law_ai/lsat/services/data/`, and writes the course in the format [`study/course/v1`](https://github.com/bash-365/study/blob/main/docs/course-format.md). Standard library only |
| `study.lock` | The release of [study](https://github.com/bash-365/study), by its checksum |
| `build` | Fetches that release, exports and builds. The platform refuses a course with a mistake, such as a link that leads nowhere |

There is nothing to write here for a new question or article: approve it into the bank, and the next push to `main` publishes it. There is no snapshot to refresh. `.github/workflows/deploy-lsat-pages.yml` builds each pull request that touches the bank or this directory, and publishes `main`.

## What the exporter decides

- **Articles** appear only if their status is `reviewed`, in the order of the reading lists.
- **Each kind of question** becomes an objective, with its playbook as "How to work a question of this kind" and as a lesson.
- **Letters of choices.** The options are shuffled, so "B commits the converse" becomes a reference that shows the right letter. Every standalone B to E in an explanation is one, and an A only before a verb. 19 questions keep their order, as their text uses the letters as names: comparative passages, and some with people or statements called A to E.
- **Logic Games** has the weight 0: it can be practised, and does not count towards the plan or the progress, as the test has had no games since August 2024.
- **Exams** follow LSAC's format until June 2027 and from August 2027. Each says how it differs from the real one.
- **Questions that only a machine has reviewed** say so with their explanation.

## Moving from the site before

The addresses of the former site (`#lr`, `#article-…`, `#catalog-…`) lead to the new pages, and the progress stored in a reader's browser is taken over on the first visit. The former program is in [`lsat-static/`](../docs/lsat-static.md) until BL-20261228-01 is done. Why the site changed: [ADR 0010](../docs/adr/0010-lsat-site-on-the-shared-platform.md).
