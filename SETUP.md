# Set up a new book

From an empty repository to the first page. Steps 1 to 3 are needed. Step 4 is needed before the first release.

## 1. Make the repository

On GitHub, choose **Use this template** and **Create a new repository**. Then clone it and make the branch where the work happens:

```sh
git switch -c staging
git push -u origin staging
```

`main` holds published editions only. Everything else goes to `staging`.

**Public or private?** On GitHub's free plan, the branch rules and the sign-off in step 4 work only in public repositories.

## 2. Make it yours

| File | What to change |
|---|---|
| [`manuscript/edition.json`](manuscript/edition.json) | Title, author, web page (it must start with `https://`), rights, and a `slug` in small letters and hyphens. Settle the slug before the first release: it can't change later |
| [`manuscript/copyright.md`](manuscript/copyright.md) | The copyright page |
| [`AGENTS.md`](AGENTS.md) | The last section, *This book* |
| `README.md` | Write one about your book |
| `SETUP.md` | Delete it once you have finished |

**If the book already exists as notes or chapters**, copy them in before you go on, and keep a copy of the originals until the lint and the build pass:

| You have | It goes in |
|---|---|
| Chapters, written or only planned | `manuscript/vol-N/`, listed in `edition.json`. Each starts with the two heading lines in the [conventions](editorial/plans/registry/markdown-conventions.md). A file with only its headings gets a warning, not an error |
| Conversations with an AI tool | `research/investigations/results/`, unedited |
| A style guide | `editorial/VOICE-GUIDE.md`. Keep the sections on Notes and citations |
| Reading lists and facts to check | `research/`. Only checked facts go in `research/registry/facts.md` |
| Notes on the cast, the story or the setting | `materials/` |
| Open questions and decisions | the [planning board](editorial/plans/README.md) |

Then correct the links between them. If there are no notes yet, start with [the idea](editorial/plans/idea.md). The two files in `manuscript/vol-1/` are examples: replace them and list your own in `edition.json`.

## 3. Prepare your computer

The lint and the fast tests need Python 3.11 or later:

```sh
pip install pyyaml pillow pytest
make lint
make test
```

To build the book you need either Docker (`make proof`) or Pandoc and LaTeX: the [build notes](tools/build/README.md) list the packages. They also show how to run the lint before every commit.

Maps are optional. `tools/build/build.sh media` installs what they need the first time.

## 4. Protect the branches and the release

"Use this template" copies files, not settings. These commands make them. They need the [GitHub CLI](https://cli.github.com) and must be run by an admin, from inside the clone.

**Rules for `staging`.** Changes come through pull requests, and the checks must pass:

```sh
gh api repos/{owner}/{repo}/rulesets --input - <<'JSON'
{
  "name": "Manuscript integration", "target": "branch", "enforcement": "active",
  "conditions": {"ref_name": {"include": ["refs/heads/staging"], "exclude": []}},
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": 0, "dismiss_stale_reviews_on_push": false,
      "require_code_owner_review": false, "require_last_push_approval": false,
      "required_review_thread_resolution": true, "allowed_merge_methods": ["merge", "squash", "rebase"]}},
    {"type": "required_status_checks", "parameters": {
      "strict_required_status_checks_policy": false,
      "required_status_checks": [
        {"context": "Stage 1 - Manuscript content"},
        {"context": "Stage 2 - Pure-Python tests"},
        {"context": "LaTeX checks"}]}}
  ]
}
JSON
```

**Rules for `main`.** The same, and also the sign-off and the proof:

```sh
gh api repos/{owner}/{repo}/rulesets --input - <<'JSON'
{
  "name": "Approved book releases", "target": "branch", "enforcement": "active",
  "conditions": {"ref_name": {"include": ["refs/heads/main"], "exclude": []}},
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": 0, "dismiss_stale_reviews_on_push": false,
      "require_code_owner_review": false, "require_last_push_approval": false,
      "required_review_thread_resolution": true, "allowed_merge_methods": ["merge"]}},
    {"type": "required_status_checks", "parameters": {
      "strict_required_status_checks_policy": true,
      "required_status_checks": [
        {"context": "Stage 1 - Manuscript content"},
        {"context": "Stage 2 - Pure-Python tests"},
        {"context": "LaTeX checks"},
        {"context": "Book release sign-off"},
        {"context": "Manuscript checks and proof"}]}}
  ]
}
JSON
```

GitHub counts a skipped check as passed. That is why the first three are listed again here.

**The sign-off.** This makes you the only person who can approve a release:

```sh
gh api --method PUT repos/{owner}/{repo}/environments/book-signoff --input - <<JSON
{"reviewers": [{"type": "User", "id": $(gh api user --jq .id)}], "prevent_self_review": false}
JSON
```

Then open **Settings → Environments → book-signoff** and untick **Allow administrators to bypass configured protection rules**.

**Check two settings** under **Settings → Actions → General**: *Workflow permissions* should be read-only, and *Allow GitHub Actions to create and approve pull requests* should be off. The workflows ask for the little more they need. They use no secrets.

The first run builds a LaTeX image, which takes several minutes, and keeps it as a package named after the repository. Later runs reuse it.

## 5. Check that it works

Open a small pull request to `staging`. The lint, the tests and the LaTeX check should run and pass. You are ready to write.
