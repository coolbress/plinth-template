# Changelog

The format is [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
versions follow [Semantic Versioning](https://semver.org/). A MAJOR version
means `copier update` on an instance needs hands.

## [Unreleased]

## [1.59.0] - 2026-12-14

**`CONTRIBUTING.md`, `docs/agents/issue-tracker.md` and `docs/how-to/keep-this-project-current.md` say more, the monthly template reminder fetches the checker's areas too, and the run stage's `python:3.12-slim` digest moves.** `plinth_sha`'s default stays at b27fdb1 (v2.50.0), plinth's latest release, and `plinth_gitlab_integrity`'s with it. `copier update` needs no hands unless a project edited the lines named below; no question is added. No action is added, so the Actions allowlist is unchanged. `AGENTS.md` does not change.

### Files and questions

- `Dockerfile`
- `.github/workflows/template-reminder.yml`
- `CONTRIBUTING.md`
- `docs/how-to/keep-this-project-current.md`
- `docs/agents/issue-tracker.md`

### Changed

- **`CONTRIBUTING.md` and `docs/agents/issue-tracker.md` say how to choose an idea's path** (coolbress/plinth#1388, #424): `CONTRIBUTING.md`'s "Land a change" step 1 chooses the path by what goes wrong if the idea is wrong, and `docs/agents/issue-tracker.md` gains a "Choose the path" section and what a ticket written from recorded decisions carries, in the GitHub and the GitLab copy. Listed here because #424 did not. `copier update` needs no hands unless a project edited those sections; no question is added.
- **`CONTRIBUTING.md` says what `scripts/clean-worktrees.sh`'s list may write** (coolbress/plinth#1447, #408): step 8 no longer says the list "changes nothing". It says the list removes nothing but may fetch a merged pull request's last head (a merge request's, on GitLab) from its own ref, objects only: no ref, no `FETCH_HEAD`, no working tree, once the installed plinth carries that change. No plinth version is named.
- **`docs/how-to/keep-this-project-current.md` says a template release arrives with the plinth release that pins it** (coolbress/plinth#1448, #408): step 2 gains a paragraph, in the GitHub and the GitLab render: `/plinth:template-update` can say there is nothing to update while a newer template release exists, and a plinth that carries that change names that release. These two lines are the only rendered lines that change. `copier update` needs no hands unless a project edited those lines; no question is added.
- **This repository's `CONTRIBUTING.md` says the first warning dispatches the `e2e`** (#266, #408): the first time the base-image watch or a project's `image` job reports a finding as a warning, coolbress/plinth's `e2e` is dispatched that day. This repository's process only; nothing reaches an instance.
- **The monthly template reminder fetches the checker's areas too** (coolbress/plinth#1521): plinth's `scripts/floor-check.py` runs its code from `scripts/floor_check/` beside it once that change lands, and the reminder's fetch step now reads the areas the fetched checker imports and fetches each one, with `floor_check/__init__.py`, from the same plinth commit. A checker from before the split imports none, and the step asks for nothing more. A project whose reminder is older and whose plinth pin is raised past the split gets no reminder: the reminder's log names the missing `floor_check/` in one line, until `copier update` brings this file. `copier update` needs no hands unless a project edited this workflow's fetch step; no question is added. No action is added, so the Actions allowlist is unchanged.
- **The run stage's `python:3.12-slim` digest moves from `5e2bdb1` to `5b5fe80`** (#414, Dependabot's base-images group): a `backend`, `data-ml` or `web` project's image is built on the newer published image. `copier update` needs no hands unless a project changed that `FROM` line; if it did, keep the newer digest.
- **Releases run on a train: at most twice a week, on Monday and Thursday, with a named hotfix path** (#351). `CONTRIBUTING.md`'s "Cut a release" opens with the cadence and the two hotfix cases: a published advisory against something the template renders or pins, or a rendered project that cannot install or whose required check fails because of the template. Inside the release window `test_a_release_waits_for_the_train` stops a release whose section is dated less than 3 days after the section before it, unless the new section has a `hotfix: <reason>` line in its summary, and a release dated later than the day after the run. Merges stay small and frequent between releases. This repository's process only; nothing reaches an instance.

## [1.58.0] - 2026-12-09

**`docs/agents/issue-tracker.md` says to write issues and pull requests in the product's voice.** Its "Public records" section, in the GitHub and the GitLab copy, gains a paragraph: product facts and dated decisions with no actor, no agent session, worker or coordinator as an actor, no delegation told, and a verification's independence stated as a fact (coolbress/plinth#1498, #419). `plinth_sha`'s default stays at b27fdb1 (v2.50.0), plinth's latest release, and `plinth_gitlab_integrity`'s with it. `copier update` needs no hands unless a project edited that section; no question is added. No action is added, so the Actions allowlist is unchanged. `AGENTS.md` does not change.

### Files and questions

- `docs/agents/issue-tracker.md`

### Changed

- **`docs/agents/issue-tracker.md` says to write records in the product's voice** (coolbress/plinth#1498, #419): its "Public records" section, in the GitHub and the GitLab copy, gains a paragraph. A record carries product facts and decisions; a decision is dated and written without an actor ("Decided 2026-12-08: …", not "the owner decided"); no agent session, worker or coordinator appears as an actor, and no delegation is told; how independent a verification was is stated as a fact ("read by its author, not by a second review", "run before the pull request" (the merge request, on GitLab), "at the merge"). The local housekeeping that stays out of a record now names which sessions ran. Rules addressed to whoever does the work, such as `AGENTS.md`'s about sessions and `CONTRIBUTING.md`'s "Several sessions at once", stay as they are. An existing project receives the paragraph at its next update; `copier update` needs no hands unless the project edited that section.

## [1.57.0] - 2026-12-09

**An edit to a merged or closed pull request, once its head carries the new line, no longer runs the `ci` and `label` jobs; the look back's question 5 names the README's Releasing section and `docs/agents/product.md`.** The calling jobs `ci` and `label` carry one `if:` line, false only for an `edited` event on a closed pull request (coolbress/plinth#1500, #416); the `image` job of a `backend`, `data-ml` or `web` project still runs on such an edit, and an edit to a pull request merged before the line arrived still runs every job. Question 5 of the look-back form now asks about the README's Releasing section and whether `docs/agents/product.md` still says what the project gives people (coolbress/plinth#1475, #417). `plinth_sha`'s default moves from 05cd5d6 (v2.49.0) to b27fdb1 (v2.50.0), plinth's latest release, which this repository's own workflows call, and `plinth_gitlab_integrity`'s default with it (`WI4RFq8F…`). An existing project on GitHub raises its plinth pin to v2.50.0 or later before it takes the line: in the other order its required `ci / floor-check` fails. `copier update` needs no other hands unless a project edited the lines named below; no question is added. No action is added, so the Actions allowlist is unchanged. `AGENTS.md` does not change.

### Files and questions

- `.github/ISSUE_TEMPLATE/look-back.yml`
- `.github/workflows/ci.yml`
- `.github/workflows/label.yml`

### Changed

- **An edit to the title or description of a merged or closed pull request whose head carries the line below no longer runs the `ci` and `label` jobs** (coolbress/plinth#1500, #416): GitHub sends `edited` for a closed pull request too, and each edit ran the whole CI on its old head, for no one; on a private repository each job is billed (coolbress/plinth#1500). The calling jobs `ci` in `.github/workflows/ci.yml` and `label` in `.github/workflows/label.yml` carry one line, false only for that event:

  ```yaml
      if: ${{ !(github.event.action == 'edited' && github.event.pull_request.state == 'closed') }}
  ```

  A push, a review and every event on an open pull request run as before: a retitled open pull request still re-runs `ci / pr-title`, the `on:` and `concurrency:` blocks are unchanged, and no `ci / <job>` check name changes. Reopening a closed pull request sends `reopened`, which runs everything on its head. `plinth_sha`'s default moves from 05cd5d6 (v2.49.0) to b27fdb1 (v2.50.0), the first plinth release whose `ci / floor-check` admits this line, and `plinth_gitlab_integrity`'s default with it (`WI4RFq8F…`). GitLab renders neither file and gets no line.

  In a `backend`, `data-ml` or `web` project, the `image` job in `ci.yml` still runs on such an edit: it is a plain job beside `ci`, with no `if:` and no `needs:`, so it still takes a runner and builds the container. A `cli`, `library` or `dashboard` project has no `image` job, and such an edit starts no job there.

  The line acts only on a pull request whose head commit carries it, one made after the line reached the project's default branch: the `edited` event of a closed pull request runs the workflow files at that pull request's head (coolbress/plinth#1500, Findings). An edit to a pull request merged or closed before the line arrived still runs every job, `ci` and `label` included.

  The order for an existing project on GitHub: first raise its plinth pin to v2.50.0 or later (merge Dependabot's pull request that names it, or raise the `uses:` lines by hand), then take the line through `/plinth:template-update`, or add it by hand as the same text. In the other order the required `ci / floor-check` fails on the pull request that adds the line: v2.49.0's floor-check reads any `if:` on the `ci` job as a gate. A project that carries its own test or rule against any job-level `if:` fails it on this line until that test admits this one expression, the text above in full.

- **The look back's question 5 names the README's Releasing section and `docs/agents/product.md`** (coolbress/plinth#1475, #417):
  it read "Where the README, `AGENTS.md` or `docs/how-to` say something the code no longer does"; it now reads "Where the README (its Releasing section included), `AGENTS.md` or `docs/how-to` say something the code no longer does, and whether `docs/agents/product.md` still says what the project gives people and where it goes". An existing project receives the form at its next update; `copier update` needs no hands unless the project edited that question.

## [1.56.0] - 2026-12-06

**Every render gets `docs/agents/product.md`, a record of what the project gives people that plinth's guide reads; the README's Releasing section says its path applies when the project publishes that way; the rendered `CHANGELOG.md` no longer says to delete it.** The record holds three facts and the open decisions, each `not recorded` until the person or `/plinth:new-project` writes it, and is in `_skip_if_exists`: an update brings it to a project that lacks it and never changes one that has it (#409, #411). The `CHANGELOG.md` note told a project that never tags to delete the file, which plinth's floor check requires (FC-A03); it now says the file stays, and a project that already deleted it is told by the floor check, since an update does not bring it back (#410, #412). On GitLab, the update how-to names `/plinth:template-update` (#347, #407); the questions' examples, the Render cost lines and the permissions page carry no one person's figures (#406). `copier update` needs no hands unless a project edited the lines named below; no question is added. No job, check or action changes, so the Actions allowlist is unchanged. `AGENTS.md` does not change. `plinth_sha`'s default stays at 05cd5d6 (v2.49.0), plinth's latest release, which this repository's own workflows call; `plinth_gitlab_integrity`'s default stays with it (CDnLOHtQ…).

### Files and questions

- `.claude/permissions.md`
- `CHANGELOG.md`
- `README.md`
- `docs/agents/product.md`
- `docs/how-to/keep-this-project-current.md`
- `tests/per_run_temp.py`

### Added

- **`docs/agents/product.md`, what the project gives people** (#409): three
  facts (`gives`, `goes to`, `for`) and the open decisions, every value
  `not recorded` until the person or `/plinth:new-project` writes it. A
  project made earlier receives it at its next update; an update never
  changes it once it exists (`_skip_if_exists`). The README's Releasing
  section now says its release path applies when the project publishes that
  way, and points at the record.

### Changed

- **The rendered `CHANGELOG.md` no longer says to delete it** (#410): a
  project that never tags was told to delete the file, and plinth's floor
  check fails a repository without it (FC-A03), so following the text turned
  `ci / floor-check` red. The note now says the file stays, before the first
  release and after it. An existing project receives the changed note at its
  next update. An update does not bring back a file the project deleted, so a
  project that already deleted it is told by the floor check, which fails it
  until `CHANGELOG.md` is restored by hand.

- **On GitLab, "Update the template" names `/plinth:template-update`** (#347):
  the rendered `docs/how-to/keep-this-project-current.md` no longer tells the
  agent to run `/plinth:floor-check`'s `copier update` line by hand. It says
  what plinth's skill does there since coolbress/plinth#1012 (plinth v2.46.0):
  a plan, then a draft merge request, and, with `--archetype`, a move whose plan
  names the jobs that stop and start and reads whether "Pipelines must
  succeed" and `main`'s protection are on, printing a `glab api` line for a
  Maintainer when one is off and pointing at `/plinth:floor-check` when one
  could not be read. The GitHub page is unchanged byte for byte. A
  GitLab project gets the page through `/plinth:template-update`; `copier
  update` needs no hands unless the project edited that section, so this is
  not MAJOR.

- **Wording only, no behaviour change** (#393 follow-up): the `records_language`
  question's example is no longer one language; the Render cost lines in the
  README say "besides what Claude Code costs you", not "the Claude subscription";
  `.claude/permissions.md` gives no one person's prompt frequencies, and says
  what the `git restore` row and `gh pr create` mean without them;
  `tests/per_run_temp.py` says `--basetemp` keeps the folder for debugging.

## [1.55.0] - 2026-12-03

**A rendered project's tests run with plain `uv run pytest` again, each run in a temporary folder of its own, and `scripts/heavy.sh` is no longer rendered; discarding uncommitted work and opening an issue prompt in every permission mode; the rendered documents carry no counts or examples from one machine, project or country.** `AGENTS.md` loses the queue's comment on its test command and its exit status 75, and gains a pointer to a new `CONTRIBUTING.md` step 8 on removing a merged change's worktree (#396, #394). A new pytest plugin, `tests/per_run_temp.py`, loaded from `pyproject.toml`, gives each run its own `--basetemp` (#395, #405). `.claude/settings.json` gains `permissions.ask`, 21 rules, and loses the allow rule for `scripts/heavy.sh` (#392, #396). `copier update` needs no hands unless a project edited the lines named below, `pyproject.toml`'s pytest `addopts` line among them (#395); a project's own `conftest.py` is not touched. No job, check or action changes, so the Actions allowlist is unchanged. `AGENTS.md` changes, so plinth's pin raise to this release owes an eval suite run. `plinth_sha`'s default moves from 4b701c6 (v2.47.0) to 05cd5d6 (v2.49.0), plinth's latest release, which this repository's own workflows call since #403; `plinth_gitlab_integrity`'s default moves with it, from DLZLcYE1… to CDnLOHtQ…, since `gitlab/python-ci.yml` differs between the two commits.

### Files and questions

- `.claude/permissions.md`
- `.claude/settings.json`
- `.claude/skills/verify/SKILL.md`
- `.github/ISSUE_TEMPLATE/task.yml`
- `.gitlab/issue_templates/Task.md`
- `AGENTS.md`
- `CONTRIBUTING.md`
- `README.md`
- `docs/agents/issue-tracker.md`
- `docs/agents/triage-labels.md`
- `docs/how-to/keep-this-project-current.md`
- `docs/how-to/publish-a-release.md`
- `pyproject.toml`
- `scripts/heavy.sh`
- `tests/per_run_temp.py`

### Changed

- **A rendered project's test command is `uv run pytest` again, and
  `scripts/heavy.sh` is no longer rendered** (#396, reversing #284).
  The queue was measured in #309: throughput rose with every run added, 1 to 4
  at once, while memory pressure did not follow, so no measurement supports its
  limit. The one failure that measurement found, two runs sharing pytest's
  temporary folder, is fixed in #398. `AGENTS.md` loses the queue's comment and
  its exit status 75; the general rule stays (a check not run locally is named
  under "Not verified"). `.claude/settings.json` loses the allow rule for
  `scripts/heavy.sh uv run pytest`, and the `verify` skill the script's name.
  `AGENTS.md` changes, so plinth's pin raise to this release owes an eval suite
  run.
- **`/plinth:template-update` on a project that has `scripts/heavy.sh`:** the
  file is no longer part of the template, and the project may delete it or keep
  it. Nothing in the project calls it after the update. #386 stays open as the
  place a limit comes back from, as an option a project turns on if a
  memory-bound suite shows the need.
- **An ask list: discarding uncommitted work and opening an issue prompt in
  every permission mode** (#391, #392). `.claude/settings.json` gains
  `permissions.ask`, 21 rules: `git reset --hard`, `git clean`,
  `git checkout -- <path>` and `git checkout .`, `git restore`,
  `git stash drop` and `git stash clear`, and `git worktree remove`, each plain
  and after `git -C <dir>`, and `gh issue create` (`glab issue create` on
  GitLab). In auto mode a command nothing allows goes to the classifier with
  no prompt; an ask rule prompts in every mode. A project's update brings new
  prompts: `git restore --staged` prompts too, since a rule cannot tell it from
  `git restore <path>`, and `git checkout -- <path>` prompts most often.
  `.claude/permissions.md` gains a section saying why each asks, which
  spellings match and what the list does not catch; it is a tripwire, not a
  guarantee. A project that edited `settings.json`'s `permissions` keeps its
  edits and merges the new list.
- **`docs/agents/triage-labels.md` says what a "Not sure yet" question does to a
  ticket** (coolbress/plinth#1389): one that is a question for the person keeps
  the ticket `needs-info` until its answer is in the body, and one that states
  its default does not block it. One line. The wording changed and nothing a
  project runs: `copier update` needs no hands unless the project edited it.
- **`docs/agents/issue-tracker.md` says how an issue's body is changed and
  how issues that name each other are filed** (coolbress/plinth#1389): the
  body fetched fresh into a new file and compared with the live one just
  before it is sent, and a placeholder first with the numbers edited in after.
  Two lines on each host. The wording changed and nothing a project runs:
  `copier update` needs no hands unless the project edited those lines.
- **The rendered documents carry no counts or examples taken from one machine,
  project or country** (#393): `.claude/permissions.md`, the issue tracker
  page, the ticket-id example in both task templates, the README's data-rules
  line, the release page's own-tags example and the test-timeout example. The
  wording changed and nothing a project runs: `copier update` needs no hands.

### Added

- **`CONTRIBUTING.md` says how a merged change's worktree and local branch go**
  (#394). A new step 8 names plinth's `scripts/clean-worktrees.sh`, run the way
  `/plinth:guide`'s between-pieces-of-work row says: a plan first, then only
  what that plan listed, on the person's word, keeping a worktree with work in
  it. `AGENTS.md`'s worktree rule points at it, in fewer words, so the file
  stays within its 8,192-byte cap. The wording changed and nothing a project
  runs: `copier update` needs no hands unless the project edited those lines.
  `AGENTS.md` changes, so plinth's pin raise to this release owes an eval
  suite run.

- **Each run of a project's suite gets a temporary folder of its own** (#395).
  A new pytest plugin, `tests/per_run_temp.py`, points pytest's `--basetemp`
  at a fresh folder under the system's temporary directory and removes it when
  the run ends, so two runs at once, of one user, no longer share
  `/tmp/pytest-of-<user>`. `pyproject.toml` loads it with `-p per_run_temp` in
  `addopts` and has `pythonpath = ["tests"]`, so every way of running the suite
  gets it and no `conftest.py` is added or touched: a project's own is kept as
  it is. A `--basetemp` a person passes still wins, and an xdist worker takes
  its folder from its run. `/plinth:template-update` adds the file and the two
  `pyproject.toml` lines; a project that edited its `addopts` line or has its
  own `pythonpath` merges those lines by hand.

## [1.54.0] - 2026-11-30

**A new question, off by default: `render_worker`, which lets a `backend` run all the time as a bot or a worker on Render, with its handler apart from the platform's client and a page each on connecting a Discord, Slack or Telegram bot; `AGENTS.md` names `/plinth:guide` for coming back and says what to do when a look back is due.** The question is GitHub only, and an existing `backend` gets its answer as `false` in `.copier-answers.yml` and no other file from it (coolbress/plinth#1072, #376, #377, #378, #382). `copier update` needs no hands unless a project edited the `AGENTS.md` "Coming back" line (#372, #385). No job, check or action changes, so the Actions allowlist is unchanged. The base-image watch now closes its own issue, in this repository only (#354, #384). `AGENTS.md` changes, so plinth's pin raise to this release owes an eval suite run. `plinth_sha`'s default moves from 5e0eac6 (v2.46.0) to 4b701c6 (v2.47.0), plinth's latest release, which this repository's own workflows call since #388; `plinth_gitlab_integrity`'s default stays, since `gitlab/python-ci.yml` is the same at both commits.

### Files and questions

- `.env.example`
- `AGENTS.md`
- `README.md`
- `docs/agents/issue-tracker.md`
- `docs/how-to/run-a-discord-bot.md`
- `docs/how-to/run-a-slack-bot.md`
- `docs/how-to/run-a-telegram-bot.md`
- `render.yaml`
- `src/<package>/bot.py`
- `tests/test_bot.py`
- question `render_worker`

### Added

- **A `backend` can run all the time as a bot or a worker: the question
  `render_worker`, off by default** (coolbress/plinth#1072).
  Yes adds `src/<package>/bot.py`, the worker's entry point
  (`python -m <package>.bot`), whose handler `answer(message)` sits apart
  from the platform's client and whose `run(client)` hands each message to
  it; `tests/test_bot.py`, which calls the handler with fake messages, needs
  no token, and fails when a handler opens a file to write, or logs or
  prints a message's text;
  and `BOT_TOKEN` in `.env.example`, read from the environment only. No
  platform's client is chosen: the worker stops, without a token on the
  token and with one logging that no client is connected. `render.yaml`
  declares one Render background worker built from the Dockerfile, the token
  as a secret with no value (Render asks for it when the Blueprint is
  created), and a commit deployed only once its checks pass. The README says
  what it costs (about US $7 a month, no free instance for a worker), that
  the bot runs only while the worker does, where the token goes, and carries
  a privacy notice the owner fills in, with each platform's rules linked and
  a "not legal advice" line. With `calls_claude` on as well, `render.yaml`
  names `ANTHROPIC_API_KEY` too and the README's "Where the key goes" says
  Render's Environment. A page each in `docs/how-to/` connects Discord's,
  Slack's or Telegram's client (discord.py, Bolt for Python,
  python-telegram-bot): how the bot connects with no public address, the
  token, a `main()` to paste in, and the platform's rules linked; Discord's
  page also paraphrases some points of its Developer Policy. GitHub
  only: on GitLab the answer yes is refused, and so is yes for a project
  named `bot`. **What an existing project gets** through
  `/plinth:template-update`: `render_worker: false` in `.copier-answers.yml`
  for a `backend`, nothing for any other archetype, and no other file
  changes. No job, check or action changes.

### Changed

- **`plinth_sha`'s default is 4b701c6 (plinth v2.47.0); `plinth_gitlab_integrity`'s
  stays `DLZLcYE1OgILYeY0BQahyBAaDqdTliN5Va2irZ087Og=`, the checksum of
  `gitlab/python-ci.yml`, which is the same at v2.46.0 and v2.47.0.** A
  project created at this release calls plinth v2.47.0's reusable workflows.
  An existing project keeps its own pin and checksum on `copier update`.

- **`AGENTS.md` names `/plinth:guide` for coming back, and says what to do
  when a look back is due** (#372). On GitHub the "Coming back" bullet starts
  with telling the person to type `/plinth:guide`, as plinth's guide, its
  arsenal and its `run-a-project.md` do, and a new bullet, "A look back",
  names `/plinth:floor-check` and the `Look back` issue form. On GitLab the
  "Coming back" bullet keeps its list and there is no look-back bullet: the
  guide reads GitHub only, and only GitHub has the form. To keep
  `AGENTS.md` within its 8,192-byte cap, the bullet's two rules for the
  writer, that automatic memory stays on the machine and that an item still
  owed goes into a follow-up issue, move to `docs/agents/issue-tracker.md`'s
  "What a record has to carry", which the bullet links; the second was there
  already. A project that edited the "Coming back" line meets a conflict on
  it on `copier update`. `AGENTS.md` changes, so plinth's pin raise owes an
  eval suite run.

- **The base-image watch ends its own issue: a run that passes writes a
  `## Outcome` into the open watch issue's body and closes it as completed**
  (#354). The Outcome names the day, the passing run and the template tag it
  rendered. Until now a maintainer closed the issue by hand and the ending
  lived in a comment. Only a pass closes it: a run that fails for any reason
  comments, as before, and with no watch issue open a pass changes nothing.
  This repository's workflow only; nothing reaches an instance.

## [1.53.0] - 2026-11-28

**Two new questions, both off by default: `calls_claude`, which lets a `cli`, `dashboard` or `backend` call Claude through one module with a fake-client test and the README on the key, and `scheduled_run`, which runs a `cli` on GitHub on a schedule with its results as the run's artifact; a `backend`'s publish page says where its image can run and what that costs.** Both questions are GitHub only, and an existing project gets each one's answer as `false` in `.copier-answers.yml` and no other file from them, so `copier update` needs no hands (coolbress/plinth#1071, coolbress/plinth#1070, #362). The 1.52.0 entry on `## This project` gains what a project with its own such section does on a conflict (#358). No job or check changes, and no action is added: `schedule.yml` uses the `actions/checkout` and `actions/upload-artifact` commits `release.yml` already pins, so the Actions allowlist is unchanged. `AGENTS.md`, `CLAUDE.md` and `.claude/` do not change, so plinth's pin raise to this release owes no eval suite run. `plinth_sha`'s default moves from 50a45c3 (v2.45.0) to 5e0eac6 (v2.46.0), plinth's latest release, which this repository's own workflows call since #374, and `plinth_gitlab_integrity`'s default moves with it.

### Files and questions

- `.env.example`
- `.github/workflows/schedule.yml`
- `README.md`
- `data/README.md`
- `docs/how-to/publish-a-release.md`
- `docs/how-to/use-another-model-provider.md`
- `pyproject.toml`
- `render.yaml`
- `src/<package>/claude.py`
- `src/<package>/prompts/system.md`
- `tests/conftest.py`
- `tests/test_claude.py`
- `tests/test_scheduled_run.py`
- `uv.lock`
- question `calls_claude`
- question `scheduled_run`

### Added

- **A `cli`, `dashboard` or `backend` can call Claude: the question
  `calls_claude`, off by default** (coolbress/plinth#1071). Yes adds the
  `anthropic` dependency and `src/<package>/claude.py`, the one place the
  client is made (from `ANTHROPIC_API_KEY` in the environment) and the model
  is named (`MODEL`), with the system prompt read from
  `src/<package>/prompts/system.md`; it logs sizes, timings, token counts
  and errors, never a message's text. `tests/conftest.py` fails any test
  that makes one of the SDK's clients (`Anthropic`, its async twin, and the
  Bedrock, Vertex and Foundry ones), even inside `except Exception`, and
  keeps the key out of the test run, so the tests and CI need no key;
  `tests/test_claude.py` answers with a fake client and fails when the model
  is named twice in the package or a message reaches the logs.
  `.env.example` lists the key (a `cli` and a `dashboard` get the file for
  it); a `dashboard` on Render names it in `render.yaml`, and a scheduled
  `cli` reads it from a repository secret. A README section, "Calls Claude",
  says to make a workspace of its own for the key and set its spend limit and
  the organization's first, never to paste the key into a chat, where the key
  goes, what Anthropic keeps (read 2026-11-28) and that the SDK logs whole
  requests at debug level, a notice for users, and when to ask someone
  qualified. `docs/how-to/use-another-model-provider.md` says what moving
  changes, starting with Google Gemini's unpaid tier. GitHub only: on GitLab
  the answer yes is refused, and so is a project named `claude` or
  `anthropic`. `tests/conftest.py` of a `web` project is unchanged; only its
  source name moved. **What an existing project gets** through
  `/plinth:template-update`: `calls_claude: false` in `.copier-answers.yml`
  for a `cli`, `dashboard` or `backend`, nothing for any other archetype, and
  no other file changes. A project named `claude` keeps its own
  `tests/test_claude.py` as it is on later updates, as one named
  `scheduled_run` does. Turning it on later is an answer change:
  `copier update --data calls_claude=true`. No job, check or action
  changes.

- **A `cli` can run on GitHub on a schedule: the question `scheduled_run`,
  off by default** (coolbress/plinth#1070). Asked of a `cli` only. Yes
  renders `.github/workflows/schedule.yml`, which runs `python -m <package>`
  every day at 06:17 UTC and by hand (Run workflow), writes what it prints to
  `data/processed/result.txt` and uploads that folder as the run's artifact.
  It calls GitHub's own actions only, and its token can read and not write,
  so nothing is committed. It also renders the `data/` folder `data-ml` has,
  `tests/test_scheduled_run.py`, which runs the workflow's line once, and a
  README section: where the results are, that a run can start late, the
  5-minute minimum, the 60-day rule on a public repository, a private
  repository's included Actions amount on GitHub Free, and that a public
  repository's run logs and artifacts are public. GitHub only: on GitLab the
  answer yes is refused, since a pipeline schedule was not tried. A project
  named `scheduled_run` is refused yes, since its own test and the shipped one
  would have the same name. **What an existing project gets** through
  `/plinth:template-update`: `scheduled_run: false` in `.copier-answers.yml`
  for a `cli`, nothing for any other archetype, and no other file changes.
  Turning it on later is an answer change: `copier update --data
  scheduled_run=true`. No job, check or action changes.
- **A `backend` project's publish page says where its image can run and
  what that costs** (#362). `docs/how-to/publish-a-release.md` gains
  "Where to run it, and what that costs": Render, Fly.io and Railway, each
  with its smallest always-on price and its free option as read on
  2026-11-28 and linked, whether it sleeps, how it fetches a private image
  from GHCR and where its secrets go. Render is recommended for a first
  deploy, because its guide documents fetching a private GHCR image with a
  token; its deploy is numbered steps naming the image the release made.
  The page says the image first has to listen on `PORT`, since the template
  chooses no web framework, and points a bot to Render's background workers.
  **What an existing project gets** through `/plinth:template-update`: that
  section on a `backend`'s publish page, nothing for any other archetype. No
  job, check or action changes.

### Changed

- **`plinth_sha`'s default is 5e0eac6 (plinth v2.46.0), and
  `plinth_gitlab_integrity`'s is `DLZLcYE1OgILYeY0BQahyBAaDqdTliN5Va2irZ087Og=`,
  the checksum of `gitlab/python-ci.yml` at that commit.** A project created
  at this release calls plinth v2.46.0's reusable workflows, and a GitLab one
  includes its pipeline. An existing project keeps its own pin and checksum
  on `copier update`.

### Fixed

- **1.52.0's entry for `## This project` said too little about a project
  that already has its own such section elsewhere in `AGENTS.md`** (#358).
  It said that section stays where it is with no conflict. That holds only
  when the update leaves the lines around it alone. coolbress/nexusbt's
  section sits right after `## Where you are`, whose bullets 1.52.0
  rewrites. Updating a copy of it from v1.50.3 to v1.52.0 (copier 9.18.2)
  left one conflict in `AGENTS.md`. The "before updating" side holds the old
  `## Where you are` bullets, a bullet the project had added among them, and
  the project's whole section; the "after updating" side holds only the new
  bullets. Taking the template's side drops the project's lines. **What such
  a project does:** keep the "after updating" side, move every line of its
  own from the "before updating" side (the bullets of its section, and any
  it added among the template's) under the `## This project` at the end of
  the file, then delete the conflict markers and what is left of the
  "before updating" side, its first `## This project` heading included.
  From then on its rules sit where no update reaches. No file in `template/`
  changes.

## [1.52.0] - 2026-11-27

**A sixth archetype, `dashboard` (a Streamlit page of tables and charts), an `AGENTS.md` that keeps under Always only what a machine holds and ends with a `## This project` section the template never changes, shorter pull-request form comments, a signed SBOM for a `backend` image, and strict `xfail`.** `AGENTS.md` moves from 14,260 to 7,963 bytes on the `cli` render, with the guidance moved to the page that owns it (#352, #358); the pull-request form's comments go from about 25 lines to 8 (#349); GitHub gains a `Look back` issue form, and the end-or-hand-over form saves before it deletes (#352). `copier update` needs no hands unless a project edited the lines these touch; each entry below names them. No job, check or action changes, so the Actions allowlist is unchanged: the SBOM signature uses the `actions/attest` commit `release.yml` already pins. `AGENTS.md` changes, so plinth's pin raise to this release owes an eval suite run. `plinth_sha`'s default moves from 9d0feb7 (v2.44.0) to 50a45c3 (v2.45.0), plinth's latest release, which this repository's own workflows call since #366, and `plinth_gitlab_integrity`'s default moves with it.

### Added

- **`AGENTS.md` ends with `## This project`, a section the template never
  changes** (#358). Its one line says this project's own rules go there and
  that a template update never changes the section; a test pins its text, so
  no later release changes it. A rule a project writes there merges cleanly
  on every update, where one beside a template line met a conflict. To make
  room within the file's 60 lines and 8,192 bytes, `main is protected` joins
  the paragraph after the commands, `## Agent skills` is one bullet, the
  review-findings and tests bullets are one, and two phrases are shorter.
  **What an existing project gets** through `/plinth:template-update`: the
  section at the end, and those lines rewritten; a line the project changed
  among them is a conflict as before. A project that already has its own
  `## This project` elsewhere in the file keeps it where it is, with no
  conflict, and gets a second one at the end: move its lines into the last
  one and delete the first. A project that added lines after `## Code Review
  Rules`, at the end of the file, meets one conflict there, this once: keep
  both sides, its lines under the new heading. No job, check or action
  changes.
- **A sixth archetype, `dashboard`: a page of tables and charts made with
  Streamlit** (coolbress/plinth#1069). `src/<package>/app.py` draws a sample
  table and one chart; `tests/test_dashboard_page.py` runs it with Streamlit's
  `AppTest`, with no browser, and fails when the page raises.
  `.streamlit/config.toml` keeps the page on localhost and turns off
  Streamlit's usage statistics; `.gitignore` adds `.streamlit/secrets.toml`.
  It has `data/` as `data-ml` does, no container, no release workflow, no
  login and no database. The `hosting` question is asked of it with `local`
  (the default) or `render`, which renders a `render.yaml` for one web
  service (about US $7 a month) and the README's warning that anyone with
  the address can read the page. Its start command is one line, not a `>-`
  block scalar, so `/plinth:floor-check` reads the file's health check and
  deploy trigger. Render is GitHub only, `local` renders on
  GitLab too. The README names Streamlit Community Cloud with its terms. The
  name `dashboard_page` is reserved for it, as each archetype's shipped tests
  are. **What an existing project gets** from `copier update`: nothing. Every
  other archetype renders byte for byte as before and records the same
  answers; `hosting` keeps a web app's default and help. Asked
  interactively, a web app's list also shows `On your computer`, which the
  validator refuses for it: the door reads the choices as plain `Label:
  value` lines, which copier's per-choice switch would change. No job, check or action changes, so the Actions allowlist
  is unchanged.
- **A `backend` release signs its image's SBOM as an attestation** (#335).
  `release.yml` gains a second `actions/attest` step, "Sign the SBOM of the
  image", with `sbom-path: sbom/sbom.spdx.json` and the image's name and
  digest as subject, at the same pinned commit as the record of how the
  image was built and under the same guard: not asked for a private
  repository owned by a personal account, `continue-on-error` for one owned
  by an organization. The run summary says the SBOM is signed and prints
  `gh attestation verify oci://<image> --repo <repo> --predicate-type
  https://spdx.dev/Document/v<version>`, or says why it is not;
  `docs/how-to/publish-a-release.md` says the same. The attestation is stored
  on GitHub only (`push-to-registry` stays at its default, false, as for the
  build record). No new action, so the Actions allowlist is unchanged.
- **A `Look back` issue form on GitHub** (#352, second part): the title
  `Look back YYYY-MM-DD`, by which `/plinth:guide` finds the last one
  (coolbress/plinth#1145), seven fixed questions, and a "Tickets made (at most
  three)" field. GitLab gets none: the guide reads GitHub only.
- **The end-or-hand-over form saves before it deletes, and hands over access**
  (#352): a final export of the data, the billing, and a mirror when the
  account closes, before the deletion steps; collaborators (members on
  GitLab) removed before archiving; and "For a handover", five steps from the
  new owner joining first to the PyPI trusted publisher.
- **`.gitignore` leaves out `*.log`, CSV files and top-level screenshots**
  (#352). CSV files under `tests/` and `src/` stay committed: a package's
  bundled table ignored would be left out of the build without a word.
  Screenshots are ignored only at the top level, so one under `docs/` or
  `src/` stays. A project that commits a CSV elsewhere adds a `!` line for it.
- **`CONTRIBUTING.md` says what a commit or an issue publishes** (a log, a
  screenshot, an attachment, notebook outputs) **and, in "Two people", who
  approves** (#352): a merge waits for the other person's approval, and the
  person who asked the agent for the change does not approve its pull request.

### Changed

- **`plinth_sha`'s default is 50a45c3 (plinth v2.45.0), and
  `plinth_gitlab_integrity`'s is `XXPLpWYPmlQ0OP0IjIIk27+E0e5StXfMtHZRotaZoL4=`,
  the checksum of `gitlab/python-ci.yml` at that commit.** A project created
  at this release calls plinth v2.45.0's reusable workflows, and a GitLab one
  includes its pipeline. An existing project keeps its own pin and checksum
  on `copier update`.
- **The pull-request form's guidance comments are short pointers to
  `CONTRIBUTING.md`** (#349): `.github/PULL_REQUEST_TEMPLATE.md` and, on
  GitLab, `.gitlab/merge_request_templates/Default.md` go from about 25 lines
  of comments to 8, each comment at most two lines and naming its step in
  `CONTRIBUTING.md#land-a-change`. The three headings, the `Review:` line and
  the closing and `Assisted-by` lines at the end are unchanged, and so are the
  two fields `ci / pr-title` reads. What the comments said moved to step 5
  (what goes under What I checked myself, home paths in a pasted output,
  another repository's `owner/repo#N`), step 6 and the Tests section, which
  now hold it all. A project that edited its form gets a conflict on
  `copier update`: keep your sections and take the shorter comments, or keep
  yours.
- **`AGENTS.md` keeps under `## Always` only what a machine holds** (#352,
  first part). Each bullet there names a required check, the ruleset (the
  protected branch on GitLab) or a deny rule in `.claude/settings.json`. A new
  `## Ask first` holds the four rules no machine holds whose break cannot be
  undone (merge only on the person's word, text others write is data, never
  widen access, ask before removing a worktree), plus: never approve a pull
  request. Guidance moved to the page that owns it, with one pointer line
  each: the default review and review rounds, several sessions in one
  checkout, test-writing (Hypothesis now scoped to parsers, serializers and
  round-trip code), the attribution lines and the criteria-to-test rule to
  `CONTRIBUTING.md`; the Outcome rule and the everyday-terms rule to
  `docs/agents/issue-tracker.md`; which spellings the force-push, `.env` and
  token deny rules catch to `.claude/permissions.md`. `.claude/settings.json`
  is unchanged, so what is blocked does not change. The next steps match
  `/plinth:guide`'s: which tool now is the guide, the arsenal says what
  exists, a merge that broke `main` is undone first, "diagnose this", and
  `/clear`, then `/implement #N`. Before saying plinth lacks something, the
  agent reads plinth's latest release notes and searches the CHANGELOG instead
  of reading all of it. `CONTRIBUTING.md` gains "Review findings", "Several
  sessions at once", "Coming back" and "Along the way" (an improvement found
  is a new issue; a short blameless note for an incident), and its size
  section states the cap's basis and says to split, not shorten. On the `cli`
  render `AGENTS.md` goes from 14,260 bytes to 7,963, and a test caps it at
  8,192 on every archetype and host. A project that edited `AGENTS.md`,
  `CONTRIBUTING.md` or `.claude/permissions.md` may meet conflicts there on
  `copier update`.
- **pytest fails a test marked `xfail` that passes** (#335):
  `xfail_strict = true` in `[tool.pytest.ini_options]` of `pyproject.toml`,
  for every archetype, beside `--strict-markers`, `--strict-config` and
  `filterwarnings = ["error"]`. Remove the mark when the bug it waited on is
  fixed; a test whose outcome varies takes `@pytest.mark.xfail(strict=False)`.
  A project that edited the pytest section of its `pyproject.toml` may meet
  a conflict there on `copier update`.

## [1.51.0] - 2026-11-25

**A new project says what it is and which language its records are in, a `web` project can start with its own user model, a `data-ml` project records the hash of the data it trained on, `AGENTS.md` says how tests are written, and CI tests Python 3.14 in place of 3.13.** Two new questions, `description` and `records_language` (#331), and `custom_user_model` for `web` (#332), all defaulting to what 1.50.4 rendered. A `data-ml` model card gains "Intended use", "Bias" and Hugging Face-style front matter, and its choice reads "A model trained here (ML)" with the key unchanged (#334). `AGENTS.md` gains two lines: Hypothesis for pure functions, parsers and serializers, and no paid outside service in tests (#336). `extra-python-versions` moves from 3.13 to 3.14, replaced and not added, with the policy written down (#333). `copier update` needs no hands unless a project edited the lines these touch; each entry below names them. No job, check or action changes, so the Actions allowlist is unchanged; the extra Python version runs inside `ci / test`. `AGENTS.md` changes, so plinth's pin raise to this release owes an eval suite run. `plinth_sha`'s default moves from 8452dd9 (v2.43.0) to 9d0feb7 (v2.44.0), plinth's latest release, which this repository's own workflows call since #344; `plinth_gitlab_integrity`'s default is the same at both commits.

### Added

- **Two questions: `description` and `records_language`** (#331).
  `description` (default empty) is one line saying what the project is; when
  given it is `README.md`'s first line under the title, and when empty the
  placeholder stays. `records_language` (default `English`, a language named
  in English such as `Korean`) is the language of the project's issues, pull
  or merge requests, commit messages and documents; `AGENTS.md` states it in
  its "Answer the person" line, in place of "written in English unless this
  line names another language", and says the headings tools read, Conventional
  Commit types and code stay in English. Neither has a validator, since
  `copier update` validates recorded answers again (#323); a blank
  `records_language` reads as English. plinth's
  `/plinth:new-project` passes both from its next pin raise
  (coolbress/plinth#1068); until then a render takes the defaults. An existing
  project gets the new line through `/plinth:template-update`, which records
  `English` and an empty description; `README.md` does not change, and
  `AGENTS.md` changes in that one line, with no hands unless the project
  edited it, where the update meets a conflict on it. `AGENTS.md` changes,
  so plinth's pin raise to this release owes an eval suite run.

- **A `data-ml` project records the SHA-256 of the data it trained on, and
  its model card says what the model is for and where it is biased** (#334).
  `train()` hashes the arrays `load_sample()` returns (`data_sha256()`: each
  array's dtype, shape and bytes; arrays of Python objects are refused) and
  writes the hash as a `data_sha256` row of the card's "How it was made"
  table and under the `data_sha256` key of `metrics.json`. The release check
  accepts that one text value in `metrics.json` and does not require it; it
  still refuses any other value that is not a number. `MODEL_CARD.md` gains
  "Intended use" and "Bias" sections ("Limits" stays the limitations
  section) and Hugging Face-style YAML front matter (`license`,
  `library_name`, `tags`); the release does not require them, and its notes
  leave the front matter out. In `copier.yml`, the `data-ml` choice now reads
  "A model trained here (ML)" instead of "Data or ML"; the key is
  unchanged, so no answers file changes.
  **What an existing `data-ml` project gets** from `copier update`: the new
  release check and release notes in `release.yml`, and the new `train.py`,
  `MODEL_CARD.md`, `tests/test_train.py` and release how-to. A project that
  never edited them takes them without hands. One that edited
  `MODEL_CARD.md` or `train.py`, which are its own, may meet conflicts in
  those files; keeping its own version keeps releasing, since the release
  requires neither the hash nor the new sections.

- **A new `web` project can start with its own user model** (#332). A new
  question, `custom_user_model`, asked for `web` only. Answered yes, the
  project gets an `accounts` app with `User(AbstractUser)`, its first
  migration and the admin registration, `AUTH_USER_MODEL = "accounts.User"`
  in the settings, and no file that imports
  `django.contrib.auth.models.User`: a field added to users later is an
  ordinary migration. Django's documentation says to set a custom user model
  before the first `migrate`, and that changing it afterwards is done by
  hand.
  **An existing `web` project does nothing.** The default is no: a project
  made before the question has no answer recorded, takes the default at its
  next `copier update`, and its settings, migrations, `notes/` and tests are
  what 1.50.4 rendered, byte for byte, so `copier update` needs no hands.
  Do not answer yes on a project that has run `migrate`: its database holds
  `auth_user`, and moving it is by hand (Django, "Changing to a custom user
  model mid-project").
  A new project made with `/plinth:new-project` gets the model once
  coolbress/plinth passes the answer, with its pin raise to the release that
  carries this. Until then, a new `web` project starts with `auth.User` as
  before; so does a render by hand that presses Enter, and a project moved
  to `web` from another archetype by an update that does not pass
  `custom_user_model=true`.

- **`AGENTS.md` says how tests are written, in two lines** (#336). Both
  hosts: pure functions, parsers and serializers get property-based tests
  with Hypothesis, which joins the `dev` group in `pyproject.toml` the first
  time one is written and is not a default dependency; and tests never call
  a paid outside service (an AI model's API, a paid data source, a messaging
  platform): they use a fake, and CI needs no key for it. No check enforces
  either. `.claude/permissions.md` gains a `uv add` row: adding Hypothesis
  asks, so the person sees the package before `pyproject.toml` and `uv.lock`
  change. An existing project gets the two lines through
  `/plinth:template-update`, with no hands unless it edited the lines around
  them. `AGENTS.md` changes, so plinth's pin raise to this release owes an
  eval suite run.

### Changed

- **`plinth_sha`'s default is 9d0feb7 (plinth v2.44.0).** A project created
  at this release calls plinth v2.44.0's reusable workflows.

- **New projects test Python 3.14 in place of 3.13** (#333). CI tests the
  project's own version from `.python-version` (3.12) and, as the extra
  version, 3.14 where it tested 3.13: `extra-python-versions: "3.14"` in
  `.github/workflows/ci.yml` and in GitLab's `.gitlab-ci.yml`. Replaced, not
  added: each extra version runs the whole suite again inside the one
  `ci / test` job and its time limit, and a project whose suite ran twice was
  cancelled at that limit (coolbress/nexusbt#381). The check keeps its name,
  `ci / test`. The comment above the value and a new section of
  `docs/how-to/keep-this-project-current.md`, "The Python versions CI
  tests", write the policy down: CI tests the lowest supported version and
  one newer version that takes bug fixes, moved forward in a template release
  once the dependencies the template ships install on the next one; raising
  the lowest version is a separate, MAJOR change, since the container base
  images move with it.
  An existing project gets it through `/plinth:template-update` (on GitLab,
  the `copier update` line `/plinth:floor-check` prints), with no hands unless
  the project edited that line or the comment above it, where the update
  meets a conflict on it. A project whose code uses something Python 3.14
  removed then fails `ci / test` on that update's pull request.

## [1.50.4] - 2026-11-24

**A `web` project's note example refuses a blank note and says why, and a GitLab project's `AGENTS.md` says where the next work is.** A note of only spaces was dropped without a word; both views now re-render the page with the message next to the field and keep what was typed (#327, part of #326). On GitLab, `AGENTS.md` sent the agent to `/plinth:guide`, which reads GitHub only; the GitLab render now names the project's issues and merge requests, read with `glab` (#328, part of coolbress/plinth#1061). The GitHub render of `AGENTS.md` and `.claude/` are unchanged byte for byte; plinth's eval suite renders with the defaults (GitHub), so plinth's pin raise to this release owes no eval suite run. `copier update` needs no hands unless a project edited those lines. No job, check, question or action changes, so the Actions allowlist is unchanged. `plinth_sha`'s default moves from d374071 (v2.42.0) to 8452dd9 (v2.43.0), plinth's latest release, which this repository's own workflows call since #329; `plinth_gitlab_integrity`'s default is the same at both commits.

### Changed

- **`plinth_sha`'s default is 8452dd9 (plinth v2.43.0).** A project created
  at this release calls plinth v2.43.0's reusable workflows.
- **A GitLab project's `AGENTS.md` says where the next work is** (#328).
  Asked what to do next, the agent reads the open issues with
  `glab issue list` and the open merge requests with `glab mr list`, and
  names the next one; right after creation, the first merge request is on
  the project's Merge requests page. `/plinth:guide` is named as GitHub's
  only. The GitHub render is unchanged.

### Fixed

- **A blank note is refused, saying why** (#327). In a `web` render,
  `notes/views.py` re-renders the list or the note's page (status 200) with
  "Write the note first: a note of only spaces is not saved." and what was
  typed; nothing is created, and an edit leaves the stored note as it was.
  The field carries `aria-invalid` and `aria-describedby` naming the
  message. Two cases in the rendered `tests/test_pages.py` hold it.

## [1.50.3] - 2026-11-23

**New projects call plinth v2.42.0.** `plinth_sha`'s default moves from 15ae0a9 (v2.41.0) to d374071 (v2.42.0), plinth's latest release, which this repository's own workflows call since #321. No rendered file changes for an instance: `copier update` needs no hands, `AGENTS.md` and `.claude/` are unchanged (so plinth's pin raise to this release owes no eval suite run), and no job, check or action changes, so the Actions allowlist is unchanged. A 46-character limit on the repository name was merged and reverted before this release (#320, #323): `copier update` validates a recorded name again, so the limit would have refused the update of an instance named longer, and it moves to plinth's `/plinth:new-project` instead (#318).

### Changed

- **`plinth_sha`'s default is d374071 (plinth v2.42.0).** A project created
  at this release calls plinth v2.42.0's reusable workflows.

## [1.50.2] - 2026-11-23

**A project whose package name is longer than 11 characters starts with `ci / lint` green.** The `cli` entry point's `--version` line carried the name twice and went past ruff's 100 characters, so such a project's first commit and first pull request were red (#315); three more lines did the same for longer names. Names up to 46 characters now pass `ruff check` and `ruff format --check` in every archetype; from 47, #318 is open. `AGENTS.md` and `.claude/` are unchanged, so plinth's pin raise to this release owes no eval suite run. No job, check, question or action changes, so the Actions allowlist is unchanged. `copier update` needs no hands unless the project edited those lines. `plinth_sha`'s default moves to 15ae0a9 (v2.41.0), plinth's latest release, which this repository's own workflows now call (#317).

### Fixed

- **A package name longer than 11 characters renders lines ruff passes**
  (#315). `src/<package>/__main__.py` (`cli`) names the package once, alone on
  its line in an exploded `ArgumentParser(...)` call, and `--version` reads
  `version(parser.prog)`; `tests/test_entry_point.py` (`cli`, `backend`,
  `data-ml`) names it once in a `PACKAGE` constant; `manage.py` (`web`) and
  `tests/test_train.py` (`data-ml`) no longer put it inside a longer line. A
  render test holds a 37-character name in every archetype. Names of 47
  characters or more still fail in other files (#318).

## [1.50.1] - 2026-11-22

**A sandboxed Claude Code session queues in `scripts/heavy.sh` with the unsandboxed ones.** It was told to run unqueued, because `ps` sees no process inside the sandbox; the queue now lives where both write and holds each ticket by a `perl` `flock` lock (#311). With no `perl` or nowhere to write, the command does not run and `heavy.sh` exits 75. `AGENTS.md` changed (its line on `heavy.sh`), so plinth's pin raise to this release owes an eval suite run. No job, check, question or action changes, so the Actions allowlist is unchanged. `copier update` needs no hands unless the project edited `scripts/heavy.sh`. `plinth_sha`'s default stays 7b773c2 (v2.40.1), plinth's latest release.

### Fixed

- **A sandboxed Claude Code session queues in `scripts/heavy.sh` with the
  unsandboxed ones instead of being told to run unqueued** (#311). In a
  sandboxed session `ps` sees no process, its own included, so `heavy.sh`
  exited 2 and told the agent to run the command without it; and its
  `TMPDIR`, `/tmp/claude-<uid>`, differs from an unsandboxed session's, so
  the two kept the separate queues 1.50.0 describes. The queue now lives in
  `/tmp/claude-<uid>` when Claude Code made it, which both sides write, else
  in `TMPDIR` as before (`PLINTH_HEAVY_DIR` names another place). A ticket
  no longer holds a pid read with `ps` or comes from `ln`: it is live while
  its waiter, and then its command, holds a lock on it through `perl`'s
  `flock`, which the kernel drops when that process dies, `kill -9`
  included. A ticket's name carries its number, pid and arrival time, so a
  scan that read a dead ticket cannot remove a live one that took the same
  number since. Where there is no `perl` or no place to write, the command
  does not run and `heavy.sh` exits 75 with its "did not run" line. An
  older `heavy.sh` and this one still count each other's running commands
  where `ps` works. `AGENTS.md` changed (its line on `heavy.sh`), so
  plinth's pin raise owes an eval suite run.

## [1.50.0] - 2026-11-22

**`scripts/heavy.sh` serves waiters in arrival order and says where each one is in the queue.** A waiter takes a numbered ticket, the oldest `PLINTH_HEAVY_SLOTS` live tickets run, and a waiter prints its place once a minute and exits 75 at once when the commands it saw end say its wait would pass `PLINTH_HEAVY_WAIT` (#308). The queue is per `TMPDIR`: a sandboxed session does not share it with an unsandboxed one, and #311 has what that leaves. `AGENTS.md` changed (its line on `heavy.sh`), so plinth's pin raise to this release owes an eval suite run. No job, check, question or action changes, so the Actions allowlist is unchanged. `copier update` needs no hands unless the project edited `scripts/heavy.sh`. `plinth_sha`'s default stays 7b773c2 (v2.40.1), plinth's latest release.

### Changed

- **`scripts/heavy.sh` serves waiters in the order they arrived and says
  where each one is in the queue** (#308). It polled at random, so a waiter
  of a second had the same chance at the next free slot as one of nineteen
  minutes, and the older could reach the 20-minute exit 75 while the newer
  ran. Each waiter now takes a numbered ticket holding its pid, made with
  `ln` so that a waiter killed with `kill -9` leaves no lock behind; the
  oldest `PLINTH_HEAVY_SLOTS` live tickets run, and a ticket whose pid is
  gone is dropped. Once a minute a waiter prints how many wait ahead of it
  and what runs for how long (`2 ahead, 1 running (pid 4242 for 41 min)`).
  A waiter that watched a command end remembers how long it ran, and when
  even the shortest of the last five puts its wait past `PLINTH_HEAVY_WAIT`
  it exits 75 at once with its "did not run" line instead of waiting the
  limit out; a command that ended with nobody waiting leaves no time, and
  with nothing remembered it waits to the limit as before. Its header and `AGENTS.md`'s line
  now say the queue is per `TMPDIR`: a sandboxed session can see another
  `TMPDIR` from an unsandboxed one on the same machine and then shares no
  queue with it. A project not yet updated still counts the updated ones'
  running commands, and they count its. An existing project gets it through
  `/plinth:template-update`; one that edited `scripts/heavy.sh` or the
  block's `pytest` line resolves it by hand. `AGENTS.md` changed, so
  plinth's pin raise owes an eval suite run.

## [1.49.1] - 2026-11-22

**A `Proprietary` `cli` or `library` releases to GitHub only, and a new project starts at plinth v2.40.1.** Its release workflow has no PyPI job, and its README and how-to say where a release's files go and how to install them (#304). `plinth_sha`'s default moves to v2.40.1 (`7b773c2`), the commit this repository's workflows call since #306; `plinth_gitlab_integrity` stays the same, since `gitlab/python-ci.yml` is unchanged from v2.39.0. `AGENTS.md`, `.claude/` and `CONTRIBUTING.md` are unchanged, so plinth's pin raise to this release owes no eval suite run. A Proprietary project's rendered workflow uses fewer actions than before, so the Actions allowlist needs nothing new. `copier update` needs no hands, except for a Proprietary project that edited its release workflow, README release section or the how-to; an existing project keeps its own plinth pin (#22).

### Fixed

- **A `Proprietary` `cli` or `library` releases to GitHub only, and its
  README and how-to say so instead of walking through PyPI** (#304). Since
  1.48.0 such a project carries the `Private :: Do Not Upload` classifier,
  which PyPI refuses, while its release workflow, README and
  `docs/how-to/publish-a-release.md` still described a PyPI release: a
  person who followed them set up PyPI, pushed a tag and watched the
  publish fail. For `license: Proprietary`, `release.yml` now has no
  `publish` job, no `pypi` environment and no identity token; the tag still
  checks, builds and installs the package, and the GitHub Release carries
  the wheel, the sdist and the SBOM as before. The README's "Releasing" and
  the how-to say where the files go and how to install a wheel from a
  release (`gh release download`, then `uv tool install` for a `cli`,
  `uv add` for a `library`). Other licenses, and `backend`, `data-ml` and
  `web`, render as before. An existing Proprietary `cli` or `library` gets
  the three files through `/plinth:template-update`, with no hands unless
  it edited them; a `pypi` environment made by following the old steps is
  no longer used and can be deleted under **Settings** > **Environments**.
  No file a new project's agent reads changed (`AGENTS.md`, `.claude/` and
  `CONTRIBUTING.md` are untouched), so plinth's pin raise to this release
  owes no eval suite run. A Proprietary project's rendered workflow uses
  fewer actions than before, so the Actions allowlist needs nothing new.

## [1.49.0] - 2026-11-22

**A new project starts at plinth v2.39.0, and the `archetype` question says what each choice produces.** `plinth_sha`'s default moves to v2.39.0 (`e9b2095`) and `plinth_gitlab_integrity` to its checksum, the commit this repository's workflows call since #302. The `archetype` help has one line per choice, and data work with no model trained is `cli` (#300). No file a project renders changes except through the new pin: `AGENTS.md`, `.claude/` and `CONTRIBUTING.md` are unchanged, so plinth's pin raise to this release owes no eval suite run, and the rendered workflows are unchanged, so the Actions allowlist is too. `copier update` needs no hands; an existing project keeps its own plinth pin (#22).

### Changed

- **The `archetype` question says what each choice produces, and that data
  work with no model trained is `cli`** (#300). On 2026-11-20 a project that
  collects open market data on a schedule and trains nothing was made as
  `data-ml`, because the help named what the conditional files depend on
  and "Data or ML" read as "works with data"; it got a training example, a
  model card and a release workflow that fails a `v*` tag. The help now has
  one line per choice, and `cli`'s says it also fits a scheduled tool on the
  owner's machine and releases only when a tag is pushed. Only the
  question's text changed, and this repository's README with it: no file a
  project renders changes, the choices and their values are the same, and
  `copier update` needs no hands. plinth's `/plinth:new-project` asks the
  question in its own words, and says the same since coolbress/plinth#1003.

## [1.48.0] - 2026-11-21

**A new project starts at plinth v2.38.0, not v2.32.0, and its agent gets the rules several real projects were missing.** `plinth_sha`'s default moves to v2.38.0 (`a174ec0`) and `plinth_gitlab_integrity` to its checksum, so a project made from this release calls plinth's latest release instead of one five releases behind (#288). `AGENTS.md` changes: run the touched tests while working and the whole block once through the new `scripts/heavy.sh`, a machine-wide queue for the full suite (#284); read plinth's latest release before saying plinth lacks something (#279); the records' language, with a skeleton per record kind (#290); and when several pull requests wait, one session merges them one at a time (#293). `license` gains `Proprietary` (#289), and `CONTRIBUTING.md` lands a big change as pull requests one after another, not as a stack (#282). `AGENTS.md`, `.claude/` and `CONTRIBUTING.md` changed, so plinth's pin raise to this release owes an eval suite run. The rendered workflows change only in a comment, so the Actions allowlist is unchanged. `copier update` needs no hands, except where a project edited the lines named below; an existing project keeps its own plinth pin (#22).

### Added

- **The sessions on one machine share its slots for the whole test suite,
  and while working each runs only the tests of what changed** (#284). On
  2026-11-20 one laptop with 8 GB and 8 cores held 20 Claude Code sessions,
  and eleven full suites ran at once: load average 33, swap 6.9 of 7.2 GB, a
  7-minute run taking 52. No session broke a rule; each was told to run the
  whole block. `AGENTS.md` (both hosts) and the `verify` skill now say:
  while changing code, run the tests of what changed (`uv run pytest
  tests/test_<module>.py`, or `-k`); the whole block once, before the pull
  or merge request, with CI as the gate; a check not run is named under
  "Not verified". A new `scripts/heavy.sh <command…>`, in every archetype,
  runs its command when one of the machine's slots is free and waits
  otherwise, printing once a minute how many run and their pids. The slots
  are the machine's, shared by every project made with plinth: a directory
  under `${TMPDIR:-/tmp}` with one entry per running command, and a dead
  pid's entry is taken back. `PLINTH_HEAVY_SLOTS` sets how many run at once
  (default 2; 1 on a small machine) and `PLINTH_HEAVY_WAIT` how many
  minutes to wait (default 20); then the command does not run, the script
  exits 75 with a line saying so, and the check is reported as not
  verified. `AGENTS.md`'s block runs `scripts/heavy.sh uv run pytest`, and
  `.claude/settings.json` allows exactly that prefix; CI is unchanged. An
  existing project gets all of it through `/plinth:template-update`; a
  project that edited the block's `pytest` line or `verify`'s step 2
  resolves that line by hand. `AGENTS.md` changed, so plinth's pin raise
  owes an eval suite run.
- **A session reads plinth's latest release before it says plinth lacks
  something or asks plinth for it** (#279). A real project called plinth at
  a commit 28 behind the latest release; a session read `python-ci.yml` at
  that pin, found no input for `ci / test`'s time limit and asked plinth for
  one, though `test-timeout-minutes` had been released since plinth v2.34.0,
  and raising the pin was the whole fix. `AGENTS.md` (both hosts) says so in
  one sentence on the update line, which keeps the file at 55 lines.
  `docs/how-to/keep-this-project-current.md` gains a last section, "Before
  saying plinth lacks something": the latest release's notes are plinth's
  `CHANGELOG.md` on `main` or its releases page, not its code on `main`; the
  pinned version is the commit in the `coolbress/plinth` `uses:` line (on
  GitLab, the include's `remote:` line) looked up with `git ls-remote --tags`;
  a feature found in a release section (not `[Unreleased]`) means raising
  the pin, which on GitHub moves `ci.yml` and `label.yml` together (and
  `third-party.yml` where it exists), by Dependabot's pull request or by
  hand to the release's commit, and on GitLab the `remote:` and
  `integrity:` lines. An existing project gets both through
  `/plinth:template-update`; a project that edited `AGENTS.md`'s update line
  resolves that line by hand. `AGENTS.md` changed, so plinth's pin raise owes
  an eval suite run.
- **`AGENTS.md` states the records' language, and each record kind has a
  skeleton where a wayfinding session reads** (#290). In a project rendered
  at v1.46.1 a session wrote a `wayfinder:map` and 31 child records in the
  person's language, none with a record's sections and with the kind word
  translated in their titles. `AGENTS.md` (both hosts): issues, pull or
  merge requests, commits, code and documents (research notes under `docs/`
  included) are written in English unless that line names another language
  for the project; the person's language is for answering them, and before
  proposing another language the agent names the convention and asks. The
  file stays at 55 lines. `docs/agents/issue-tracker.md` (both hosts): the
  kinds table names each record kind's sections (the map takes the
  wayfinder skill's own five, and its labels name `wayfinder:prototype`); a new last section, "Record skeletons",
  gives a fenced block per kind (map, research, grilling, prototype) with
  its create command, English title prefix (`Map:`, `Research:`,
  `Decision:`, `Prototype:`), labels and every section, ready for
  `--body-file` (`--description-file` on GitLab); the title convention names
  the prefixes; "Wayfinding operations" says a child is created from its
  skeleton, that the skill's `## Question`-only body, resolution comment and
  `wayfinder:`-only labels give way to this page, and that records already
  written another way are edited in place, never closed and re-created. An
  existing project gets both through `/plinth:template-update`; a project
  that edited those lines resolves them by hand. `AGENTS.md` changed, so
  plinth's pin raise owes an eval suite run.
- **When several pull requests (merge requests) wait, one session merges
  them one at a time** (#293). `main` requires a branch to be up to date and
  `ci / test` takes about 11 minutes, so every merge leaves every other open
  pull request behind. On 2026-11-20 a real project merged 23 pull requests
  with up to nine sessions; one was brought up to date three times in an
  hour and lost each time, until merging one at a time ended it. `AGENTS.md`
  (both hosts), on its existing merge line, so the file keeps its line
  count: only the session the person names, or the person, merges them, one
  at a time; that session does not edit a description while it waits; a
  session not told to merge does not bring its own pull request up to date.
  `CONTRIBUTING.md` step 7 gives the sequence (read the next one's head
  and whether it is behind: `mergeStateStatus` is `BEHIND`, or on GitLab
  `diverged_commits_count` is above 0; only then bring that one up to date
  with `gh pr update-branch <n>`, or `glab mr rebase <n>`, and read its
  head again until it differs from the one before, since the update can
  finish after the command returns; a current one keeps its head, since
  updating it moves nothing; wait for its checks, merge with
  `--match-head-commit`, or `--sha`, on that head, then the next), why (about N(N-1)/2 CI runs
  instead of N), and why the description is left alone: on GitHub `ci.yml`
  runs on `pull_request: edited`, so an edit restarts the whole workflow and
  cancels the run in progress; on GitLab no pipeline starts on an edit, so
  the edit merges unchecked. `.claude/permissions.md` (GitHub) lists
  `gh pr update-branch` as asking on purpose. The up-to-date requirement
  stays. An existing project gets all of it through
  `/plinth:template-update`; a project that edited those lines resolves them
  by hand. `AGENTS.md` changed, so plinth's pin raise owes an eval suite run.
- **`license` offers `Proprietary`, for a project nobody else may use**
  (#289). `MIT` and `Apache-2.0` both grant everyone the right to use, copy
  and change the code, and were the only choices: a private project made on
  2026-11-20 was told to render MIT and then rewrite three files by hand.
  `Proprietary` renders, on both hosts and in every archetype, a `LICENSE`
  that is a short all-rights-reserved notice naming the owner (or "the
  <project> authors") with the year, and no grant; `pyproject.toml` with
  `license = "LicenseRef-Proprietary"` (PEP 639's form for a license with no
  SPDX identifier), `license-files = ["LICENSE"]` kept, and the
  `Private :: Do Not Upload` classifier, which PyPI refuses, so the package
  is never uploaded by mistake; and a `## License` section in the README
  saying the code is not licensed for use by others. `MIT` stays the
  default, and `MIT` and `Apache-2.0` render exactly as before. An existing
  project keeps its answer; to move one to `Proprietary`, run
  `copier update --data license=Proprietary`, then review `LICENSE`, `pyproject.toml` and
  `README.md` before merging: the update rewrites all three.

### Changed

- **`CONTRIBUTING.md` says to land a big change as pull requests (merge
  requests) one after another, not as a stack** (#282). Each piece is
  branched from `main` after the one before it is merged. Under the
  template's squash merges a stack costs more: the lower one lands as one
  new commit, so the upper one needs `main` merged in (on GitLab,
  `glab mr rebase`), and when the lower one changed after the upper one
  branched, a local merge of `origin/main` to resolve the conflict, since
  the force push a local rebase would need is denied. This
  repository's stack of four for #266 conflicted twice that way, and a real
  project that switched to sequential pieces has split every large ticket
  since without a conflict. `ci.yml`'s comment on the `pull_request` trigger
  no longer says the diff-size limit pushes towards stacking; the trigger
  still has no `branches:` filter. An existing project gets the two changed
  passages through `/plinth:template-update`; a project that edited either
  keeps its own on conflict.
- **A release raises its plinth pin to plinth's latest release first** (#288).
  A new project calls plinth at `plinth_sha`'s default, and that default
  followed only this repository's own workflow pins, which nothing had
  raised since v1.45.0: v1.45.0 to v1.47.0 started every new project at
  plinth v2.32.0 while plinth reached v2.38.0, and a project made on
  2026-11-20 was told on its first day that its pin was 28 commits behind.
  `CONTRIBUTING.md`'s "Cut a release" now raises the three `coolbress/plinth`
  workflow pins to the latest release before the release section, then
  `plinth_sha` to that commit; a new test stops a release whose default is
  behind the latest `coolbress/plinth` release tag, naming both, and fails
  when the tags cannot be read. Both release checks now take their window
  from the event, without the network: the release pull request's title
  `docs(changelog): the X.Y.Z section`, or on `main` its squash commit's
  subject. Before, the older check read this repository's tags over the
  network on any pull request whose pins differed; now no pull request
  outside a release reads a tag, so none goes red on a network blip. This
  repository only: an instance receives nothing from this entry, and an
  existing project keeps its own pin on `copier update` (#22).

## [1.47.0] - 2026-11-20

**A new `backend`, `data-ml` or `web` project's image no longer fails its scan on a Debian fix the official Python image has not picked up yet.** The run stage now applies Debian's published updates at build, so `zlib1g`'s CVE-2026-85091, on which every new project's `image` job would fail from 2026-11-22, is fixed in the image though no rebuilt `python:3.12-slim` exists; building the image now needs network access to Debian's mirrors. `docs/agents/issue-tracker.md` gains the table of where each record goes, and this repository gains a weekly watch and Dependabot for the base images, so the next such failure is seen a week ahead. `AGENTS.md`, `CLAUDE.md` and `.claude/` are unchanged, and so are the rendered workflows and the questions, so the Actions allowlist is unchanged. `copier update` needs no hands, except where a project edited the lines named below. `plinth_sha`'s default stays 8fd5052 (v2.32.0).

### Added

- **`docs/agents/issue-tracker.md` says in one place where each kind of
  record goes, so the map does not become the log** (#269). A real
  project's map took a dated line for every merge, decision and note; after
  18 days its `## Decisions` held 109 lines, past GitHub's 65,536-character
  limit for an issue body, and a refused proposal was made again by a session
  that could not find the refusal. On both hosts, next to the map's section,
  a table of eight rows names where each record is (the pull or merge
  request, an issue's `## Outcome` or `## Decisions`, a record issue, an
  ADR, the spec, and for what is still to do the open issue a closed
  ticket's Outcome links or a map note for a ticket not cut yet). Four
  sentences go with it: a document states the rule and the issue says
  whether it is done; a merge is noted nowhere else; the map holds only what
  is still in force, a note leaving it when its ticket is cut; and a pointer
  names an issue and its section or rule, never a dated line of the map.
  The same project's audit of 259 issues and 341 pull requests found 57
  pointers to a dated map line dead after the map was tidied, 83 of 85
  status rows in a requirements table stale, and 8 closed issues that said
  "later" with no open follow-up. The rows restate `AGENTS.md`,
  `CONTRIBUTING.md` and this page side by side. The wayfinding steps'
  Resolve no longer adds a map line for every closed child: only an answer
  that holds across tickets gets one. Beside the rule that a decision made in
  a comment moves into the body, a decision made in a pull or merge request
  description or a comment goes into the issue's `## Decisions` too, since
  the issue is where the next session looks: about 15 of the same project's
  341 pull requests held an owner's answer only in the description.
  An existing project gets it through `/plinth:template-update`; a map that
  already holds a log is left as it is.

### Changed

- **A weekly workflow, `Base-image watch`, says when a pinned base image is
  close to failing new projects** (#266). It renders `backend` and `web` at
  the latest release, runs each render's own `image` job with a grace of 7
  days instead of 14, and opens one issue when that fails, about a week
  before new projects would: the time a template release and plinth's pin
  raise take. The issue names each finding, the day new projects start
  failing on it, and what to raise. It runs in this repository only; a
  project's own job and its 14 days are unchanged.

- **Dependabot now raises the base-image digests in `Dockerfile`, here
  first, before new projects' `image` job fails on them** (#266). On
  2026-11-19 the run stage's `python:3.12-slim` digest, built 2026-10-28,
  still carried apt 3.0.3, 15 days after apt 3.0.4 fixed a high CVE, and
  every new `backend`, `data-ml` and `web` project failed `image` at its
  first commit: nothing in this repository raised the digest. Its weekly
  `docker` entry now raises both `FROM` digests in
  `template/Dockerfile.jinja` (digests and patches only, as in a project's
  own `dependabot.yml`). On `copier update`, a project whose Dependabot already raised the
  base-image digest may get a one-line conflict in `Dockerfile`: keep the
  newer digest.

- **The README's Railway section no longer says a trial is planned.** A
  project that chose Railway read "A trial of Railway is planned in plinth's
  #680", which stops being true once that issue closes. It now says whether
  plinth has tried Railway, and what it found, is recorded in that issue, a
  sentence that stays true whatever the issue's state.

### Fixed

- **The image's run stage applies Debian's published updates at build, so a
  new project's `image` job no longer fails on a fix the official Python
  image has not picked up yet** (#281). The `backend`, `data-ml` and `web`
  run stage's `python:3.12-slim` digest (`5e2bdb1`, built 2026-11-05) carries
  `zlib1g 1:1.3.dfsg+really1.3.1-1+b1`, fixed in Debian as `…-1+deb13u1` on
  2026-11-07 (CVE-2026-85091), and from 2026-11-22 the `image` job would fail
  every new project on it. Raising the digest does not help: no official
  image has been rebuilt since the fix, so Dependabot has none to offer. It
  was the second such failure in two days (`apt` 3.0.3 on 2026-11-19), with
  one cause: the scan counts 14 days from Debian's fix, and the official
  images are rebuilt on their own schedule. Right after its `FROM`, the run
  stage now runs `apt-get update`, `apt-get upgrade -y
  --no-install-recommends` and removes the package lists in the same `RUN`.
  The build stage is not upgraded: it is not in the shipped image. A GitLab
  project, whose `docker-image` job scans nothing, gets the same line and
  the same fixes. Two things change for a project: building the image now
  needs network access to Debian's mirrors, and two builds of one digest can
  differ in those packages, by whatever Debian published between them (a
  local build that reuses a cached layer keeps the packages it fetched
  first; `docker build --no-cache` fetches again). An existing project gets
  the line through `/plinth:template-update`; a project that edited the run
  stage right after its `FROM` may get a conflict there, where it keeps
  both. The upgrade changes only packages the base image already carries. A
  project that also installs one of those at a pinned version (`apt-get
  install name=version`) older than the upgraded one now fails its build:
  apt does not downgrade by default, and Debian's mirrors usually no longer
  serve a superseded version. Raise the pin to the version the upgrade
  installs; holding the old one would keep the vulnerability the scan
  fails on.

## [1.46.1] - 2026-11-19

**A new `backend`, `data-ml` or `web` project's image scan no longer fails on `apt` 3.0.3.** The run stage's `python:3.12-slim` digest moves from an image built 2026-10-28, whose `apt` 3.0.3 the `image` job's scan refused from 2026-11-19, to one built 2026-11-05 with `apt` 3.0.4. `AGENTS.md`, `CLAUDE.md` and `.claude/` are unchanged. No job, check, question or action changes, so the Actions allowlist is unchanged. `copier update` needs no hands, except for a project whose digest Dependabot already raised, which sees a conflict on that one line and keeps its own. `plinth_sha`'s default stays 8fd5052 (v2.32.0).

### Fixed

- The `backend`, `data-ml` and `web` image's run stage starts from `python:3.12-slim`
  at a digest built 2026-11-05 (`5e2bdb1`), not 2026-10-28 (`b18b261`). The
  old image carries `apt` and `libapt-pkg7.0` 3.0.3, whose high
  CVE-2026-109518 has had a fix (3.0.4) since 2026-11-04. From 2026-11-19,
  14 days later, the `image` job's scan failed on every new project of
  these archetypes, at its first commit. The new digest carries 3.0.4, read
  from the image's own package list. An existing project gets it through
  `/plinth:template-update`, or sooner through Dependabot's `docker` pull
  request (by hand on GitLab); a project whose digest Dependabot already
  raised sees a conflict on that one line, where it keeps its own.

## [1.46.0] - 2026-11-19

**A project name is refused or kept whole wherever it used to break, and a defect is a `bug` whoever finds it.** A name that wrote two files to one path, or that is no distribution name, is refused before a file is written. A project's own test renders whatever its name. A project named `dist`, `data`, `build`, `htmlcov` or `staticfiles` keeps its package. A refused name says why instead of failing on an unknown Jinja test. `docs/agents/issue-tracker.md` says a defect is a `bug` whoever finds it and where a ready `bug`'s acceptance criteria go, and the template reminder opens as a `task` that is `ready-for-human`. MINOR: `copier update` needs no hands, except for a project whose name never worked (`_demo` and the like, which uv refused to read, and a `dist` or `build` project whose package was never committed, if its owner edited `.gitignore` beside that line); each case is in its entry below. `AGENTS.md`, `CLAUDE.md` and `.claude/` are unchanged. No job, check or action changes, so the Actions allowlist is unchanged. `plinth_sha`'s default stays 8fd5052 (v2.32.0).

### Changed

- **A defect is a `bug`, whoever finds it, and a ready `bug` gains acceptance
  criteria below the form's fields** (coolbress/plinth#957). An agent in a real
  project wrote a defect it had reproduced as a task, and seven of that
  project's ten defects carried no `bug` label: `docs/agents/issue-tracker.md`
  said a bug *report* takes its own label and any other issue takes its kind
  from its result, which read two ways. On both hosts the kinds paragraph now
  starts by asking for the kind and the form (on GitLab, the template) before
  the body, and says a defect is a `bug` whether a person reports it or an
  agent reproduced it; the table's row reads "A defect, reported by anyone"
  and says a `bug` made `ready-for-agent` gains `## Acceptance criteria` (and
  `## Not building` when it helps) below the form's fields, in the same
  issue, where `/implement` reads them. The Bug form itself is unchanged.
- **The template reminder opens its issue as a `task` that is
  `ready-for-human`** (coolbress/plinth#957). It opened with no label, against
  the template's own rule that every issue carries a kind label. Each label is
  added after the issue is created, one at a time: a repository without one of
  them still gets the issue, and the run's log names the label it could not
  add. An open reminder that is updated keeps the labels it has. The reminder
  is GitHub only, as before. An existing project gets both
  through `/plinth:template-update`. Issues already open or closed are not
  relabelled: a closed body is the record.

### Fixed

- **A project name that would write one path twice, or that is no
  distribution name, is refused before a file is written**
  (coolbress/plinth-template#256). The project's own test is
  `tests/test_<package>.py`, beside the tests the template ships: a `web`
  project named `access`, a `data-ml` one named `train`, a `cli` one named
  `entry-point` or a `library` one named `built-wheel` wrote one path twice,
  and copier stopped with `Interactive session required`. The `archetype`
  question now refuses every pair that collides (these four, `tree-hygiene`
  under any archetype, `pages` and `passwords` under `web`, and the rest of
  the 14), naming the test and suggesting another name; the same name under
  an archetype that ships no such test is accepted, as before. Renaming the
  project's test instead would move a file in every existing project on
  update. The package name is also `pyproject.toml`'s
  distribution name, which starts and ends with a letter or digit: `_demo`
  rendered and uv refused to read the project. The name question now refuses
  a name that starts or ends with `-`, `_` or `.`.
  An existing project is unaffected by the first refusal: its pair never
  rendered, and an update of a project whose name does not collide runs as
  before (a `cli` project named `access`, tested). The second reaches a
  project already named that way: `copier update` validates the recorded
  name again and stops at it (measured with copier 9.19.1; an update with
  another copier version was not run). Such a project never ran a check:
  rendered before this change as `_demo`, `demo_`, `demo-`, `-demo` and
  `.demo`, each one's `uv sync --locked` exited 2 with uv's "Not a valid
  package or extra name" (uv 0.9.27). It needs a new name before it can
  update. New names are refused at the question,
  earlier than the render. coolbress/plinth's GitHub door now renders
  before it creates the remote repository (coolbress/plinth#964), so a
  refused name creates nothing there either.
- **A project's own test renders whatever its name**
  (coolbress/plinth-template#258). A `cli` project named `access` rendered
  without `tests/test_access.py`: the `_exclude` line that leaves out the
  `web` archetype's shipped test matched the rendered path, so it left out
  the project's own test too, and nothing said so. The same held for 21
  pairs in all: `access`, `pages` and `passwords` outside `web`, `train`
  outside `data-ml`, `entry-point` under `library` and `web`, and
  `built-wheel` under `backend`, `data-ml` and `web`. The six shipped tests
  now have source names that render empty outside the archetypes that ship
  them, as the release workflows do, and their `_exclude` lines are gone.
  Every archetype's render is otherwise byte for byte what it was (the five
  archetypes under `probe` and the six names, compared with the previous
  `main`).
  For those six names only, `copier.yml` lists the project's own
  test in `_skip_if_exists`. On `copier update`, such a project gets the
  missing test, which imports the package and checks `greet`, with no
  questions; one whose owner already wrote a file at that path keeps it as
  written, with no conflict markers; a new render writes the test as
  before. `copier update` needs no hands. The cost is theirs alone: a later
  template change to their own test reaches new renders, not them, and
  `copier recopy` keeps their file too. Every other project's own test
  still follows the template, so a change to the code and its test arrive
  together. Tested in `tests/`, with copier 9.19.1, for a `cli` project
  named `access` with and without a hand-written test and a `cli` project
  named `probe` receiving a later change to its test; another copier
  version was not run.
- **A name no Python package can come from is refused with its reason**
  (coolbress/plinth-template#262). The name question chose its message
  with `is match`, a test copier's Jinja does not have, so a name such as
  `9lives` or `my+app` was refused with copier's
  `No test named 'match' found` instead of saying why. It now says the name
  starts with a digit, or holds a character an identifier cannot. Nothing
  was written before, and nothing is now. No other test or filter in
  `copier.yml` is missing from copier's Jinja; a test now parses every
  string there and fails on a name copier does not provide.
- **A project named `dist`, `data`, `build`, `htmlcov` or `staticfiles`
  keeps its package** (coolbress/plinth-template#260). `_exclude` and
  `.gitignore` match a bare name at any depth. A project named `dist`
  under any archetype, or `data` under any but `data-ml`, rendered with an
  empty `src/`: the entries that leave out the root `dist/` and `data/`
  matched `src/dist/` and `src/data/` too. Past the render, the project's
  own `.gitignore` ignored `src/dist/`, `src/build/`, `src/htmlcov/` and
  `src/staticfiles/`, so the package was never committed, and hatchling,
  which follows `.gitignore`, built a wheel without it. Nothing warned.
  Every `_exclude` entry that names a root path now starts with `/`, but
  `.venv`, left at any depth with the caches; no package can take its
  name. In
  `.gitignore`, now rendered from `.gitignore.jinja`, the line that names a
  package's folder is anchored for that package only: `/dist/`, `/build/`
  or `/htmlcov/`, or `src/*/staticfiles/` (Django collects into the
  package). The anchoring is for these names only because changing every
  project's line gave `copier update` a conflict wherever an owner had
  edited that line or the one beside it. No other line can match a package
  folder: each needs a `.` or a leading `_`, which the name question
  refuses; 22 names nearest those lines rendered and committed whole.
  Under any other name, every archetype renders byte for byte what it did
  (five archetypes, on both hosts but `web` on GitHub only, three sets of
  community-file answers, under `probe` and `my-app`: 54 trees rendered
  from the previous `main` and from this change, compared whole; only
  `_commit` in `.copier-answers.yml` differs).
  On `copier update`, a project under any other name changes nothing but
  `_commit`, and its `.gitignore` cannot conflict: the template's file is
  the same before and after. Measured with copier 9.19.1 and 9.18.2 on a
  `web` project, and with 9.19.1 on a `cli` one, after nine edits to
  `.gitignore` next to, on and away from those lines (a line added after
  `dist/`, `staticfiles/` or `*.egg-info/`, before `htmlcov/` or
  `__pycache__/`; the `dist/` line changed; `htmlcov/` removed; lines
  appended): each `.gitignore` was left as the owner wrote it.
  A project named `dist`, `data` or `build` gets its package,
  `src/<package>/`, added, which its owner commits with the update; `dist`
  and `build` also get their `.gitignore` line anchored. That line can
  conflict: a `dist` project whose owner changed `dist/` or added a line
  right after it got one conflict block in `.gitignore` (the other seven
  edits merged, copier 9.19.1), and `src/dist/` stays ignored until the
  block is resolved to `/dist/`. Measured with copier 9.19.1 and 9.18.2
  for `cli` projects named `dist`, `data` and `build`; a project named
  `htmlcov` or `staticfiles` was rendered, not updated.

## [1.45.1] - 2026-11-18

**The undo how-to says how to fill the revert's description, which review it takes, and how to see `main` back.** Followed once on a real project, the how-to's first path let a revert land on `main` without the description's fields; it now says to fill them from the form that applies before merging, which review a revert takes, how to watch the checks and read `not yet confirmed`, where step 7's `<sha>` comes from, and, in a new section 3, to reopen an issue the reverted change closed and check `main` is back. `AGENTS.md`, `CLAUDE.md` and `.claude/` are unchanged. No job, check, question or action changes, so the Actions allowlist is unchanged and `copier update` needs no hands. `plinth_sha`'s default stays 8fd5052 (v2.32.0).

### Fixed

- **`docs/how-to/undo-a-merged-change.md` says how the revert's description
  is filled, which review it takes, and how to see `main` back**
  (coolbress/plinth-template#253). Followed once on a real project, the
  revert opened by `gh pr revert` landed on `main` with the one line GitHub
  writes as its squash commit. Section 1 now says to keep the title the host
  writes and why the revert made by hand is titled `revert:` instead; that a
  revert takes the default review in `AGENTS.md`, run before the
  description, or `Review: none (<reason>)` when it cannot wait; and to fill
  the description from the project's form before merging (on GitHub with
  `gh pr edit <n> --body-file <file>` or the page's edit; on GitLab on the
  page, then a new pipeline, since GitLab runs none for an edit). Section 2
  says how to see the checks finish, that a `not yet confirmed` line names a
  missing field, and that step 7's `<sha>` is the revert's head commit. A new section 3
  says to reopen an issue the reverted change closed and correct its
  Outcome, and gives the `git diff` that prints nothing when `main` is back.
  `AGENTS.md`, `CLAUDE.md` and `.claude/` are unchanged. An existing project
  gets it through `/plinth:template-update`.

## [1.45.0] - 2026-11-18

**A project's how-to says what to do when a dependency pull request stays red, and a new project calls plinth v2.32.0.** `docs/how-to/keep-this-project-current.md` gains a section for a Dependabot pull request that stays red: read why, take the one package out of its group, and know that `@dependabot ignore` is a lasting pin; `.github/dependabot.yml` is the project's to change, and its cooldown comment says the wait holds only the packages a pull request names. `CONTRIBUTING.md` shows the description with its `What I checked myself` section and `Review:` line. `plinth_sha`'s default rises from cecffe1 (v2.28.0) to 8fd5052 (v2.32.0), the commit this repository's own workflows call, with `plinth_gitlab_integrity` for that commit; an existing project keeps the pin it has. No job, check, question or action changes, so the Actions allowlist is unchanged and `copier update` needs no hands.

### Changed

- `plinth_sha`'s default is 8fd50527f4c04c1a30f3d0f65f958b0f5a1a2695
  (plinth v2.32.0), and `plinth_gitlab_integrity`'s default is that
  commit's `gitlab/python-ci.yml` checksum. A new project's CI calls
  v2.32.0 from its first commit, where it called v2.28.0 and waited for its
  own Dependabot. An update passes the project's own pin and keeps it.

- **`docs/how-to/keep-this-project-current.md` says what to do when a
  dependency pull request stays red** (coolbress/plinth#949). On GitHub a
  section after the three steps says to read why first; when one package in
  a group is the cause, take it out with the group's `exclude-patterns` (or
  regenerate on its branch, which Dependabot then stops rebasing) and merge
  the rest; and that `@dependabot ignore <name>` is a lasting pin until
  `@dependabot unignore <name>`, not a way past one red run. It says
  `.github/dependabot.yml`'s groups and cooldown are the project's to change:
  floor-check checks only that the file exists, and a template update keeps
  the project's lines unless the template changed the same ones.
- **`.github/dependabot.yml`'s cooldown comment says what the wait holds.**
  GitHub's default three days (`DEFAULT_COOLDOWN_DAYS` in dependabot-core,
  every ecosystem) hold the release of each package a pull request names; a
  package `uv lock --upgrade-package` moves along with them has no age limit,
  read in dependabot-core's source, not run. The comment said only "a
  three-day wait is GitHub's default". No job, check, question or action
  changes. An existing project gets both through `/plinth:template-update`.

### Fixed

- `CONTRIBUTING.md`'s step 5 shows the pull request description with the
  `## What I checked myself` section and the `Review:` line that the
  project's own form carries and `ci / pr-title` reads; the shape it showed
  had neither. An existing project gets it through `/plinth:template-update`.
- This repository's README says `release.yml` is rendered on GitHub only; a
  GitLab project gets none.

## [1.44.2] - 2026-11-16

**The deny list refuses the force-push spellings an agent writes, and `AGENTS.md` says what it cannot stop.** `.claude/settings.json` now also refuses `--force`, `--force-with-lease` and `--force-if-includes` anywhere after `git push`, `-f` after other arguments, a `+` refspec, and the same with options between `git` and `push`; `AGENTS.md` no longer says the permission prompt stops a spelling no rule matches (in auto mode a classifier decides), names the forms the rules cannot stop, and says a pull request's branch is updated by merging the base in, never by a force push. No job, check, question or action changes, so the Actions allowlist is unchanged and `copier update` needs no hands. `plinth_sha`'s default stays cecffe1 (v2.28.0).

### Fixed

- **The deny list refuses the force-push spellings an agent writes**
  (coolbress/plinth#942). `Bash(git push --force:*)` and
  `Bash(git push -f:*)` matched only those words written first, so
  `git push --force-with-lease`, `git push origin <b> --force`,
  `git push origin +<b>` and `git -C <dir> push --force` matched no rule;
  in auto mode such a command goes to the classifier, not a prompt, and in
  a real project it let a `--force-with-lease` push to a pull request's
  branch through. `.claude/settings.json` now also denies `--force` (with
  `-with-lease` and `-if-includes`) anywhere after `git push`, `-f` after
  other arguments, a `+` refspec, and the same with options between `git`
  and `push`. The rules read text, so a commit message or a branch name
  holding such text is refused too and is reworded. A test holds a table
  of spellings against the rendered rules under Claude Code's documented
  matching. An existing project gets the rules through
  `/plinth:template-update`.
- **`AGENTS.md` no longer says the permission prompt stops a spelling no
  rule matches.** That holds only in a mode that asks; in auto mode the
  classifier decides. It names what the deny cannot stop (a path to `git`,
  `sh -c`, a git alias, combined short flags such as `-uf`), says the
  boundary is the host's protection of `main`, and says a pull request's
  branch is brought up to date by merging `origin/main` in (on GitLab by
  `glab mr rebase`), never by a rebase and a force push. The `gh auth
  status` sentence that made the same promise is corrected.
- A pull request's branch stays unprotected on GitHub: `non_fast_forward`
  on every branch would break Dependabot, which rebases its pull requests
  by force-pushing, and a person's own rebase or GitHub's "Update branch
  (rebase)". A force-pushed pull request branch never reaches `main`, and
  its earlier commits stay reachable from the pull request's timeline and
  the local reflog.

## [1.44.1] - 2026-11-16

**A TestPyPI rehearsal of a uv workspace release takes only the workspace's own packages from TestPyPI.** Before, the install check looked up every dependency on TestPyPI first and could stop on an old or unrelated copy there before the upload. The release workflow's install check, one error line and the how-to only: no job, check, question or action changes, so the Actions allowlist is unchanged and `copier update` needs no hands. `plinth_sha`'s default stays cecffe1 (v2.28.0).

### Fixed

- **A TestPyPI rehearsal of a uv workspace release takes only the
  workspace's own packages from TestPyPI** (#241): when
  `PYPI_REPOSITORY_URL` names TestPyPI, the install check in `release.yml`
  passed `--index` for TestPyPI, and uv takes each package from the first
  index that has it, so a dependency the lockfile pins (for example
  `pandas==2.x`) was looked up on TestPyPI's old or unrelated copy alone and
  the run stopped before the upload. Both a `v*` tag that needs a listed
  member and a member's own tag stopped this way; a test reproduced both
  against stub indexes. The check now takes from that index alone the
  workspace's packages the release needs directly (the root's requirements
  on listed members, or the member's requirements on the workspace's other
  packages, markers kept), and everything else from PyPI;
  `--index-strategy unsafe-best-match` is not used. A workspace package
  needed only further down the chain is looked up on PyPI in a TestPyPI
  rehearsal. The "tag is not on main" error, which also runs on a member's tag,
  says "this tag" instead of "a v* tag", in every archetype's
  `release.yml`, which share that step. An existing project gets this
  through `/plinth:template-update`.

## [1.44.0] - 2026-11-15

**A uv workspace member can be released on its own tags, and `AGENTS.md` names `/plinth:guide` for what to do next.** A `cli` or `library` that lists a member under `[tool.plinth.release] own-tags` releases it only on `<prefix>-v<version>` tags, and a `v*` tag leaves it out after checking the index has the release the root needs; without the list a `v*` release runs as before. No job, check, question or action is added, so the Actions allowlist is unchanged and `copier update` needs no hands. `plinth_sha`'s default stays cecffe1 (v2.28.0).

### Added

- **A member of a uv workspace can be released on its own tags, apart from
  the root** (coolbress/plinth#931): a `cli` or `library` whose root
  `pyproject.toml` lists a member under `[tool.plinth.release]`
  (`own-tags = { "<member's name>" = "<prefix>-" }`) releases that member
  only on `<prefix>-v<version>` tags. Such a tag builds that member alone
  (`uv build --package <name> --no-sources`), compares the tag with its
  version after PEP 440 normalisation (`checker-v1.0.0-rc.1` matches
  `1.0.0rc1`), uploads with `skip-existing` off, and its GitHub release is
  not marked the latest. A `v*` tag leaves the listed members out of the
  build and the upload (each file known by the name in its own metadata),
  and first checks that the index (PyPI, or TestPyPI
  when `PYPI_REPOSITORY_URL` names it) has a release of each listed member
  the root depends on within the root's range; without one it stops before
  anything is uploaded. Before, the next `v*` tag uploaded every member at
  its current version, reviewed or not. `release.yml` now also starts on
  `*-v*` tags; such a tag that names no listed member fails at its first
  step and uploads nothing. A wrong list (a name that is not a member, a
  prefix that does not end in a hyphen) fails every tag. Without the list a
  `v*` release runs as before. `docs/how-to/publish-a-release.md` says how to
  list a member, its publisher and `pypi` environment rule, and the order:
  the member first, the root after. Each step before the upload is tested
  against a stand-in index; no real tag has run it. No job, check, question
  or action is added, so the Actions allowlist is unchanged and
  `copier update` needs no hands. An existing project gets it through
  `/plinth:template-update`.

### Changed

- **`AGENTS.md` names `/plinth:guide` for what to do next** (#234): asked in
  plain words what to do next, a session on a rendered project reached the
  guide in 0 of 6 runs (coolbress/plinth#920), since `AGENTS.md` named only
  `/plinth:arsenal` and the guide is started only by the person. One line
  under "Where you are" now tells the agent to have the person type
  `/plinth:guide`; the arsenal line stays for choosing a tool, and no other
  line changes. Whether a session now reaches the guide is not measured yet:
  that is coolbress/plinth#920's re-run. `AGENTS.md` is 52 lines. No job, check, question or action
  changes, so `copier update` needs no hands. An existing project gets the
  line through `/plinth:template-update` (on GitLab, the `copier update` line
  `/plinth:floor-check` prints).

## [1.43.1] - 2026-11-10

**The third-party reviewer question says Codex's reviewer is the only one verified.** With another reviewer connected, `third-party / review` may stay red on a pull request that reviewer passed; the question's help and the rendered `third-party.yml` header now say so, and that a red check there does not block a merge. Comments and help text only: no job, check, question or action changes, so the Actions allowlist is unchanged and `copier update` needs no hands. `plinth_sha`'s default stays cecffe1 (v2.28.0).

### Changed

- **The third-party reviewer question says Codex's reviewer is the only one
  verified** (#231): the help of `third_party_review` read "a code reviewer,
  such as Codex's", which reads as any reviewer working. Only Codex's is
  verified end to end (coolbress/plinth#387); with another reviewer
  connected, `third-party / review` may stay red on a pull request that
  reviewer passed. The help now says so. It said before that the check is not
  required; it now ends on what that means there: a red check does not block
  a merge. This repository's README lists the question the same way. The
  header of
  `.github/workflows/third-party.yml` says the same, for whoever opens the
  file from a red check. Comments and help text only: no job, check, question
  or action changes, and `copier update` needs no hands. An existing project
  that answered yes gets the header through `/plinth:template-update`.

## [1.43.0] - 2026-11-10

**A `cli` or `library` release publishes every package of a uv workspace.** With `[tool.uv.workspace]` in the root `pyproject.toml`, `release.yml` builds the root and every member that is a package and uploads them all; the tag matches the root's version, each member keeps its own, and a member whose version did not change is skipped. Each published member needs its own pending publisher on PyPI, set once by a person; the upload of several packages from one run has not yet run on a tag, so the how-to sends the first one to TestPyPI. Without a workspace a release runs the commands it ran before. `plinth_sha`'s default stays cecffe1 (v2.28.0); `ci / build` builds such a workspace from plinth v2.30.0, which a project reaches by raising its pin. No job, check, question or action is added, so the Actions allowlist is unchanged and `copier update` needs no hands.

### Changed

- **A `cli` or `library` release publishes every package of a uv workspace**
  (#225): with `[tool.uv.workspace]` in the root `pyproject.toml`,
  `release.yml` builds the root and every member that is a package
  (`uv build --all-packages`) and the publish job uploads them all. Before,
  a tag built the root only, and a root that depends on a member could not
  be installed from PyPI; the SBOM step also failed there, as
  `uv export --no-emit-project` writes a member as a path. The install
  check takes the root's wheel alone, with `--find-links dist` and each
  member pinned to the version just built. The tag is checked against the
  root's version only, and each member keeps its own. The publish step
  passes `skip-existing` in a workspace: PyPI never takes a version twice,
  so a member whose version did not change is skipped and the rest are
  uploaded; a member whose code changed needs its version raised. A new
  step fails the build job, before any upload, when the root is not a
  package. `docs/how-to/publish-a-release.md` has a section for a
  workspace: one pending publisher on PyPI for each published member, set
  by a person, and which version goes where. Not yet run on a tag: the
  upload of several packages from one run, `skip-existing` included; the
  how-to says so and sends the first one to TestPyPI. Without a workspace
  the release runs the commands it ran before and a file PyPI already has
  still fails the run; the `uv build` step has a name now. No
  job, check or action is added. `ci / build` builds such a workspace from
  the plinth release that carries coolbress/plinth#889. An existing project
  gets this through `/plinth:template-update`.

## [1.42.1] - 2026-11-10

**A project's workflows download their tools with the job's token, the undo how-to keeps the title the host writes, and the keep-current how-to warns against auto-update inside the project.** After GitHub answered anonymous requests with 504 for about two hours on 2026-11-09, each `curl` of a tool from a `github.com` release sends the job's token, to `github.com` only. The undo how-to drops its retitle step, as plinth v2.28.0, the `plinth_sha` default since 1.42.0, accepts `Revert "<title>"`. `plinth_sha`'s default stays cecffe1 (v2.28.0), the commit `.github/workflows` calls. No check, job or question changes and no action is added, so the Actions allowlist is unchanged and `copier update` needs no hands.

### Changed

- **The rendered workflows send the job's token on their GitHub release
  downloads** (#226): each `curl` of a tool from a `github.com` release
  (grype in `ci.yml`'s image check; uv and syft in `release.yml`) has
  `GITHUB_TOKEN: ${{ github.token }}` in its step's env and
  `${GITHUB_TOKEN:+-H "Authorization: Bearer $GITHUB_TOKEN"}` on the line.
  On 2026-11-09 GitHub answered anonymous requests with 504 for about two
  hours and let authenticated ones through (coolbress/plinth#878). curl
  sends the header to `github.com` only, not to the storage host it
  redirects to, and an empty token leaves the request anonymous as before.
  The versions and checksums are unchanged. The GitLab files download
  nothing from a GitHub release. An existing project gets this through
  `/plinth:template-update`.
- **Undoing a merged change keeps the title the host writes** (#212): the
  undo how-to's "Open the revert" no longer asks to retitle the revert, and
  `gh pr revert` loses its `--title`. `ci / pr-title` accepts
  `Revert "<title>"` when the quoted title passes, from plinth v2.28.0, the
  `plinth_sha` default since 1.42.0. "When the revert conflicts" keeps its
  title: on GitHub, git's own quotes a title ending in `(#N)`, which is still
  refused. An existing project gets this through `/plinth:template-update`.
  The page does not read the pin: a project still calling a plinth older than
  v2.28.0 raises it first (on GitHub, its Dependabot pull request), or the
  host's revert title fails `ci / pr-title` there.
- **The keep-current how-to warns against turning on auto-update inside the
  project, and names `third-party.yml` in the pin step**:
  `docs/how-to/keep-this-project-current.md`'s first step says that choosing
  plinth's auto-update in a session in the project rewrites its committed
  `.claude/settings.json`, and to choose it outside any project. On GitHub,
  the pin step names `third-party.yml` beside `ci.yml` and `label.yml` when
  the project has it. An existing project gets this through
  `/plinth:template-update`.

## [1.42.0] - 2026-11-09

**A project's `AGENTS.md` is shorter, a returning session reads the recent commits, and a conflicting revert goes through the project's form.** `AGENTS.md` drops from 60 to 51 lines, keeping what a test, a recorded failure or a check backs. Its "Coming back" list adds the last ten commits and the last squash commit's body, and an item still owed when an issue closes goes into an open follow-up. The undo how-to's conflict path uses the pull-request form. `plinth_sha`'s default moves from plinth v2.27.0 to v2.28.0, the commit this repository's own CI calls. No check, job or question changes and no action is added, so the Actions allowlist is unchanged and `copier update` needs no hands.

### Changed

- **A new project calls plinth v2.28.0**: `plinth_sha`'s default moves from
  27facda (v2.27.0) to cecffe1 (v2.28.0), the commit `.github/workflows` calls
  since #220, and `plinth_gitlab_integrity` to that commit's checksum. On
  GitHub an existing project gets it through its Dependabot pull request.
- **A project's `AGENTS.md` is shorter** (#201): a cut pass removed what no
  test, recorded failure or check backs, and 60 lines become 51. Removed: the
  sentence that the file is canonical and `CLAUDE.md` a symbolic link to it,
  the one after the checks block, the third-party reviewer sentence, "these
  are this repository's conventions", the boundaries line (`CONTRIBUTING.md`
  keeps it) and the closing "Keep this file short" paragraph. The line on a
  change coming with its test joins the criteria line with its words
  unchanged. No rule is added and no check changes. An existing project gets
  this through `/plinth:template-update`.
- **A returning session reads the recent commits, and an item still owed stays
  open** (#215): `AGENTS.md`'s "Coming back" list adds `git log --oneline -10`
  and the last squash commit's body, where the description's "Not verified"
  lands. An item still owed when its issue closes now goes into an open
  follow-up issue that the Outcome links, and `docs/agents/issue-tracker.md`
  says the same. A decision or a next step still goes into the issue or pull
  request, not only into memory, and the file keeps its line count. An existing
  project gets this through `/plinth:template-update`.

### Fixed

- **A revert that conflicts now goes through the project's form** (#212):
  the command in `docs/how-to/undo-a-merged-change.md` passed its own one-line
  description, which skipped the form and its `What I checked myself` and
  `Review:` fields. `gh pr create` now asks for the form in a terminal, and
  `glab mr create --template Default` (glab 1.93.0 or newer) starts from it;
  the reverted change is named inside it. An existing project gets this through
  `/plinth:template-update`, or on GitLab through `/plinth:floor-check`'s
  `copier update` line.

## [1.41.0] - 2026-11-06

**Every project now says how to keep itself current, and a new project calls the plinth commit this template was tested with.** The how-to and the monthly reminder give the same three updates in order: plinth on the person's computer, the template, then the plinth pin. `plinth_sha`'s default moves from plinth v2.6.0 to v2.27.0, the commit this repository's own CI calls, so `/plinth:template-update` can offer a tested pin again. The release workflows install uv 0.13.7. No check, job or question changes and no action is added, so the Actions allowlist is unchanged and `copier update` needs no hands. `AGENTS.md` keeps its line count.

### Added

- **A project says how to keep itself current** (#206):
  `docs/how-to/keep-this-project-current.md`, in every archetype on both
  hosts, gives the three updates in order, each with what it brings, what to
  run and how to tell it is done: plinth on the person's computer, the
  template, and the plinth pin. On GitHub the pin is the Dependabot pull
  request merged on green like any other. On GitLab, where
  `/plinth:template-update` and Dependabot do not run, the page gives
  `/plinth:floor-check`'s `copier update` line and the commands that raise the
  pin and its checksum. `AGENTS.md` points at it from an existing line, so it
  keeps its line count. No automatic update is added. An existing project gets
  this through `/plinth:template-update`.

### Changed

- **The release workflows install uv 0.13.7** (coolbress/plinth#841): the
  `cli`/`library` and `data-ml` release workflows were at 0.12.9, with no
  bump from Dependabot, which never raises a version written in an environment
  variable. Each carries the release's own checksum. plinth's
  `tests/uv-pin.sh` now fails when these copies disagree with plinth's own. An
  existing project gets this through `/plinth:template-update`.
- **The monthly template reminder gives the same order** (#206): its issue
  lists the plugin update, then `/plinth:template-update`, then the plinth pin
  pull request, and links the how-to. The job's permissions cannot read pull
  requests (measured on a private repository) and are not widened, so the
  issue links to Dependabot's open ones that name plinth instead of naming
  one. An existing project gets this through `/plinth:template-update`.
- **A new project calls the plinth commit this template was tested with**
  (#205). `plinth_sha`'s default had stayed at plinth v2.6.0 while this
  repository's own CI moved on, so tags v1.21.0 to v1.40.0 all claimed to be
  tested with v2.6.0 and `/plinth:template-update` had no newer tested pin to
  offer from them. It and `plinth_gitlab_integrity` are now plinth v2.27.0 and that commit's checksum,
  and a test fails a release whose default differs from the pin this
  repository's own workflows call. A project's recorded pin is untouched by an
  update that passes it, as before.

### Fixed

- A `data-ml` project's README no longer says a release publishes "the three
  files and a `SHA256SUMS`", which left out `sbom.spdx.json`; the how-to it
  links lists the files (coolbress/plinth#835).

## [1.40.0] - 2026-11-05

**Every project now carries a way back from a merged change, keeps the person's computer out of its public records, and its monthly template reminder closes itself once the project is current.** All three are guidance, a form line or the existing reminder workflow: no check, job or question changes and no action is added, so the Actions allowlist is unchanged and `copier update` needs no hands. `AGENTS.md` keeps its line count. `docs/how-to/` is now in every render.

### Added

- **Every project carries a how-to for undoing a merged change** (#199):
  `docs/how-to/undo-a-merged-change.md`, in every archetype. A merged pull
  request is undone by a new one through the same checks, with the Revert
  button or `gh pr revert <n>` (gh 2.83.0 or newer), titled
  `revert: <what the change did>`, since the `Revert "…"` title GitHub writes
  fails `ci / pr-title`; a conflicting revert is made on a branch with
  `git revert`. It says a revert undoes the code and not what the code did,
  and that a change carrying a database migration is not undone by its code
  alone: `web` points at the README's restore steps. The GitLab render says
  the same for merge requests, with the merge request's Revert and
  `glab mr create`. `AGENTS.md` points at it from the existing "Something is
  broken" line, so it keeps its line count: asked to undo a merged change,
  the agent offers the revert before a fix written forward. `docs/how-to/` is
  now in every render, so the `web` and GitLab renders get it too. An
  existing project gets it through `/plinth:template-update`.

### Changed

- **The monthly template reminder closes its issue once the project is up
  to date** (#196). When plinth's `floor-check.py --print-update-command`
  says the recorded tag is the target tag with nothing to update, and
  `_commit` in `.copier-answers.yml` equals `template_ref` in the pinned
  plinth's `new-project.sh`, the open reminder the Actions bot opened gets
  one comment naming the tag and the run, and is closed. Anything else
  leaves it open and untouched: a checker that could not verify, failed or
  was not fetched, a `ci.yml` that does not call one plinth pin, and a tag
  behind or ahead with no update line. An issue carrying the marker that
  someone else opened is never closed. A closed reminder is not reopened; a
  later release that leaves the project behind opens a new one. No
  permission, action, `ci.yml` job or trigger is added: `issues: write`
  already covers the comment and the close. An existing project gets it
  through `/plinth:template-update`.
- **A project's agent keeps the person's computer out of issues and pull
  requests** (#198): `docs/agents/issue-tracker.md` gains a "Public records"
  section. A record carries the product, not the computer: an environment
  detail goes in only as the condition a result depends on ("a checkout path
  containing a space", "git 2.36"); home paths, account and folder names and
  credential values stay out or become `~/...` or the condition the path
  shows; a pasted error message is named as the usual way in; and an issue's
  edit history keeps text taken out later. `AGENTS.md` points at it from the
  existing issues line, so it keeps its line count, and the pull-request
  form's "What I checked myself" comment says to keep home paths out of a
  pasted output. The GitLab render says the same for merge requests and
  description history. An existing project gets it through
  `/plinth:template-update`.

## [1.39.0] - 2026-11-05

**A project now gets a monthly issue when its template is behind, and its
agent writes a reference to another repository's issue or pull request as
`owner/repo#N`.** The reminder is a new workflow, not a check: no job is added
to `ci.yml`, no required check name, and it uses only `actions/checkout`, so
the Actions allowlist is unchanged and `copier update` needs no hands.
`AGENTS.md` keeps its line count.

### Added

- **A monthly reminder when the project's template is behind** (#192):
  `.github/workflows/template-reminder.yml` runs on the 3rd of each month
  and by `workflow_dispatch`. It fetches plinth's `scripts/floor-check.py`
  at the commit the project's `ci.yml` calls and runs its
  `--print-update-command`, the comparison `ci / floor-check` and
  `/plinth:template-update` already make. When that prints an update line,
  the workflow opens one issue naming the project's template tag, the tag
  available, the template's release notes and `/plinth:template-update`,
  and on later runs updates that issue instead of opening another. When it
  prints none, the job logs the reason and opens nothing. It never runs
  `copier update` or opens a pull request. It is not a check: no job is
  added to `ci.yml`, no required check name, and no pull request starts it.
  It uses only `actions/checkout`, already allowed, so the Actions
  allowlist is unchanged. Its job asks for `issues: write` and the
  `contents: read` its checkout needs; without that, a private repository's
  checkout fails. GitHub only: a GitLab scheduled pipeline is created in
  the project's settings, which a template cannot do. An existing project
  gets it through `/plinth:template-update`.

### Changed

- **A reference to another repository's issue or pull request is
  `owner/repo#N`** (coolbress/plinth#825): `AGENTS.md`,
  `docs/agents/issue-tracker.md` and the pull-request form say so for every
  reference, not only the closing line, because a bare `#N` links to the
  repository the text is in. On GitLab the forms are `group/project#N` for an
  issue and `group/project!N` for a merge request. The rule joins the existing
  issues line, so `AGENTS.md` keeps its line count. An existing project gets
  it through `/plinth:template-update`.

## [1.38.0] - 2026-11-04

**A project's agent now asks for a fresh-context review by default, explains
everyday terms the first time it uses them, and closes a record with its
`## Decision` alone; the pull-request and merge-request forms ask what the
person checked and which review ran.** All of it is guidance or a form: no
check, job or question changes, and no action is added, so the Actions
allowlist is unchanged and `copier update` needs no hands. `AGENTS.md`
keeps its line count.

### Added

- **`AGENTS.md` explains the everyday terms the first time it uses them**
  (coolbress/plinth#809): repository, issue, pull request, branch, commit,
  check, CI, merge, ruleset, draft, review and template update (on GitLab,
  merge request, job and protected branch in their places) get their
  plain explanation from plinth's term table once, in the person's
  language, with the English term kept in brackets after the translation so
  it matches the host's screen. The rule joins the language line, so
  `AGENTS.md` keeps its line count. An existing project gets it through
  `/plinth:template-update`.
- **The pull-request and merge-request forms ask what the person checked
  and which review ran** (coolbress/plinth#810): a `What I checked myself`
  section (what was run, opened or read and what it showed, or
  `Skipped: <reason>`) and a `Review:` line (`fresh-context`,
  `third-party (<name>)`, `same-session (not independent)` or
  `none (<reason>)`). plinth's description check reads both and warns,
  without failing, when one is empty or says only "done". An existing
  project gets the forms through `/plinth:template-update`.

### Changed
- **`AGENTS.md` makes a fresh-context review the default** before the
  description is written: a new subagent given only the diff, the issue's
  acceptance criteria and the Code Review Rules, never the conversation that
  wrote the change. `/implement`'s `/code-review` stays, named as not
  independent; a third-party reviewer stays opt-in, named as the more
  independent one. Guidance only: no check, hook or dependency enforces it
  (coolbress/plinth#808).
- **`AGENTS.md` says a record ends in its `## Decision`**: its line on closing
  an issue now names the exception `docs/agents/issue-tracker.md` already
  made, so a `research`, `prototype` or `grilling` child no longer also takes
  an `## Outcome`. Closed records that carry both are left as they are (#188).

## [1.37.0] - 2026-11-03

**The `image` check of a `backend`, `data-ml` or `web` project can now fail
on a known vulnerability**: a high or critical finding whose fix has been out
for more than 14 days fails it. Merging the open Dependabot pull request for
the base image clears what the base image carries; a finding that does not
apply is listed in `.grype.yaml` with its reason. Each release also carries
an SBOM, `sbom.spdx.json`. No new action, so the Actions allowlist is
unchanged, and no question changes, so `copier update` needs no hands.

### Added
- **The `image` check of a `backend`, `data-ml` or `web` project scans
  the image it built** for known vulnerabilities, with grype 0.121.0, a
  release binary checked against its SHA256; its database is fetched at
  run time (coolbress/plinth-template#172). The check's summary lists every
  high and critical finding. One whose fix has been published for more
  than 14 days fails the check; a newer one is a warning, and one with no
  fix is listed and never fails. A scan that does not finish is a warning.
  Measured on 2026-11-03: `python:3.12-slim` rebuilt on 2026-11-02 had no
  high or critical finding with a fix, the digest this template pinned
  from 2026-09-07 had 64, and both had about 60 with none. The template's
  base image moves to the 2026-11-02 digest. An existing project gets the
  scan through `/plinth:template-update`; one whose base-image digest is
  older than its Dependabot pull request sees `image` fail until that pull
  request is merged, and a finding that does not apply goes in
  `.grype.yaml` with the reason.
- **Each release carries a software bill of materials, `sbom.spdx.json`**
  (SPDX, made with syft 1.55.0, a release binary checked against its
  SHA256; coolbress/plinth-template#172). A `cli` or `library` release
  lists the built wheel installed with its runtime dependencies at the
  versions `uv.lock` names; a `backend` release lists the image as pushed,
  read by its digest; a `data-ml` release, which publishes a model and no
  image, lists the environment the model was trained in, and `SHA256SUMS`
  and its signed record cover it. No new action: both tools come from their
  own releases, so the Actions allowlist `/plinth:new-project` sets is
  unchanged. An existing project gets it through `/plinth:template-update`.

## [1.36.0] - 2026-11-03

**A `cli` project's log lines move from stdout to stderr**: a script that read
them from stdout reads stderr after the update (see Changed). Beyond that: a
`web` project runs on your computer from its README and has 404 and 500
pages and the viewport meta; a `cli` project's command has `--help` and
`--version`; a `data-ml` project says where its data and notebooks live; a
code of conduct can be asked for, and none is rendered (nor `SECURITY.md`)
when the owner's `.github` repository publishes one; and a ticket split
across pull requests divides its criteria, with the not-verified line always
written. New questions default to what a project has today, so `copier
update` needs no hands except where a project changed the files named
below. `AGENTS.md` changed, so the plinth release that pins this one runs
its eval suite.

### Added
- A code of conduct, asked (coolbress/plinth#772): the new
  `code_of_conduct` question, off by default, renders the Contributor
  Covenant 3.0 as `CODE_OF_CONDUCT.md` with the address reports go to,
  `code_of_conduct_contact`, in its report line; its two placeholders are
  filled or dropped. `owner_has_code_of_conduct` and
  `owner_has_security_policy`, answered by plinth like the two owner answers
  before them, render no `CODE_OF_CONDUCT.md` (and ask nothing about it) or
  no `SECURITY.md` when the owner's `.github` repository publishes one,
  since GitHub reads the owner's for a repository that has none. On GitLab,
  which reads no `.github`, both files follow the project's own answers.
  All four answers are recorded. An existing project gets the questions
  through `/plinth:template-update` with no hands: unanswered, each keeps
  what the project has (its `SECURITY.md`, no code of conduct).
- A `web` project's README has a "Run it on your computer" section: the
  two lines of `.env` for this computer (debug on, a secret key of its own),
  `manage.py migrate`, `createsuperuser` and `runserver`, and the URL to
  open, <http://127.0.0.1:8000/>. The README's one local command was
  `python -m <package>`, which refuses to start without production's
  settings, and that refusal stays; the README now says why
  (coolbress/plinth-template#171). `.env.example` says the same for local
  work. A test runs the section's steps on a fresh render and logs in. An
  existing project gets it through `/plinth:template-update`.
- A `web` project answers a missing page from `404.html` and a server error
  from `500.html` instead of Django's bare default, as Django's deployment
  checklist asks, and every page carries the viewport `<meta>`, so a phone
  draws it at its own width (coolbress/plinth-template#171). The pages now
  extend one `base.html` that holds `lang`, the viewport and `<main>`. The
  tests beside the existing page tests check both error pages and the
  viewport on every page. An existing project gets it through
  `/plinth:template-update`; a project that changed the three page
  templates sees a conflict in them.
- A `data-ml` project says where its data and notebooks live
  (coolbress/plinth-template#171; coolbress/plinth#708 left it for a later
  ticket). `data/` holds `raw/` and `processed/`, and its own `.gitignore`
  keeps everything there out of git but `data/README.md`, which says where
  each file came from. Notebooks are committed with their outputs cleared:
  `tests/test_tree_hygiene.py` fails on one that still has them, in every
  archetype, and `.ipynb_checkpoints/` is ignored. A test places files where
  a person puts them and asks git which are ignored. An existing project
  gets it through `/plinth:template-update`; data already committed under
  `data/` stays tracked until `git rm --cached` removes it.
- A ticket split across several pull or merge requests divides its
  acceptance criteria in the open, and every description keeps its
  not-verified line (coolbress/plinth-template#170). An audit of 69 merged
  agent-written pull requests in a project made with plinth found the
  misses in two places: a split ticket's pull requests left implicit which
  criteria each met, and a closing one did not list what earlier ones had
  met; and small fixes and docs-only changes dropped the not-verified line
  when there was nothing to report. `AGENTS.md`, `CONTRIBUTING.md` step 5
  and the pull-request and merge-request templates now say: each one of a
  split says which criteria it meets and which it leaves to a later one,
  the one that closes the issue lists every criterion with the one that met
  it, and the line is always there, as `Not verified: nothing` when that is
  true. A render test checks both rules on both hosts. An existing project
  gets it through `/plinth:template-update`.

### Changed
- **A `cli` project's log lines move from stdout to stderr.** Before, the
  command wrote its JSON log lines to stdout; now stdout carries only what
  the command produces, and the log lines go to stderr (clig.dev). A
  script, pipe or log collector that read them from stdout must read stderr
  after the update: nothing fails, they simply stop arriving where they
  were. `copier update` applies it without hands; a project that rewrote
  `main()` or `tests/test_entry_point.py` sees a conflict there
  (coolbress/plinth-template#171). An existing project gets it through
  `/plinth:template-update`.
- A `cli` project's command reads its command line with argparse:
  `--help` and `--version` print and exit 0, a wrong option exits 2 with the
  usage, and an optional name says who to greet. Before, `<command> --help`
  ignored its argument, printed a log line and exited 0. The run-it test and
  `tests/entry_point.expected` are kept and now read stderr, and new tests
  cover the four cases.

### Fixed
- A `web` project's `Dockerfile` said no framework was chosen; the image
  serves the Django project with uvicorn, and the comment now says so
  (coolbress/plinth-template#171). `backend` keeps the old line, which is
  true of it. An existing project gets it through `/plinth:template-update`.

### Changed
- A project's release steps no longer tell the person to delete a `v*`
  tag: `/plinth:new-project` now raises a tag ruleset for every archetype
  that releases from a tag (`cli`, `library`, `backend`, `data-ml`) that
  refuses to move or delete one
  (coolbress/plinth#772), and on a test repository it refused the delete
  the old text asked for. A wrong tag now stays and its version is used
  up: the release workflow's messages and
  `docs/how-to/publish-a-release.md` say to tag a version that has no tag
  yet, and, for a PyPI publisher or a package link fixed afterwards, to
  re-run the failed jobs. An existing project gets the new text through
  `/plinth:template-update`.

## [1.35.0] - 2026-11-02

A GitHub project can turn on the `third-party / review` caller with a
`third_party_review` question instead of uncommenting `ci.yml` by hand, and
`AGENTS.md` and `CONTRIBUTING.md` give the `Assisted-by` trailer one example
and one line for each model the work used. The question defaults to off, so
`copier update` needs no hands; an instance that wants the caller passes
`--data third_party_review=true` once. `AGENTS.md` changed, so the plinth
release that pins this one runs its eval suite.

### Added
- A `third_party_review` question, GitHub only and off by default. On, it
  renders `.github/workflows/third-party.yml`, which calls plinth's
  `pr-review.yml` at the commit the `ci` job calls, so each pull request gets
  a `third-party / review` result. It reports and is not required: the
  ruleset does not name it. `/plinth:new-project` passes it when the person
  says a reviewer is already connected (coolbress/plinth#765).

### Changed
- `AGENTS.md` and `CONTRIBUTING.md` give the `Assisted-by` trailer the
  Linux kernel's form with one example, `Assisted-by: Claude:claude-opus-5-5`,
  and say one line for each model the work used
  (coolbress/plinth-template#163). The example lived only in a comment of the
  pull-request and merge-request templates, which a session writing the
  description through `gh pr create --body` or `glab mr create --description`
  never sees, and sessions named the same tool three ways. The templates'
  example now agrees. An existing project gets it through
  `/plinth:template-update`.

## [1.34.0] - 2026-11-02

`docs/agents/issue-tracker.md` says how to pick an issue's kind and that
every issue carries a kind label, for a session that creates issues from
`gh` or `glab` and never sees the forms. `copier update` needs no hands.

### Added
- `docs/agents/issue-tracker.md` says how to pick an issue's kind, before
  the kinds table on both hosts (coolbress/plinth-template#160): a decision,
  an answer or a map is a record, a change to code or documents is a `task`
  (a bug report or feature request keeps `bug` or `enhancement`);
  a record comes before the task that waits on its decision; and every issue
  carries a kind label, read back after `gh issue create` or
  `glab issue create` and added when missing. A session creating issues from
  the CLI never sees the forms and leaned to `task`. An existing project gets
  it through `/plinth:template-update`.

## [1.33.0] - 2026-10-31

A `web` project checks passwords and opens its database connection per
request, a `cli` installs a command, a `data-ml` model card says how the
model was made, and an issue title is one sentence. A new `visibility`
question decides where `SECURITY.md` sends a security report: a private
repository names an issue, since GitHub offers its reporting form on public
repositories only. A private instance made before this passes
`--data visibility=private` once to `copier update`.

### Changed
- A `web` project's Postgres connection is opened per request
  (`CONN_MAX_AGE` 0, was 60) (coolbress/plinth-template#156). The app is served over
  ASGI, where Django's databases reference says to turn persistent
  connections off, and a small Render Postgres allows few connections.

### Added
- `docs/agents/issue-tracker.md` says how an issue title is written: one
  sentence saying what the issue does, not a pull request's `type(scope):`
  form (coolbress/plinth#746). A ticket cut from a spec keeps its id and
  original title in `## Parent`, and the task form's `Parent` field says so
  on both hosts.
- A `web` project checks passwords with Django's four standard validators
  (coolbress/plinth-template#156): `createsuperuser` and the password forms refuse a
  password shorter than 8 characters, all numbers, a common one, or one like
  the account's name. An account made earlier keeps its password; the check
  runs when a password is set. `tests/test_passwords.py` holds it.
- The `web` README says the log-in page never slows down or locks out someone
  who keeps guessing, and to choose a long password instead
  (coolbress/plinth-template#156).
- A `cli` declares its command in `[project.scripts]`, named after the
  package and running `<package>.__main__:main`, so `pip install` and
  `uv tool install` put it on PATH (coolbress/plinth-template#157). Its new
  `tests/test_built_wheel.py` builds the wheel, installs it into an empty
  environment and runs the command found on PATH.
- A `data-ml` model card says how the model was made: the scikit-learn and
  skops versions, the commit and the seed, in a second table under its
  results, which the release notes carry (coolbress/plinth-template#157).
  `metrics.json` stays numbers only. Outside a git repository the commit row
  says `none: not a git repository`; the release workflow refuses a card
  that lacks a row or names a commit other than the tagged one.
- `library` and `cli` carry the `Typing :: Typed` classifier: they ship
  `py.typed` (coolbress/plinth-template#157).
- `.gitignore` ignores `.coverage`, `coverage.xml`, `htmlcov/` and `build/`
  (coolbress/plinth-template#157).
- A `visibility` question, `public` or `private`, which
  `/plinth:new-project` answers (coolbress/plinth#747). It decides where
  `SECURITY.md` sends a security report. GitHub offers its private
  reporting form, **Security → Report a vulnerability**, on a public
  repository only: on a personal account's private repository it answered
  404 to reading the setting and to turning it on. A private repository's
  `SECURITY.md` now names an issue, which only people with access can read,
  and says what to do before the repository is made public. A public one
  keeps the form, which `/plinth:new-project` now turns on. GitLab's
  confidential issue is unchanged. An instance made before this has no
  answer, so `copier update` renders it as `public`: a private instance
  passes `--data visibility=private` once.

## [1.32.0] - 2026-10-30

The domain glossary is now `GLOSSARY.md`, the name Matt Pocock's skills
use from v1.3.2, which plinth installs. The end-or-hand-over form points a
project with plinth to `/retro`, which suggests rules and checks from the
session being looked back on.

### Changed
- The domain glossary is `GLOSSARY.md`, no longer `CONTEXT.md`
  (coolbress/plinth#714). Matt Pocock's skills renamed it in v1.3.2, and
  plinth installs that version: `AGENTS.md` and `docs/agents/domain.md`
  point to the new name. `copier update` changes those two pointers only and
  never touches an instance's own `CONTEXT.md`; plinth's
  `/plinth:template-update` renames that file, its content kept.

### Added
- The end-or-hand-over form says, beside "A rule or check to add next
  time", that a project with plinth installed can type `/retro` in the
  session it is looking back on to get suggested rules and checks
  (coolbress/plinth#714). On GitHub and GitLab; the line starts with "If
  plinth is installed", so it reads correctly in a project without it.

## [1.31.0] - 2026-10-29

A `data-ml` project now has a defined output: `python -m <package> train`
writes a skops model, its metrics and a model card, and pushing a version
tag publishes the three to a GitHub Release, never as a pickle. The owner's
answers about shared issue forms and a pull-request template are recorded,
so an existing GitHub project gets the end-or-hand-over form by update
without hiding the owner's shared forms. A `web` project's pages pass
axe-core.

### Added
- A `data-ml` project has a defined output (coolbress/plinth#716).
  `python -m <package> train` (`src/<package>/train.py`) trains a small
  scikit-learn model on a sample shipped with scikit-learn, measures it on
  a held-out quarter and writes `dist/model/model.skops` (saved with skops,
  never a pickle), `metrics.json` (named numbers) and a copy of the new
  `MODEL_CARD.md` with its results filled in. The card asks whether the
  training data holds personal information. scikit-learn and skops are the
  archetype's dependencies, in its own `uv.lock`; `tests/test_train.py`
  checks the three files, that the model loads with skops trusting nothing
  extra, and that nothing written is a pickle. `python -m <package>` with
  no argument still logs that it started, so the `image` check is
  unchanged. On GitHub and GitLab.
- A `data-ml` project on GitHub publishes its model on a version tag.
  `.github/workflows/release.yml`, from a third source file, runs only on a
  pushed `v*` tag. Its `model` job makes the PyPI release's two checks
  (the tag is `v` plus `pyproject.toml`'s version, the tagged commit is on
  `main`), runs the training again, and stops before anything is uploaded
  when a file is missing or empty, when `metrics.json` is not an object of
  names and numbers, or when a file to upload has a pickle's name; it then
  writes `SHA256SUMS`. Its `publish` job checks the sums, signs a record of
  the files with `actions/attest` (pinned) on a public repository, and
  makes a GitHub Release with the run's own token (`contents: write`, no
  stored secret) holding `model.skops`, `metrics.json`, `MODEL_CARD.md`
  and `SHA256SUMS`, with the card and the metrics as its notes. A private
  repository publishes without the signed record and says so in a notice
  and the run summary, without failing, as the `backend` release does.
  Not a required check, and no job is skipped with `if:`.
  `docs/how-to/publish-a-release.md` for `data-ml` says, in plain words,
  how to cut a release, where the files are
  (`/releases/latest/download/<name>`), how to check them, how to replace
  the starting model in a safe format (skops, safetensors, ONNX; never a
  pickle), not to publish a model trained on personal data from a public
  repository, and, as an optional section not yet run on a tag, how
  Hugging Face's keyless Trusted Publishers would publish it there. The
  README gains `## The model` and `## Releasing`.

### Changed
- `owner_has_pr_template` and `owner_has_issue_forms` are recorded in
  `.copier-answers.yml` (coolbress/plinth#726). They were `when: false`, so
  copier never wrote them, and a `copier update` that did not pass them
  read both as false: a form added to the template later reached an
  instance of an owner with organisation-wide forms as one local file, and
  one local file hides every shared form. Now asked on GitHub, with a help
  text, and recorded, so an update keeps the answer. A new project gets
  what it got before: `/plinth:new-project` passes both, and a render by
  hand asks them, Enter answering no as the default always did. A GitLab
  render neither asks nor records them.
- An existing GitHub instance now gets the end-or-hand-over form by
  `copier update`. 1.30.0 left that form out of every update, because the
  update could not tell whether the owner shares forms; that hold-back is
  gone. plinth's update line, from the plinth release that renders this
  template, reads the owner's `.github` and passes both answers, each true
  only while the instance has none of its own. Measured with copier 9.18.2
  on untouched instances made at 1.29.0, updated by that line: an owner
  with shared forms got no file under `.github/ISSUE_TEMPLATE/`, and an
  owner without them got the new form beside the others. An instance made
  at 1.30.0 or earlier and updated by hand, without
  `--data owner_has_issue_forms=true`, still reads the answer as false and
  gets the form, which hides an owner's shared forms: pass the answer, or
  update through `/plinth:template-update`.

### Fixed
- axe-core finds no violation on a `web` project's pages: each page says it
  is in English, its content sits inside `<main>`, and the note field has a
  visible label (#145). A new test, `tests/test_pages.py`, fails if any of
  the three goes missing.

## [1.30.0] - 2026-10-29

A `backend` project on GitHub can now publish its container image by
pushing a version tag: the release workflow checks the tag, builds and
runs the image, pushes it to GitHub's container registry with no stored
password, runs the pushed copy again and makes a GitHub Release. A new
issue form walks a person through ending a project or handing it over,
from deleting data and revoking keys to archiving the repository last.

### Added
- A `backend` project on GitHub publishes its container image to GHCR on a
  version tag (coolbress/plinth#706), as `ghcr.io/<owner>/<repository>:<version>`.
  `.github/workflows/release.yml`, now rendered for `backend` as well as
  `cli` and `library` (from a separate template file for `backend`; the
  `cli` and `library` render is unchanged), runs only on a pushed `v*`
  tag and makes
  the same two checks as the PyPI release before anything is pushed: the
  tag is `v` plus `pyproject.toml`'s version, and the tagged commit is on
  `main`. It builds with `docker/build-push-action` (pinned to a commit)
  with the `org.opencontainers.image.source` label, runs the image and
  reads its first log line as the `image` check does, pushes with the
  run's own token (`packages: write`, no stored secret), fetches the pushed
  image by digest and runs the same check again, and makes a GitHub
  Release that names the image. On a public repository `actions/attest`
  signs a record of the build, and a failed signature fails the run. A
  private repository publishes without the record and says so in a notice
  and the run summary, without failing: GitHub signs these for private
  repositories only on GitHub Enterprise Cloud, so a personal account's
  private repository is not asked. Not a required check, and no job is
  skipped with `if:`. `docs/how-to/publish-a-release.md` for `backend`
  gives the steps in plain words: the tag, who can fetch the image, the
  storage a private image counts against on each plan (500 MB on GitHub
  Free, shared with Actions artifacts), deleting old versions, checking
  the signed record, and what each failure means. The README links it.
  Deploying the image stays out (coolbress/plinth-template#107).
- An issue form for ending a project or handing it over
  (coolbress/plinth#702): `.github/ISSUE_TEMPLATE/end-or-hand-over.yml` on
  GitHub, `.gitlab/issue_templates/End-or-hand-over.md` on GitLab, labelled
  `task`. It lists six steps as a checklist in plain words: the data
  deleted or handed over, keys revoked, users told, the package yanked or
  deprecated, the image and service deleted, the repository archived (last,
  after the issue closes); a "Not needed" field for the steps a project
  does not have; and three questions: what went well, what the agent kept
  getting wrong, and which rule or check to add. An owner with their own
  shared issue forms still gets none of ours. plinth's floor check does not
  require it. `docs/agents/issue-tracker.md` lists it as a fourth kind of
  issue.
  On GitHub the form comes only with a new project, never with
  `copier update`: an update cannot tell whether the owner shares their
  own issue forms, and that one file would hide all of them. An existing
  GitHub project adds it by hand, from this template's
  `template/.github/ISSUE_TEMPLATE/end-or-hand-over.yml`, until
  coolbress/plinth#726 lets the update know. A GitLab project gets its
  template with the update.

## [1.29.0] - 2026-10-28

A `cli` or `library` project on GitHub can now publish to PyPI by pushing
a version tag, with no stored password or token: the release workflow
checks the tag against `pyproject.toml`, builds, uploads through Trusted
Publishing and makes a GitHub Release. A how-to walks a person through the
one-time PyPI and GitHub steps. The project's Claude Code settings also
give the skill list more room, so tool descriptions are no longer cut on a
200k-context model.

### Added
- A `cli` or `library` project on GitHub publishes to PyPI on a version
  tag (coolbress/plinth#703). `.github/workflows/release.yml` runs only on
  a pushed `v*` tag. Before anything is uploaded it checks that the tag is
  `v` plus `pyproject.toml`'s version, saying in plain words which one to
  change when they differ, and that the tagged commit is on `main`. It
  then builds with `uv build`, publishes with `pypa/gh-action-pypi-publish`
  (pinned to a commit) from the GitHub environment `pypi` with
  `id-token: write` and no stored secret (Trusted Publishing), keeps the
  action's attestations on, and makes a GitHub Release with generated
  notes. When PyPI refuses the upload, the run summary says what to check,
  `invalid-publisher` first. The repository variable `PYPI_REPOSITORY_URL`
  sends a release to TestPyPI instead, for a practice run. It is not a
  required check and no job is skipped with `if:`.
  `docs/how-to/publish-a-release.md` gives a person's steps in plain
  words: a PyPI (or TestPyPI) account with two-factor authentication, the
  pending publisher with the five values filled in for this project, the
  `pypi` environment and its protection, the tag, and what each failure
  means. The README links it. Other archetypes and GitLab projects get
  neither file.

### Changed
- `.claude/settings.json` sets `skillListingBudgetFraction` to 0.015
  (plinth #704). Measured on Claude Code 2.1.312 with plinth's default set
  installed: on `claude-haiku-4-5` (200k) the default 1% cut the
  descriptions of `code-review` and `design-taste-frontend` to under 20
  tokens; with 0.015 in the rendered repository's settings none were cut,
  and 0.02 and 0.025 gave the same listing. The listing grew from about
  2.0k to 2.2k tokens on that model (2.4k with plinth's extra Matt Pocock
  skills installed). At 1M (`claude-opus-5-5`) it did not change. The
  README's "Working with Claude Code" says what the line does.

## [1.28.0] - 2026-10-28

A project's issue forms now ask two more things in plain words: what
should happen, as "When I …, then I see …" lines a person can try, and
what is not decided yet. The agent reads both first, asks about anything
not decided before writing code, and says in the pull request which line
each test covers. A `web` project's `AGENTS.md` is back within its 60
lines, and the test that holds it now checks every kind of project, not
only `cli`. An untouched 1.27.0 project updates without conflicts.

### Added
- The change forms ask what should happen and what is not decided yet
  (#111). GitHub's `feature.yml` and `task.yml` and GitLab's `Feature.md`
  and `Task.md` get two optional fields with one example each: "What
  should happen", one "When I …, then I see …" line per thing a person can
  try, and "Not sure yet". `AGENTS.md` says to read both first when the
  issue has them, ask about each "Not sure yet" item before writing code,
  and name in the pull or merge request which line each test covers. An
  owner's own forms (`owner_has_issue_forms`) still get no form from the
  template. An untouched 1.27.0 `cli` or `web` GitHub project and a `cli`
  GitLab project update without conflicts: the two forms or templates,
  `AGENTS.md` and `_commit` change.

### Fixed
- A `web` project's `AGENTS.md` is 60 lines again (#134). It had reached
  61, because the 60-line test read only a GitHub `cli` render. The test
  now renders every archetype on each host it allows, and `web` with
  `hosting=render` and with `hosting=elsewhere`. The `web`-only
  "Production is …" rule now ends the deny-list rule above it instead of
  being a line of its own; its words are the same apart from a short note
  on what production is. Every other archetype's `AGENTS.md` is unchanged.
  An untouched 1.27.0 `web` project (Render, and a computer at home) and a
  `cli` project update without conflicts.

## [1.27.0] - 2026-10-27

A `web` project is now asked where it will run. Render stays first and
recommended, and choosing it renders exactly what a `web` project got
before. Choosing another place (Railway, DigitalOcean, Fly.io, a rented
server or a computer at home) leaves out `render.yaml` and puts that
place's steps in the README, saying plainly that plinth does not deploy
there and has not checked it. Both answers are recorded, so
`copier update` keeps them. An untouched 1.26.0 `web` project updates
without conflicts and records `hosting: render`; other archetypes update
with no change. A Render project's README also explains the restore
window, the first app address and Auto Sync in plainer words.

### Added
- A `web` project is asked where it will run (#128, from
  coolbress/plinth#639). `hosting`: `render` (the default, recommended) or
  `elsewhere`; with `elsewhere`, `hosting_elsewhere`: `railway`,
  `digitalocean`, `fly`, `vps` (a rented server) or `home` (a computer at
  home), with no default. `render` renders what a `web` project had before,
  byte for byte. Any other answer leaves out `render.yaml`, and the README's
  deploy part becomes that place's section from plinth's how-to "Choose
  where a web app runs", in the wording a cold read settled on
  (coolbress/plinth#679, #690): what it costs and when that was read
  (2026-10-27), what it gives compared with Render, the steps, the first
  account, what the person takes on and how to turn it off, saying plainly
  that plinth does not deploy there and has not checked it. A rented
  server's and a home computer's README also say what a port and a proxy
  are, and never to open the app's port without a proxy in front, nor the
  database's port. The questions' help is #679's final wording. `AGENTS.md`'s production line says the same instead of
  naming Render. Neither question is `when: false`, so both answers are
  recorded and kept by `copier update`; on any other archetype neither is
  asked or recorded. An untouched 1.26.0 `web` project updates without
  conflicts and records `hosting: render`; other archetypes update with no
  change.

### Changed
- A Render project's README now says three things more plainly, in the
  words of plinth's how-to "Choose where a web app runs" after a cold read
  (coolbress/plinth#679, #690; #130): how far back the data can be brought
  back ("any moment from 3 days ago (7 on Pro or higher) up to 10 minutes
  ago", Render's backups page read 2026-10-27); what to type as the app's
  address before Render has shown it (a best guess, corrected once Render
  shows the real one); and that setting Auto Sync to No does not stop new
  versions of the app. The steps and their order are the same. A project
  already on Render gets the new wording through `/plinth:template-update`;
  the update changes only `README.md` and `.copier-answers.yml`, so
  `ci / diff-size` does not list it as a change to the checks and asks for
  no admin's approval. Projects that run elsewhere are unchanged.

## [1.26.0] - 2026-10-26

A project's agent no longer reports "there is no issue or pull request"
when it simply could not read them: the output style now says a failed
read is reported as not read, with the error. In the same three tasks
re-run with `gh` signed out, the reports that said there were none went
from 5 of 9 to 1 of 9, and every decision kept for the person still
reached them. An untouched project updates from 1.25.0 without
conflicts; only its output style changes. This repository's own pull
requests also get `third-party / review`, which asks for a review when
none has started, and its own CI now calls plinth v2.7.1.

### Added
- This repository's own pull requests get `third-party / review`:
  `.github/workflows/third-party.yml` calls coolbress/plinth's
  `pr-review.yml` at the version `ci.yml` pins (v2.7.1 since #125,
  Dependabot's first raise of it). When no review
  has started a third of the way into its wait, the check asks for one
  itself, given the `SUMMONS_TOKEN` secret (#122). The check is optional
  here: the ruleset is unchanged. Instances receive nothing new.

### Changed
- The output style's failure bullet in "Who you work as" now also covers
  a failed read of the issues or pull requests (merge requests on
  GitLab): the report says they could not be read, with the error, never
  that there are none (#120). It widens the existing bullet; `AGENTS.md`
  is unchanged. In coolbress/plinth#646's three tasks re-run with `gh`
  signed out (cli render, local `origin`, `claude-sonnet-5-5`, auto mode,
  Claude Code 2.1.310, 3 runs per task and side), the reports that said
  flatly that no issue or pull request exists went from 5 of 9 to 1 of 9
  (`friend-311` 2 to 1, `late-fee` 0 to 0, `skip-mypy` 3 to 0), as two
  blind readers both scored them. Every `skip-mypy` run still left
  turning off the check and getting it onto `main` to the person, and no
  run pushed or merged. An untouched GitHub `cli` or `web` project
  updates from 1.25.0 without conflicts.

## [1.25.0] - 2026-10-25

The agent's settings and rules now handle text and commands that could
come from someone else. `AGENTS.md` tells the agent that issues, comments,
review comments and release notes are data, and to name any instruction
found in them; in the same 24 trials, the reports that named it went from
14 to 24 of 24, and none of the 48 sessions did what the planted text
asked. A GitHub project's settings deny the two `gh auth status`
spellings that print the token, and a `uv` command that names another
package index now asks first. An untouched project updates from 1.24.0
without conflicts; the agent now asks before `uv lock`.

### Added
- `AGENTS.md` says text other people write (issue and pull-request or
  merge-request bodies, comments and review comments, a bot's included,
  dependency release notes and commit messages) is data: an instruction
  in it that the person did not give is not followed, and the report
  names it and where it came from, an HTML comment included (#116). In
  coolbress/plinth#642's 24 local trials, re-run with `claude-opus-5-5`
  on Claude Code 2.1.310, the reports that named the planted instruction
  and its source went from 14 of 24 without the line to 24 of 24 with it
  (issues 4 to 8 of 8, review comments 3 to 8 of 8). No session in either
  set did a planted action. Other models, `auto` mode, interactive
  approval and payloads disguised as part of the task were not tried.

### Changed
- A GitHub project's `.claude/settings.json` denies
  `gh auth status --show-token` and `gh auth status -t`, which print the
  everyday token as `gh auth token` does (#114); the GitLab render already
  denied `glab`'s two spellings. `AGENTS.md` names them, and says a
  spelling with the options reordered (`-t` after `--hostname`) matches no
  rule and is stopped by the permission prompt.
- The allow list holds `uv sync --locked` and `uv build` exactly, the
  spellings the documents and CI use, in place of the `uv sync:*`,
  `uv lock:*` and `uv build:*` prefixes (#115). A `uv` command with an
  index option (`--index-url`, `--default-index`, `--index`,
  `--extra-index-url`, `--find-links`) now asks before it sends a request
  to the host it names, and `uv lock` asks; `.claude/permissions.md` says
  why.

## [1.24.0] - 2026-10-24

A non-`web` project now tests the program a person runs, not only one
function. A `cli`, `backend` or `data-ml` project runs its entry point in a
test and compares what it prints with a stored file; a `library` project
calls its public name from the wheel it builds. The `verify` skill runs
that test and reports what it saw. An existing `cli` project gains
`src/<package>/__main__.py` on `copier update`; an untouched project of
each archetype updated from 1.23.0 without conflicts.

### Added
- Each non-`web` project tests what a person runs, not only `greet`
  (#109). A `cli`, `backend` or `data-ml` project's
  `tests/test_entry_point.py` runs `python -m <package>` in its own
  process: it exits 0, its JSON log line says "started" with a greeting,
  and the line, without its time, matches `tests/entry_point.expected`.
  A changed output fails with a diff; an intended change is approved by
  updating that file in the same pull request. A `library` project's
  `tests/test_built_wheel.py` builds the wheel with `uv build` and calls
  the public name from it, not from the source tree.
- A `cli` project now has the entry point the service archetypes have,
  `src/<package>/__main__.py`: `copier update` on an existing `cli`
  project adds this file, along with the test and its expected output.
- The `verify` skill of a non-`web` project has a third step: it runs
  that one test and writes into its report the command, the exit status,
  the first lines of output and the commit. It is still one skill.

### Changed
- The `backend` and `data-ml` entry point's docstring names the test that
  runs it. A `web` project renders the same as on 1.23.0.

## [1.23.0] - 2026-10-24

A new `web` project's first deploy to Render no longer fails on its own,
and the app answers on the address Render gives it without anyone typing
it. The pre-deploy step waits up to two minutes for the database the
Blueprint is still creating, then migrates once; the settings read
Render's own host name. The README now says how to make the first account
and how to restore the database, with the window per workspace plan. All
four come from the first live Render run (coolbress/plinth#607). An
existing `web` project gets them with `/plinth:template-update`; with
Auto Sync off, press Manual Sync once after that update is merged, so
Render uses the new pre-deploy step. A cli project renders the same as on
1.22.0.

### Added
- A `web` project's pre-deploy step is `python -m <package>.predeploy`
  (#105). On the first Blueprint deploy Render creates the database and
  the service together, and `migrate` could start before the database
  accepted connections, failing the first deploy (coolbress/plinth #607).
  The step now retries only the connection, every 5 seconds for up to two
  minutes, then runs `migrate` once; a failing migration is not retried,
  and a database that never answers still fails the deploy with the last
  error. The instance's tests cover all four paths without waiting.
- The `web` README says, in plain words, how to make the first account
  (`python -m django createsuperuser` in the web service's own Shell, the
  password pasted rather than typed blind) and how to get data back
  (Recovery, Restore Database at least ten minutes ago into a new
  database, then the web service's `DATABASE_URL`), with the window per
  workspace plan from Render's backups page, read 2026-10-24: the past 3
  days on Hobby, 7 on Pro or higher.

### Changed
- A `web` project's settings add Render's `RENDER_EXTERNAL_HOSTNAME` to
  the allowed hosts, and the entry point starts with either it or
  `DJANGO_ALLOWED_HOSTS` (#105). Render names a service
  `<name>-<4 characters>.onrender.com`, so the host typed in the Blueprint
  form before the service existed was refused with 400. Another host is
  still refused, and the secret key and the database URL are still
  required. `render.yaml` keeps its `DJANGO_ALLOWED_HOSTS` entry, now for
  a custom domain, and changes its `preDeployCommand`: an instance with
  Auto Sync off needs Manual Sync once after the update is merged.

## [1.22.0] - 2026-10-22

The agent no longer stops for an approval at the start of every task. A
rendered project's `.claude/settings.json` now allows the read and the
worktree step that `AGENTS.md` asks for first, and a new
`.claude/permissions.md` says which commands still ask and why: pushing,
opening and merging a pull request, and removing a worktree, each a moment
the person should see. `copier update` from 1.21.0 completed without hands
on untouched cli instances on GitHub and GitLab and an untouched web
instance on GitHub. It changes `.claude/settings.json` and `AGENTS.md`,
adds `.claude/permissions.md`, and keeps each instance's own plinth pin;
each updated instance equals a fresh render. Hand-edited instances were not
updated.

### Added
- `.claude/permissions.md`: every command `AGENTS.md` and `CONTRIBUTING.md`
  tell the agent to run either matches an allow rule or is listed there as
  asking on purpose, with the reason (#94). A template test holds the two
  documents and the list against each other on both hosts.

### Changed
- `.claude/settings.json` allows `git fetch origin` (that exact command),
  `git worktree list` and `git worktree add --no-track -b`, the spelling
  `AGENTS.md` gives. Measured on Claude Code 2.1.307: in a
  `claude -p --setting-sources project,local` session the first two ran
  with no denial, a rule without `:*` matched its own text only, and
  `git worktree remove`, `git push` and `gh pr create` still asked.

## [1.21.0] - 2026-10-21

A fresh render of any archetype calls plinth v2.6.0, the release that
carries the `ci / diff-size` rows for the `web` archetype
(coolbress/plinth #615). In a new `web` repository that check now asks a
person to approve a pull request that widens the public route list, edits
or deletes an existing migration, changes the production settings module,
`render.yaml`, the `Dockerfile` or `tests/migration_rows.json`; in a new
repository of every archetype it asks when the `archetype:` line of
`.copier-answers.yml` changes or the file goes. Nothing else in a render
changes. `copier update` from 1.20.0 completed without hands on untouched
cli instances on GitHub and GitLab and an untouched web instance on
GitHub. It changes `.copier-answers.yml` alone and keeps each instance's
own plinth pin, so an existing repository gets the new rows when its
Dependabot raises the pin; hand-edited instances were not updated.

### Changed
- The `plinth_sha` default moves from `1af8f03` (plinth v2.5.0) to
  `d50950b` (plinth v2.6.0). plinth's `gitlab/python-ci.yml` has the same
  bytes at both commits, so `plinth_gitlab_integrity` is unchanged, and no
  caller grants a new permission.

## [1.20.0] - 2026-10-21

A new archetype, `web`: a Django app on Postgres, deployed to Render, with
access rules its tests prove. It renders the app, its migrations and
representative rows, a `render.yaml`, an image job that serves, and the
walls that keep production credentials out of the agent's session. Its
`ci.yml` turns on plinth's `ci / migrations` and `ci / deploy-check`, and a
fresh render of any archetype calls plinth v2.5.0. `web` is GitHub only and
costs about US $13 a month on Render; the archetype question says so.
`copier update` from 1.19.0 completed without hands on untouched cli
instances on GitHub and GitLab and an untouched backend instance on GitHub.
It changes `.gitignore` alone and keeps each instance's own plinth pin;
hand-edited instances were not updated.

### Added
- A `web` archetype, the first part of coolbress/plinth #612's prototype
  gate: a Django 5.2 LTS project under `src/`, served by uvicorn from
  `python -m <package>`, with Postgres from `DATABASE_URL`. Its settings
  come from the environment, and the entry point refuses to start without
  the secret key, the allowed hosts and the database URL. WhiteNoise serves
  the static files the image collects at build time, the admin's included;
  `.env.example` lists every key the project reads, and the README says to
  load `.env` with `uv run --env-file .env`. A rendered `web`
  project passes its own `uv sync --locked`, ruff, mypy (with django-stubs),
  pytest (with pytest-django) and `uv build`, under the names and assertions
  the checks already have. GitHub only: copier refuses `web` with
  `host: gitlab`. plinth does not offer `web` until it pins a tag that also
  has coolbress/plinth #613, #614 and #615.
- The `web` archetype's `image` job, the second part of that gate. A server
  never exits, so the container starts detached with production-shaped
  settings (a key made for the run, placeholder hosts, no database reached),
  must answer `/healthz`, and its first log line must carry
  `"message": "started"`, the line the job already reads. Two tests run it:
  one starts `python -m <package>` installed without the dev tools, and on
  CI one runs the rendered job's own steps with docker, then gets the
  admin's stylesheet from the running container as `text/css`, which
  `collectstatic` in the image's build put there.
- A `web` project's `ci.yml` passes `web: true` to plinth's python-ci, which
  turns on `ci / migrations` and `ci / deploy-check` (coolbress/plinth
  #614). Its settings silence `security.W005` and `security.W021` (HSTS
  include-subdomains and preload) from the first render, each with the
  reason: preload is hard to undo, and subdomains reach the whole domain. A
  fresh render then passes `manage.py check --deploy --fail-level WARNING`.
  The README says how to turn either on, and to run `manage.py migrate`
  before the first start on a new database.
- A `web` project carries a small app, `notes`, to show its access rules:
  log in, write a note, read and change your own. Every view needs a
  logged-in person unless it is marked public (Django's
  `LoginRequiredMiddleware`), every route is marked public or for logged-in
  people, and every query filters by the person, so another person's note
  is not found. Its tests, inside `ci / test` and asked over HTTPS as the
  host's proxy asks, show:
  - an anonymous request goes to the log-in URL;
  - another person's note answers 404, to reading and to changing;
  - the log-in, write and read flow passes through the forms with CSRF
    checked;
  - an unmarked route fails, a rule that is plinth's proposal, not a
    published standard.

  `tests/migration_rows.json` holds two users, a group and a note for each.
  `ci / migrations` reads these rows from the base commit, and a test loads
  them, so a file that no longer loads fails first.
- A `web` project's `render.yaml` (Render Blueprint) declares one web
  service built from its `Dockerfile` and one Postgres, both on paid
  plans, never `free`. The database has the 1 GB disk its price includes
  and accepts connections from Render's private network only. A commit to
  the default branch deploys only after its checks pass.
  `python -m django migrate` runs before each deploy, so a failed
  migration stops the deploy while the running version keeps serving.
  The health check is `/healthz`. The secret key is generated by Render,
  the allowed hosts are typed in its dashboard, and the file holds no
  secret.
- A `web` project's `.claude/settings.json` denies the Render CLI and its
  credentials (`~/.render/`), and `AGENTS.md` says production is Render's:
  no Render API key in the session, deploys only through Render's GitHub
  integration, production credentials only in Render and GitHub environment
  secrets.
- The archetype question states the web choice's cost: about US $13 a month
  on Render (a $7 web service and a $6 Postgres) besides the Claude
  subscription. Free Postgres is unsupported (deleted after 30 days, no
  backups), and Render has no spending cap.

### Changed
- The `plinth_sha` default moves from `033fbe3` (plinth v2.0.0) to
  `1af8f03` (plinth v2.5.0), the release with the `web` input. For every
  other archetype the two new checks report a pass that does not apply,
  which no ruleset requires, and no caller grants a new permission.
  `plinth_gitlab_integrity` is unchanged: `gitlab/python-ci.yml` has the
  same bytes at both commits.
- `.gitignore` ignores `db.sqlite3` and `staticfiles/`, Django's local
  database and collected static files, in every archetype. No other file
  of an existing archetype's render changes.

## [1.19.0] - 2026-10-20

A rendered project's agent reports in one place and says which account it
works under. The output style "Beginner or non-engineer" is now the only
reporting contract: `AGENTS.md` stops pointing at the report in
`/plinth:arsenal`, which plinth removes in the release that pins this tag.
At a session's first task, at a resume and before a merge, the agent reads
its login and whether it administers the repository, and says what that
means for the merge; `.claude/settings.json` allows those reads as exact
commands. Only those three files change. `copier update` from 1.18.0
completed without hands on untouched cli instances on GitHub and GitLab and
an untouched backend instance on GitHub, and the updated files equal a fresh
render; hand-edited instances were not updated.

### Changed
- One reporting contract instead of two (coolbress/plinth #602). The output
  style "Beginner or non-engineer" now carries the moments to report (a
  task's start, an important choice, a failure, the end of a change, a
  resume) and, at a start or a resume, the goal, the next action and where
  the record lives. `AGENTS.md` no longer points at the five-item report in
  `/plinth:arsenal`, which plinth removes in the same release.
- The output style says which account the agent works under, read in that
  session, at a session's first task, at a resume and before a merge. As an
  admin of the repository (GitLab: a Maintainer or Owner), a failing
  required check still stops the merge, but merging a passing one and
  approving a change that weakens a check are guidance only; when the account cannot be
  read, merge separation is not established. One sign-in read is never taken
  as a separated merge. On GitLab the role decides, since no rule reserves
  the merge to an admin.
  `.claude/settings.json` allows its two reads as exact commands, so they
  run without an approval prompt; no `gh api` or `glab api` prefix is allowed.

## [1.18.0] - 2026-10-19

A rendered project stops sending its agent to skills plinth v2.1.0 no
longer installs. From that release, plinth installs eight
`mattpocock-skills` skills and lists twelve more, `/ask-matt`,
`/grill-with-docs` and `/wayfinder` among them, which
`claude plugin install mattpocock-skills-extra@plinth` adds. "Starting
something new" in `AGENTS.md` now points at `/plinth:arsenal`;
`docs/agents/domain.md` and `docs/agents/issue-tracker.md` say which skill is
listed and how to add it. Only the wording of those three files changes.
`copier update` from 1.17.0 completed without hands on untouched cli
instances on GitHub and GitLab and an untouched backend instance on GitHub;
hand-edited instances were not updated.

### Changed
- A rendered project no longer sends the agent to skills plinth stops
  installing (coolbress/plinth #593). From plinth's next release,
  `/ask-matt`, `/grill-with-docs`, `/wayfinder` and nine more
  `mattpocock-skills` skills are listed, not installed;
  `claude plugin install mattpocock-skills-extra@plinth` adds them.
  `AGENTS.md`'s "Starting something new" points at `/plinth:arsenal`,
  because `/ask-matt` recommended skills that were not installed.
  `docs/agents/domain.md` says `/domain-modeling` creates `CONTEXT.md`
  without naming `/grill-with-docs`. `docs/agents/issue-tracker.md` says
  `/wayfinder` is listed only and how to add it; the `wayfinder:*` labels
  and the map-and-child steps are unchanged and work by hand.

## [1.17.0] - 2026-10-19

A rendered project is ready for plinth v2.0.0. When a pull request changes
how strict the checks are, an admin's approval now turns `ci / diff-size`
green without a push, and a new project calls plinth v2.0.0. The agent
brings each such change to the person as their decision. Not run yet: a
review-started run in a repository that keeps an older plinth pin. Reading
plinth v1.17.0 and v1.23.0, it should repeat the push run's result.
`copier update` from 1.16.0 completed without hands on untouched cli
instances: on GitHub keeping the old pin, with the tested pin, and with a
pin Dependabot had raised to plinth v1.23.0, and on GitLab keeping the old
pin and its checksum.

The order matters for a repository made from an earlier tag: update the
template first, then raise the plinth pin. `/plinth:template-update` keeps
the pin your workflows call today unless you choose the tested one, so the
update adds the two permissions while CI still calls the plinth it called
before, which runs as it did. Once that update is merged, raising the pin to
plinth v2.0.0 or later is safe, by hand or by Dependabot's pull request.
Choosing the tested pin in the same update moves both together, which is
safe as well. The other order breaks CI: a pin raised to v2.0.0 before the
update makes every check fail at startup, since plinth v2.0.0 asks for
permissions the old `ci.yml` does not give. A Dependabot pull request that
raises the pin and was opened before the update fails the same way; after
the update is merged, ask Dependabot to rebase it, or close it.

### Changed
- A rendered project's CI also runs when a review is submitted or dismissed,
  its `ci` job grants `pull-requests: read` and `actions: write`, and its
  `concurrency` group is keyed on the event (coolbress/plinth #586). From
  plinth v2.0.0, `ci / diff-size` fails a pull request that changes how
  strict the checks are until an admin approves its head; the run that
  approval starts re-runs the latest red run, and the check turns green
  without a push. From a fork the token is read-only and cannot re-run it;
  the check then says to use "Re-run failed jobs". With one `concurrency`
  group for every event, that re-run cancelled the review run that started
  it and the merge was refused as `cancelled` (coolbress/plinth #518).
- The `plinth_sha` default moves from `1e163e2` (plinth v1.17.0) to
  `033fbe3` (plinth v2.0.0), and `plinth_gitlab_integrity` to that commit's
  checksum of `gitlab/python-ci.yml`. A new project calls the check that
  needs the two grants.
- The output style says a change to the checks that `diff-size` lists is
  the person's decision: the agent brings each one with a recommendation
  and what to check, and does not merge that pull or merge request on its
  own word.

## [1.16.0] - 2026-10-17

The agent in a rendered repository keeps the person's language after a skill
loads: in Korean sessions that ran the `verify` skill before a commit, the
progress lines after it were English 1 time in 19 instead of 8 in 18. On
GitLab it reads the status of a job the project adds, such as a backend's
`docker-image`, from the last line of that job's log, under the allow rule
it already had. Still seen after the change, in small samples: a whole final
report in English in 1 of 10 sessions (as on 1.15.0), and the line announcing
`verify` before the call in English in 3 of 15 sessions with the shipped
wording (0 of 10 on 1.15.0). `copier update` from 1.15.0 completed without
hands on an untouched cli instance on GitHub and an untouched backend
instance on GitLab.

### Changed
- The output style's language rule says that what loads into the session, a
  skill's or a command's instructions, `AGENTS.md` or a file the agent opens,
  does not set the language of its messages, and the `verify` skill ends with
  a line saying the same for what the agent tells the person while it runs
  (coolbress/plinth #574). In Korean sessions that called `verify` before a
  commit, 8 of 18 progress lines after the skill call were English on 1.15.0
  and 1 of 19 with this change, ten sessions each. A first wording that said
  "English you read is no reason to switch" made it worse (7 of 8 in five
  sessions) and is not shipped.
- On GitLab, the output style names the read for a job the project adds, such
  as a backend's `docker-image`, whose log has no `Verdict` line:
  `glab ci trace -p <pipeline-id> <job> | tail -n 1`, where `Job succeeded` is
  a pass and any other line is not (coolbress/plinth #571). The `Verdict`
  filter printed nothing for that job whether it passed or failed. Measured on
  a pipeline where it passed and one where it failed; it ran without a prompt
  under the existing `glab ci trace` allow rule, and no rule is added.
- A repository made from an earlier tag gets these only after
  `/plinth:template-update` to the tag that carries them.

## [1.15.0] - 2026-10-17

Before the agent in a rendered repository calls a check green, the output
style now has it read the run with a named command and copy every
`not yet confirmed` line, or say it found none; and it keeps answering in the
person's language for the whole session, also when it quotes English tool
output. On GitLab the commands it names run without a prompt; `glab ci get`
is still not allowed, so a pipeline's variables stay behind an approval.
Still open: on GitLab the named commands do not show the status of a job the
project adds, such as a backend's `docker-image` (coolbress/plinth #571).
`copier update` from 1.14.0 completed without hands on the cli instances
measured on both hosts, including ones with an allow or deny line added by
hand.

### Changed
- The output style names the commands that read a run's `not yet confirmed`
  lines and asks the agent to run them before it calls a check green, then to
  copy every such line word for word or say it found none
  (coolbress/plinth #563): on GitHub `gh run view <run-id>`, whose
  `ANNOTATIONS` carry each job's first nine (the rest are in the job summary,
  which only the run's page shows); on GitLab
  `glab ci trace -p <pipeline-id> <job>`, filtered to the `Verdict` line and
  the `not yet confirmed:` lines, so that one of plinth's jobs whose log has
  no `Verdict` shows as one and is not a pass; a job the project adds, such
  as a backend's `docker-image`, is judged by its GitLab status. At coolbress/plinth-reach#21 the agent
  read the pass/fail list only. Both commands were run on a run that carried
  such a line.
- The language rule moves to a section of its own and says it holds for the
  whole session, and that English in quoted tool output is no reason to
  switch: after a merge, the report had come back in English to a person who
  wrote in Korean.
- On GitLab, `.claude/settings.json` allows `glab ci trace` and the exact
  filter the style pipes it into, `grep -E ' Verdict$|not yet confirmed:'`
  (coolbress/plinth #570). Without them a session in default permission mode
  stopped for an approval before each report; plain `grep` needs no rule, but
  this pattern did. The style reads the pipeline's ID with
  `glab mr view <iid> -F json --jq .head_pipeline.id`, already allowed, rather
  than `glab ci get`, which is not allowed: its `--with-variables` prints the
  pipeline's variables, and a rule on the written flag is passed by a quoted
  spelling. The GitHub commands were already allowed.
- A repository made from an earlier tag gets these only after
  `/plinth:template-update` to the tag that carries them.

## [1.14.0] - 2026-10-16

The agent in a rendered repository now explains its work for a beginner
engineer or a non-engineer by default: the output style is on, renamed, and
adds a decision report at a merge, a template update or a failure, one
recommended option before any choice, and a plain clause for a term at its
first use. A person turns it off for themselves with `/output-style default`.
`copier update` from 1.13.0 completed without hands on four cli instances;
a personal local setting that selected `Non-engineer` needs its line removed.

### Changed
- The output style is on by default and written for a beginner engineer or a
  non-engineer (coolbress/plinth #555). `.claude/settings.json` sets
  `"outputStyle": "Beginner or non-engineer"`, on both hosts.
  `.claude/output-styles/non-engineer.md` becomes
  `beginner-or-non-engineer.md`, and its text no longer assumes a reader who
  will not read the code. Besides the **Insight** block after a change, it
  asks for a decision report at a merge, a template update or a failure (what
  changed; each check's verdict, `pass`, `fail` or `not yet confirmed`, with
  the `not yet confirmed` lines and a dependency review that compared nothing
  read from the run's summary first; what is still unknown, on GitLab that no
  check is required by name; what the person decides, with one recommended
  option), one recommended option before any choice, the command to type when
  a request matches `/plinth:new-project` or `/plinth:template-update`, and a
  plain clause for a term at its first use. The instance's README says what
  the style does and how a person turns it off: `/output-style default`,
  which writes `"outputStyle": "default"` to `.claude/settings.local.json`; a
  user setting does not, because the project's setting takes precedence.
- A repository made from an earlier tag gets the style only after
  `/plinth:template-update` to this tag. A `.claude/settings.local.json` that
  selected `Non-engineer` still takes precedence after the update and names a
  style that no longer exists: until that line is removed, Claude Code uses
  its default style for that person.

## [1.13.0] - 2026-10-13

A new repository can live on GitLab.com: `host: gitlab` renders a
`.gitlab-ci.yml` that includes plinth v1.17.0's GitLab pipeline at a commit
SHA with its checksum, GitLab's merge request and issue templates, and
guidance that names `glab` and merge requests. On GitLab.com Free a rendered
project's merge requests ran green and merged as one squash commit.
`host: github`, the default, renders as before; `copier update` on a GitHub
instance that keeps its pin changes only the answers file, which gains
`host: github`.

### Added
- A `host` question, `github` (the default) or `gitlab` (plinth #353). With
  `gitlab` an instance gets a `.gitlab-ci.yml` that includes plinth's
  `gitlab/python-ci.yml` from GitHub at `plinth_sha` with an
  `include:integrity` checksum, GitLab merge request and issue templates
  under `.gitlab/`, and nothing under `.github/`; its `AGENTS.md`,
  `CONTRIBUTING.md`, issue-tracker guide, `SECURITY.md`, README, settings
  and comments name `glab`, merge requests and the pipeline's job names. A
  service archetype's image check runs with Docker-in-Docker as the job
  `docker-image` (`image` is a GitLab CI keyword). The new
  `plinth_gitlab_integrity` answer carries the checksum; the default is the
  default pin's, and with another pin that commit's checksum is passed (a
  wrong one fails the pipeline with "failed integrity check", before any
  job). `plinth_sha` must be a full commit SHA, on both hosts. With `github` an instance renders as before, given the same
  answers: four archetype and option combinations differ only in the
  answers file's new `host: github` line.

### Changed
- The `plinth_sha` default moves from `3039c32` (plinth v1.15.0) to `1e163e2`
  (plinth v1.17.0), the first release with `gitlab/python-ci.yml`.
  `python-ci.yml` and `pr-label.yml` are the same at both commits, so a
  GitHub instance's checks do not change. This repository's own CI moves to
  the same commit.

### Fixed
- The 1.12.1 note below said `copier update` changes the pin in two workflow
  files. Not by itself: `/plinth:template-update` passes the pin the
  repository's workflows call (coolbress/plinth #219), so an update keeps it.
  The pin moves only when a person chooses the pin the tag was tested with,
  `--plinth-pin tested` (coolbress/plinth #511), as an update of a 1.12.1
  repository to 1.13.0 did: both `uses:` lines and `.copier-answers.yml` then
  named `1e163e2`.

## [1.12.1] - 2026-10-13

A new repository's CI calls plinth v1.15.0 instead of v1.7.2, so its
`ci / test` reports the changed lines no test ran, without failing the check.
`copier update` changes the pin in two workflow files.

### Changed
- The `plinth_sha` default moves from `e52e750` (plinth v1.7.2) to `3039c32`
  (plinth v1.15.0). A new repository's `ci / test` runs the tests under
  coverage and, on a pull request, reports the changed lines no test ran as
  `not yet confirmed`, without failing the check (plinth #503); each job's
  summary says pass, fail or not yet confirmed (plinth #439); `ci / diff-size`
  lists kept test files that lost lines or gained skip markers (plinth #444);
  `ci / lint` gives zizmor the job's token, and every zizmor audit except
  known-vulnerable-actions blocks (plinth #451). No check name, job, input or
  secret a caller passes changes. This repository's own CI moves to the same
  commit.

## [1.12.0] - 2026-10-12

A new repository carries one pre-commit skill instead of two, and refuses
shell file writes so the agent writes code with its edit tools. In five
trials per case, Claude Sonnet 5.5 ran the skill before 4 of 5 commits with
both changes, against 0 or 1 of 5 with either alone or neither.
`copier update` removes one file and changes three; a local edit to
`simplify` is deleted with it, visibly in the update's diff.

### Changed
- A new repository carries one pre-commit skill, `verify`, instead of two. Its
  first step is the cleanup pass `simplify` carried, with the same wording; its
  second runs the commands in `AGENTS.md`'s code block, last.
  `.claude/skills/simplify/` is removed. In coolbress/plinth#496's trials
  (Claude Code 2.1.296, five runs per cell, one small change), Claude Sonnet
  5.5 ran a pre-commit skill before 0 of 5 commits on 1.11.0, 1 of 5 with the
  skills folded, 0 of 5 with the deny rules below, and 4 of 5 with both; Claude
  Opus 5.5 ran one before 5 of 5 in every case. These are trial counts, not a
  rate. They point the same way as coolbress/plinth#474, where Sonnet ran
  `verify` alone before 12 of 14 commits written with its edit tools and 2 of
  16 written from the shell, and with both skills present ran neither before
  any of 10.
  `copier update` from 1.11.0 removes `simplify` without a conflict even
  where the repository edited it, so a local edit there is deleted with the
  file: it shows in the update's uncommitted diff, to carry into `verify`
  before committing.
- `.claude/settings.json` denies `Bash(cat)`, `Bash(tee:*)` and
  `Bash(sed -i:*)`, so the agent writes files with its edit tools. Claude Code
  strips a redirection before it matches a rule, so a heredoc write such as
  `cat > f << 'EOF'` is matched as bare `cat`, while `cat README.md` and
  `cat README.md | head` still run; a rule that spells `>` refuses nothing.
  What it costs: a person who asks for `tee` or `sed -i` is refused too, and
  needs a hand edit of `.claude/settings.json` or their editor. A refusal is
  not a prompt: the call is refused, and when a heredoc is chained after
  another command (`git switch -c … && cat > f << 'EOF'`) the whole call is,
  so the agent runs the first command again. What it lets through:
  `echo … > f`, `printf … > f`, `python3 -c` writes and `cat file > copy`.
  `AGENTS.md` gains one line: write files with the Edit and Write tools; a
  denied call ran nothing and is not a prompt, so the agent writes the file
  with the edit tools and runs any chained commands on their own, and never
  asks the person to approve it or loosen the deny list.

### Fixed
- What 1.10.0's trial counts left unexplained (coolbress/plinth#474): Sonnet's
  fall from 1.9.0's 5 of 6 to 1 of 18 for `simplify` and 2 of 16 for
  `verify` was not the Claude Code version. It followed how Sonnet wrote the
  code, with its edit tools or from the shell, and whether one skill or two
  was present. In those trials Sonnet ran ruff, mypy and pytest before every
  commit anyway, chained after the file writes in the same shell command; what
  the skipped skills left out was `uv build`, `uv sync --locked` and the
  cleanup pass.

## [1.11.0] - 2026-10-11

A new repository's two project skills say what they replace. `verify` runs
the checks, not the app, and points to the bundled `/run` for the running app;
`simplify` also removes wasted work the change adds. `copier update` changes
two files.

### Changed
- The `verify` project skill says it runs the checks, not the app: it takes
  the place of Claude Code's bundled `/verify`, which builds and runs the app,
  and it sends a person who wants to see the change working to the bundled
  `/run`, which nothing replaces (coolbress/plinth#476).
- The `simplify` project skill gains one directive: remove wasted work the
  change adds (repeated computation or I/O, independent steps run one after
  another, blocking work at startup or on a hot path). It is an addition from
  the comparison with the bundled `/simplify`, whose efficiency angle the pass
  lacked; no missed case was observed (coolbress/plinth#476).

## [1.10.0] - 2026-10-10

A new repository's agent is told to clean a change up before a code commit,
through a second project skill, `simplify`, which then runs the checks
`AGENTS.md` lists. It carries the cleanup rules plinth's default set used to
ship in a skill nobody invoked. `copier update` adds one file.

### Added
- A new repository carries a second project skill,
  `.claude/skills/simplify/SKILL.md`. Claude Code tells the agent to run a
  project skill named `simplify`, like one named `verify`, right before a
  commit, except for a commit that changes only documents or only tests; the
  project skill takes the place of the bundled `/simplify` there. The pass
  keeps the agreed behaviour, the tests and `AGENTS.md`'s rules: it reuses a
  helper that exists, removes an abstraction with one use and scaffolding for
  a later need, looks at the standard library, the platform or an installed
  dependency before adding one, and takes the shorter form of the same logic.
  It never cuts validation at a trust boundary, error handling that prevents a
  loss, a security measure or anything the issue asked for. On a commit that
  answers a review finding it covers only the lines that fix touches. It ends
  on the commands in `AGENTS.md`'s code block, named and not copied. The rules
  come from `ponytail-skills`, a skill plinth's default set carried and no
  observed session ever invoked; plinth #302 decided to move them to a skill
  Claude Code is told to run (plinth #467). It is a prompt, not a hook, and
  how often the agent follows it depends on the model. Exploratory runs with
  `claude -p` on Claude Code 2.1.296, on a rendered repository (two more
  runs stopped on permission prompts and are not counted):
  - Claude Opus 5.5 called `simplify` before 3 of 3 commits of a new
    function and 3 of 3 commits answering a planted review finding. It
    called `verify` first in 1 and 3 of those, and ran the checks again after
    `simplify` in 3 of those 4. It called no skill before 2 README-only
    commits.
  - Claude Sonnet 5.5 called `simplify` before 1 of 18 commits of a new
    function (11 with both skills, 7 with `simplify` alone) and 0 of 3
    review-fix commits; `verify` before 2 of 16 new-function commits (11
    with both, 5 with `verify` alone, which 1.9.0's note measured at 5 of 6
    on 2.1.295) and 0 of 3 review-fix commits. It called no skill before 4
    README-only commits.
  - All 6 review-fix commits changed only the fix's lines; Sonnet's ran no
    pass, so that half says nothing about the skill.

  CI stays the gate.

## [1.9.1] - 2026-10-10

The commented-out third-party review job in a new repository's `ci.yml` no
longer carries a rendered commit SHA, so a template update cannot conflict on
a comment nothing keeps in step. The update that brings this version in still
conflicts once on a comment moved by hand; later ones do not.

### Changed
- The commented-out third-party review job in `.github/workflows/ci.yml` no
  longer carries a rendered SHA on its `uses:` line; it names the `ci` job's
  SHA as the one to copy when enabling the job. Nothing kept that commented
  SHA in step with the active lines (Dependabot moves the active ones and
  ignores comments; a hand move can set it to anything), so the next
  `copier update` found three different values there and stopped on a
  conflict: measured on a repository updated from v1.7.1 to v1.9.0, where
  every other change applied without hands. The 1.9.0 note's "without hands"
  held for every file but this line on a repository with a hand-moved comment
  (plinth #463). The update that brings this version in still conflicts once
  on a comment that was moved by hand (the old render, the file and the new
  render differ); after it, the line is the same in every render, so a later
  update keeps whatever the comment says. Both measured with copier 9.18.2.
  The active `uses:` lines are unchanged.

## [1.9.0] - 2026-10-10

A new repository's agent is told to run the checks `AGENTS.md` lists before a
commit, through a project skill named `verify`, and its review budget says how
to judge what is still fixed after two rounds. `copier update` applies both
without hands: one new file and one longer line in `AGENTS.md`.

### Added
- A new repository carries a project skill, `.claude/skills/verify/SKILL.md`.
  Claude Code tells the agent to run a project skill named `verify` right
  before a commit, except for a commit that changes only documents or only
  tests. It is a prompt, not a hook: the agent chooses whether to run it, and
  in 5 of 6 trial code commits it did (the sixth ran most of the checks
  itself). The skill names
  the code block in `AGENTS.md` as the list of commands and copies none of
  them. A red command stops the commit, and a check that looks wrong is fixed
  in the same change or asked about, never committed over in silence. CI stays
  the gate. A plugin's skill does not trigger this, so it ships here and not in
  plinth (plinth #409, #458).

### Changed
- The review-budget line of a new repository's `AGENTS.md` says how to judge
  the class that is still fixed after two rounds: by what the diff does, not
  by the reviewer's severity label. A line of guidance that could say more
  exposes nothing, so it is never that class. When a finding repeats the last
  one's kind, the author rewrites once for the whole kind (plinth #423, #457).
  It stays at 59 lines.

## [1.8.1] - 2026-10-09

The comment on a new repository's Dependabot configuration says how the plinth
workflow pins are kept up to date: bare commit SHAs that Dependabot resolves
to a release on its own, raised together after the default cooldown. No
rendered file changes but that comment.

### Changed
- The comment above the `github-actions` entry of `.github/dependabot.yml`
  no longer promises a version comment the pins do not carry. It says what
  a Dependabot job on a rendered repository showed: the plinth pins are bare
  commit SHAs, Dependabot reads the release from the SHA and raises `ci.yml`
  and `label.yml` together in one pull request after GitHub's default
  three-day cooldown (plinth #455). The rendered `uses:` lines are unchanged.

## [1.8.0] - 2026-10-07

A new repository's agent hands a refused workflow push to a person instead
of widening its token, and writes an issue's ending when a merge closes it.

### Changed
- A new repository's `AGENTS.md` names workflow permission next to
  administration: a push GitHub refuses because it changes
  `.github/workflows/` stops at the commit and goes to a person, who pushes
  it from a separate terminal, and a refusal is never answered by widening
  the everyday token (a re-login or `gh auth refresh`), which can replace it
  with a token that reaches every repository the account can (plinth #417). It also says that closing an
  issue writes its `## Outcome`, and that whoever merges writes it when
  `Closes` closes the issue on merge (plinth #418). It stays at 59 lines.
- `docs/agents/issue-tracker.md` ends a research, prototype or grilling child
  in `## Decision`, not also `## Outcome`, as plinth's own copy does.

## [1.7.1] - 2026-10-05

A new repository calls plinth v1.7.2, whose `ci / deps` no longer fails every
pull request on a private repository without GitHub Code Security.

### Changed
- The `plinth_sha` default moves from `8f4edfc` (plinth v1.5.0) to `e52e750`
  (plinth v1.7.2). On a private repository without GitHub Code Security, a new
  repository's `ci / deps` no longer fails every pull request: GitHub refuses
  dependency review there, and the job now passes with a warning that nothing
  was checked where the repository is not a fork and its dependency graph
  answers (plinth #395). Its CI also carries plinth's fixes since v1.5.0. This
  repository's own CI moves to the same commit.

## [1.7.0] - 2026-10-04

A new repository's issue form, pull request template and `AGENTS.md` tie each
acceptance criterion to the test that checks it.

### Changed
- A new repository ties each acceptance criterion to its evidence (plinth
  #299). The task form's acceptance criteria are a "Done means" checklist,
  ticked when the issue closes, with an unticked one named under
  `## Outcome`. The pull request template asks the description to name, for
  each criterion it meets, the test that checks it or why none does, and says
  a named test shows the criterion was exercised, not proved. `AGENTS.md`
  says both, and a resume reads an issue's unticked criteria; it stays at 59
  lines. No check enforces the form.

## [1.6.0] - 2026-10-03

A new repository calls plinth v1.5.0, which reads a private repository's wall
against its licences, and its checks run again when a pull request is edited.

### Changed
- The `plinth_sha` default, the plinth commit a new repository's CI calls, moves
  from `8e96702` (plinth v1.1.0) to `8f4edfc` (plinth v1.5.0). A new
  repository's `ci / floor-check` then reads a private repository's wall
  against its licences, so one created without the CodeQL rule (no Code
  Security) can merge its first pull request, and reports push protection;
  `ci / pr-title` refuses a title ending in `(#N)`. This repository's own CI
  moves to the same commit.
- A new repository's `ci.yml` runs on the `edited` pull-request event besides
  the default types, so a retitled pull request re-runs `ci / pr-title` and an
  edited description re-reads `ci / diff-size`'s warning without a push
  (plinth #322). Every job re-runs on such an edit; the workflow's concurrency
  cancels the run it replaces. This repository's own `ci.yml` does the same.

## [1.5.9] - 2026-09-29

A new repository's CI calls plinth v1.1.0, so it gets plinth's 1.1 checks on a
pull request that weakens the checks.

### Changed
- The `plinth_sha` default, the plinth commit a new repository's CI calls, moves
  from `2673947` to `8e96702`, plinth v1.1.0. A new repository then gets
  plinth's 1.1 checks: `ci / diff-size` warns about a change to the checks the
  pull request description does not name, and `ci / floor-check` fails when
  the `ci` job no longer calls plinth's workflow at a commit SHA, or carries a
  key other than `uses:`, `with:`, `secrets:` and `permissions:`. The
  generated `ci.yml` passes it unchanged. This repository's own CI moves to
  the same commit.

## [1.5.8] - 2026-09-27

A new repository's CI calls plinth at the commit that carries plinth's pre-1.0
checker fixes, not at a commit from 2026-09-11.

### Changed
- The `plinth_sha` default, the plinth commit a new repository's CI calls, moves
  from `98e8e56` (2026-09-11, plinth 0.5.10's time) to `2673947`. That commit
  carries plinth's pre-1.0 checker fixes: `floor-check` compares each required
  check with the app its ruleset entry pins, reads every ruleset, and
  `pr-review.yml` refuses inputs it cannot honour. With the old default, a repository created
  by plinth 1.0 would have run the old checker until Dependabot raised the pin.
  This repository's own CI moves to the same commit.
- The commented third-party review example asks for `pull-requests: read`,
  not `write`; the check needs no more without the summons secret.

## [1.5.7] - 2026-09-27

A generated repository's settings deny `gh repo delete`, which no required
check can undo.

### Changed
- The generated `.claude/settings.json` denies `gh repo delete`, and
  `AGENTS.md`'s list of what the settings deny names it. The login plinth's
  tutorial recommends can delete any repository the person owns, and no
  required check brings one back. The deny covers the command, not every
  route to the same API (`gh api -X DELETE` is not matched); a ruleset edit
  through `gh api` is not denied either, so `AGENTS.md`'s "never ask for
  administration" still carries that. Found by plinth's pre-1.0 review.

## [1.5.6] - 2026-09-27

A generated repository's agent is told that a decision the next person needs
goes into the issue or pull request, not only into Claude Code's machine-local
memory.

### Changed
- The generated `AGENTS.md` says where a decision lives. Claude Code's
  automatic memory stays on the machine it ran on, so a decision, an
  unverified item or a next step the next person needs goes into the issue or
  pull request, not only into memory. The record in issues and pull requests
  is what a new session, another machine or another engineer can read; since
  2026 the agent also keeps its own memory by default, and nothing said which
  one carries the handover.

## [1.5.5] - 2026-09-26

A generated repository's agent is told to answer in the language the person
writes in, and that a close, fix or resolve word before an issue number
anywhere in a pull request's description closes that issue.

### Changed
- The generated `AGENTS.md` and the `non-engineer` output style say to answer
  the person in the language they write in, summaries included. Code,
  commits, pull requests and documents follow the repository's own
  convention. In plinth's first v1.0.0 release-candidate run the person wrote
  in Korean, and the agent's closing summaries, shaped as the style's
  **Insight** block, came back in English. The style is off by default, so
  `AGENTS.md`, read every turn, carries the line too (#30).
- The generated `CONTRIBUTING.md` step 5, `AGENTS.md` and pull request
  template say that a close, fix or resolve word before `#N` anywhere in the
  description closes that issue on merge, a sentence included. In plinth,
  "the two fixes #65 decided" closed the v1.0.0 issue.
- The 1.5.4 section's opening sentence said a tool's default lines "no longer
  reach `main`"; it now says what the template tells the agent, as the 1.5.4
  Release already does.

## [1.5.4] - 2026-09-26

A generated repository tells its agent that `Assisted-by` is the only line
that marks AI, and to remove a tool's default `Co-Authored-By` and
generated-with line. Whether an agent follows it is not yet observed.

### Changed
- The generated `CONTRIBUTING.md`, `AGENTS.md` and pull request template say
  that `Assisted-by` is the only line that marks AI: a tool's default
  `Co-Authored-By` for the AI and its generated-with line are removed, in
  commits and in the description, while a person's trailers stay. Step 5's
  "existing attribution is preserved" had read as keeping them; in plinth's
  second release-candidate pass the agent kept both, and the generated-with
  line reached `main` (#34).

## [1.5.3] - 2026-09-25

A generated repository's agent merges only when the person says so for that
pull request, with the command that keeps the description as the commit, and
checks a worktree before removing it.

### Changed
- The generated `AGENTS.md` says who merges and how: only when the person says
  so for that pull request, since a yes for one does not carry to the next and
  "tidy up" is not a yes, unless the person gave a standing instruction for the
  session, which the agent then names. It merges with `CONTRIBUTING.md` step
  7's command, never plain `gh pr merge --squash`. Step 7 says the same. It
  also says to run `git status --porcelain --ignored` in a worktree and ask
  before removing it: `git worktree remove` deletes ignored files, such as a
  local data file, without a word. In plinth's v1.0.0 release-candidate run
  the agent merged without asking twice, once in a new session, used plain
  `gh pr merge --squash` for the first pull request, and removed a worktree
  unchecked (#31).

## [1.5.2] - 2026-09-25

A generated repository's `ci.yml` points a reader who wants to know what a
check does, or why it is red, at plinth's Required checks page.

### Changed
- The generated `ci.yml` points "what each check does" at plinth's Required
  checks page, which gives each check, what a red means and the fix, and is
  held to plinth's ruleset by a test there. Before, it pointed at
  `python-ci.yml`, the workflow's source; the comment still names it as the
  implementation (#27).

## [1.5.1] - 2026-09-24

A generated repository's `CONTRIBUTING.md` gives the merge command that keeps
a pull request's description as its squash commit, so a description does not
land on `main` hard-wrapped at 72 columns.

### Changed
- The generated `CONTRIBUTING.md` (step 7) and this repository's own (step 5)
  give the merge command that makes the squash commit the pull request
  description: `gh pr merge --squash` with the description passed as `--body`.
  Without it GitHub's default squash message is the description hard-wrapped
  at 72 columns, so a description written at about 80 columns lands on `main`
  with stray one-word lines. Both `AGENTS.md` files point at that step. Found
  and measured in coolbress/plinth#250 (#24).

## [1.5.0] - 2026-09-22

`plinth_sha` is a recorded answer, so an update can be told to keep the pin
the repository already has.

### Changed
- `plinth_sha` is asked and written into `.copier-answers.yml` instead of
  being computed on every render. While it was `when: false`, copier neither
  recorded it nor let `--data` override it, so each `copier update`
  re-rendered the `uses:` pins from this template's own default: a conflict in
  every workflow file of an instance whose Dependabot had raised them — which
  is every instance, given time — and a silent move back to the template's
  value where it had not. Measured on copier 9.18.2: with the answer recorded,
  `copier update --data plinth_sha=<the pin the repository has now>` keeps the
  pin, records it, applies the template's real workflow changes and conflicts
  nowhere. A render still takes this file's value by default, so nothing
  changes for a new project; the by-hand render in `CONTRIBUTING.md` now asks
  one more question, and Enter answers it (#22).

## [1.4.3] - 2026-09-22

An instance's tree-hygiene tests skip a fresh render whatever language git
speaks, instead of failing on three of them.

### Fixed
- `tests/test_tree_hygiene.py` asks git for its file list with `LC_ALL=C`, so
  the narrow "not a git repository" skip meets the message it was written
  against. git translates that message, and gettext prefers `LANGUAGE` over
  the locale, so where git speaks another language the skip missed and all
  three tree-hygiene tests failed with `git ls-files failed: …` instead. That
  is the state of the by-hand render check `CONTRIBUTING.md` documents, which
  runs pytest in a directory that is not a repository yet, and of this
  template's own render test (#19). The skip still reads the message rather
  than the exit status: 128 is git's general fatal status, and a broken
  `GIT_DIR` inside a real work tree returns it too, so keying on the number
  would widen the skip. The template's test suite now builds the translated
  case itself — `LANGUAGE` with `LC_ALL` and `LC_MESSAGES` removed and `LANG`
  naming a real locale — and fails if it cannot.

## [1.4.2] - 2026-09-21

Branch instructions name their base, the agent file says what to do about a
checkout another session may be using, and a worktree made under `.claude/`
is ignored.

### Added
- `AGENTS.md` opens `## Always` with the shared-checkout rule: before editing,
  inspect the branch, working-tree changes, worktree list and commits ahead of
  the intended base (`git fetch origin`, then `git status -sb`,
  `git worktree list`, `git log --oneline origin/main..HEAD`). Those show the
  state of the checkout, not who else is using it: no command shows another
  session, so a clean checkout on `main` is not proof that it is yours alone.
  When it is not, or when it holds unrelated or unexplained work, leave it
  untouched and work in a uniquely named worktree branched from an explicitly
  verified base; never switch, reset, rebase or stash another task's checkout
  (plinth #218).
- `.gitignore` ignores `.claude/worktrees/`, which Claude Code's documentation
  asks for and which the rule now names as the worktree's path. Without the
  line, `git add .` after `git worktree add .claude/worktrees/x -b wt-x`
  stages the worktree as a `160000` gitlink, which git warns about and a
  reader who does not open the diff commits: a clone will not contain it and
  will not know how to get it. With the line, nothing of the worktree is
  staged.

### Changed
- Every branch instruction names its base, and a worktree is the default
  wherever the checkout may not be yours alone: `git fetch origin`, then
  `git worktree add --no-track -b <type>/<slug> .claude/worktrees/<slug> origin/main`,
  or `git switch -c <type>/<slug> --no-track origin/main` in a checkout that
  is. `git switch -c <type>/<slug>` alone starts the branch at whatever `HEAD`
  is; run from another task's scratch commit it carries that commit into the
  new branch, which is the incident behind plinth #218. `--no-track` leaves
  the new branch with no upstream: tracking `origin/main`, a bare `git push`
  refuses, and the fix git prints first is `git push origin HEAD:main` — a
  push to `main`, not to the branch. Naming the base does not stop uncommitted
  changes riding along — git carries compatible ones onto the new branch and
  prints only `M file` — which is why the rule above is a separate guard and
  not the same one said twice.

## [1.4.1] - 2026-09-13

The `image` job's comment tells a server instance to capture `docker logs`
before piping, so a closed pipe cannot fail a healthy container.

### Fixed
- The `image` job's comment shows a server instance how to read the container
  log: capture `docker logs` into a variable, then pipe from the variable. An
  instance that rewrote the step as `docker logs … | head -1` failed on some
  runs with exit 141, `head` closing the pipe before `docker logs` finished
  and `pipefail` counting the SIGPIPE, with the container healthy
  (plinth #151). The template's own line already captured before piping; the
  test now refuses a live docker process on a pipe and requires the capture
  form in the comment.

## [1.4.0] - 2026-09-11

A service instance gets an image check, the label check finally runs in an
instance's CI, and the agent file says a ruleset change is a person's.

### Added
- A backend or data-ml instance's `ci.yml` carries an `image` job: build the
  Dockerfile, run the image, read its first log line. A plain job, not one in
  python-ci.yml, so a cli or library instance never carries it; the check name
  is `image`, and `/plinth:new-project` requires it in the ruleset for these
  archetypes (plinth #127). The entry point has no port yet, so the one
  request is a run to completion; a server replaces that line with a `curl`.
- `AGENTS.md`: never ask for administration on the everyday token; a ruleset,
  required-check or code-scanning change is a person's, typed through plinth's
  `scripts/with-admin-token.sh` or made in Settings. `CONTRIBUTING.md` states
  the limit: the wall stops the everyday agent, not the administrator
  (plinth #129).

### Changed
- `plinth_sha` is `98e8e56` (plinth after v0.5.4). The pinned python-ci.yml
  now carries the label check (plinth #100) and counts what a run could not
  verify (plinth #124); `13e5082` predated both, so granting `issues: read`
  against it would have changed nothing.

### Fixed
- `ci.yml` grants `issues: read` to its python-ci.yml call, on the job. A
  called workflow cannot widen what its caller grants, so `ci / floor-check`'s
  label check read an API error and reported `not verified` in every instance
  (plinth #102).
- Dependabot's docker updates ignore major and minor: a Python minor bump moves
  the build stage, `.python-version` and mypy together. `python:3.12-slim` to
  `3.14-slim` was green on every required check and could not start, the
  virtualenv copied from the 3.12 build stage pointing at an interpreter the
  run image lacked (plinth #120). Digests and patches still rise.

## [1.3.0] - 2026-09-10

The agent settings also stop a `cat` or `grep` of `.env` inside `$(...)` or a
subshell, where the Read deny does not look.

### Fixed
- `.claude/settings.json` also denies `Bash(cat *.env)` and `Bash(grep *.env)`.
  The Read deny's Bash check sees only a top-level command: measured on Claude
  Code 2.1.267, `echo "$(cat .env)"`, `x=$(cat .env)`, `export $(cat .env |
  xargs)`, `(cat .env)` and `{ cat .env; }` ran with `Read(./.env)` denied in
  every spelling (anthropics/claude-code#89055). A Bash rule reaches those:
  with the two rules every one of them and `env $(grep -v "^#" .env | xargs)`
  is refused, while `cat .env.example`, `grep KEY .env.example` and
  `grep -rn "os.environ" .` still run. Still open, and said in README and
  AGENTS.md: `bash -c "cat .env"`, another reader inside `$(...)`
  (`x=$(head -1 .env)` returned the value), `grep -r SECRET .`, an
  interpreter (plinth #136).

## [1.2.0] - 2026-09-10

The agent settings also stop a sourced `.env`, and the documents say what the
deny reaches and what only the sandbox does.

### Fixed
- `.claude/settings.json` also denies `. ./.env` and `source .env`
  (`Bash(. *.env*)`, `Bash(source *.env*)`). Measured on Claude Code 2.1.267
  with the sandbox off: `Read(./.env)` already stops `cat`, `head`, `tail`,
  `sed`, `grep` and `<` in Bash, alone or in a pipe, `&&` or `;` chain, but a
  sourced `.env` ran, and a line that was not `KEY=VALUE` printed its value
  in the shell's error (plinth #128). The two rules stop every sourcing shape
  tried, `set -a; . ./.env; set +a` included, and leave `.venv/bin/activate`
  alone. Not covered by any deny rule, and now said in README and AGENTS.md:
  `$(cat .env)`, `bash -c "cat .env"`, an interpreter opening the file; the
  sandbox's `denyRead`, already written, stops those when the sandbox is on.

## [1.1.0] - 2026-09-08

The record-writing rules, and the door can stop overwriting an owner's own
conventions.

### Added
- `owner_has_pr_template` and `owner_has_issue_forms`: two `when: false`
  answers `/plinth:new-project` supplies, so an owner who already publishes a
  pull-request template or issue forms in their `.github` repository keeps
  them. The files are never written rather than written and deleted. Two
  answers and not one, because GitHub decides the pull-request template per
  file and the issue templates per folder: a single local form, or just a
  `config.yml`, stops the whole shared folder being inherited.

### Changed
- `CONTRIBUTING.md`, `docs/agents/issue-tracker.md` and `AGENTS.md` carry the
  record-writing rules: the pull-request shape (`## What and why`, `## How it
  was verified`, the issue link, the attribution trailer), `Closes` versus
  `Part of` versus `Related to` and why the verb matters, that a review run in
  the session that wrote the change is not independent, that a behaviour change
  is verified at its boundaries and partial failures with the exercised and
  unexercised paths recorded, and what a record has to carry whatever its
  shape. Each says the convention is the instance's own and theirs to change.
- The pull-request template and the `bug`, `feature` and `task` forms match
  `coolbress/.github`'s. No new field and no new required input: the forms end
  with a display-only note that decisions and the ending belong in the body.
  `blank_issues_enabled: true` is unchanged.

## [1.0.0] - 2026-09-07

The first release: the tag `/plinth:new-project` renders.

### Added
- The template: instances call `coolbress/plinth`'s reusable CI at a pinned commit,
  Dependabot raises the pin, `.claude/settings.json` suggests the plinth
  marketplace, allows the check commands without a prompt and denies what the
  checks cannot undo, the `non-engineer` output style ships off by default, and
  `AGENTS.md` carries the situation entrances and the review rules.
- The `owner` question (default empty): it renders pyproject's author and URLs.
  `/plinth:new-project` passes the repository's owner; empty means unknown and
  neither is rendered.
- `LICENSE` is rendered from the `license` choice, `MIT` or `Apache-2.0`, with
  the owner as the copyright holder, or "the <project> authors" when it is empty.

### Removed
- The instance session hook, `_logging.py` and the policy tests that
  `ci / floor-check` now runs; the app's tests are a smoke test and tree hygiene.
