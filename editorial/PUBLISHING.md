# Publishing the book

[`SETUP.md`](../SETUP.md) says how to set up GitHub for this. Do that first.

## Prepare a proof

1. Branch from `staging` and edit the Markdown. Use the [manifest](../manuscript/edition.json) to add or reorder files and volumes. A volume's `cover` and `endpapers` are optional.
2. Open a pull request to `staging`, look at the checks and merge.
3. Build the volumes on your computer, or run `make proof` with Docker, and read the pages. Open the EPUB on a phone or an e-reader: check that the Notes pop up and the images zoom.

The build fails on LaTeX errors, unknown citations, missing glyphs, fonts that aren't embedded and cover text that doesn't fit. Set `BOOK_STRICT=1` to make it fail on missing or undersized images too. Suggestions about grammar and LaTeX style are only reports.

## Add a cover

Add this to the volume in the manifest, and write the text in `manuscript/back-covers.md` under `## Volume I` (the first paragraph is the headline) and `## Series`. Then build the volume and its cover: the number of pages sets the width of the spine.

```json
"cover": {"image": "plates/cover.png", "colour": "335577", "credit": "Who made the picture."}
```

## Release an edition

1. Before the first release, set `length: unwritten` to `error` in [`rules.yaml`](rules.yaml), so that no empty chapter gets out.
2. Set the next `version` in the manifest through a pull request to `staging`: `1.0.0-rc.1` for a first public draft, `1.0.0` for the first edition.
3. Open a pull request from `staging` to `main` with the [release checklist](../.github/PULL_REQUEST_TEMPLATE/release.md).
4. In its checks, choose **Review deployments**, then `book-signoff`, and approve. This is the owner's sign-off. The checklist in a comment is optional, but if you post one it must be complete.
5. When the checks pass, use **Create a merge commit**. GitHub builds the book again, compares its pages and text with the proof you approved, and publishes the files under **Releases**.
6. Open a pull request from `main` back to `staging` and merge it with a merge commit.

If publishing fails, rerun the failed jobs of the same run.

Never change `slug` after the first release. It names the files and identifies the EPUBs, so readers would lose their bookmarks.
