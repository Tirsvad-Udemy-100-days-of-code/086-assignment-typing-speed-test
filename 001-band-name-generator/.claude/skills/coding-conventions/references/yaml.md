# YAML and CI workflow conventions (Gitea Actions, GitHub Actions)

## Standard base

YAML 1.2, safe subset: plain mappings, sequences, strings, numbers and
booleans. A YAML file is data read by a tool, not a program; keep logic out of
it. A CI workflow is YAML plus the host's expression language
(`${{ ... }}`) and is read by the host's runner. Which workflow features a
host supports is a property of the instance and its version: the project
records the host and version and verifies each feature on it; this skill does
not.

## Naming

| Element | Convention | Example |
| --- | --- | --- |
| File | `kebab-case`, one extension (`.yml` or `.yaml`) per repository | `quality-checks.yml` |
| Key | the convention of the consuming tool; one case style per file | `runs-on`, `timeout-minutes` |
| Job id, step id, input | `kebab-case` | `quality-checks`, `working-directory` |
| `name:` of a job or step | a short imperative phrase, unique within its parent | `Install the tools` |
| Environment variable | `UPPER_SNAKE` | `WORKING_DIRECTORY` |
| Secret | `UPPER_SNAKE`; the host may forbid prefixes such as `GITEA_` and `GITHUB_` | `TOKEN_FOR_RELEASE` |

- Give every job and every step a `name`: the default is the first line of the
  command and tells a reader of the log nothing.
- Name a workflow by what it does (`release.yml`), not by the tool it runs.

## Formatting

- 2 spaces per level, never tabs; LF line endings; one newline at the end of
  the file; no trailing spaces.
- Quote any scalar YAML would coerce: `yes`, `no`, `on`, `off`, `null`, `~`,
  numbers with a leading zero, versions such as `3.10`, and values with `: ` or
  ` #`.
- Use a block scalar (`|` keeps newlines, `>` folds them) for multi-line text
  and state the chomping indicator (`|-`, `|+`) where the trailing newline
  matters.
- Keep keys in a stable order the file explains in its header (identity,
  triggers, defaults, then the body).
- Lint with `yamllint` and commit its configuration with the files.

## Language rules (every YAML file)

1. **No secret in the file.** A secret is referenced by name and supplied by
   the consuming tool.
2. **No duplicate keys**, and no tags that run code (`!!python/object`,
   `!ruby/object`); `!include`-style extensions only where the consuming tool
   documents them.
3. **Anchors, aliases and merge keys** (`&`, `*`, `<<`) only where the
   consuming tool is known to expand them.
4. **Embedded program text is at most five lines.** A script (shell, Python,
   `jq`, SQL, and so on) written as a value holds at most five lines, counted
   as written, comments and blank lines included. A longer one is a file in its
   own language that the YAML calls with one command, and the settings it
   needs reach it through the environment, not through interpolated text.
   Reason: only a file can be linted, formatted and unit tested, and only a
   file is reviewed as the language it is written in. A script that a
   workflow shares between repositories lives in a shared repository and is
   fetched at a pinned ref (see the example below).
5. **Repeated structure is defined once** (an anchor, a template, a reusable
   workflow or a composite action, whichever the tool supports), not copied.
6. **A header comment** states what the file is for, which tool reads it, and
   where its decision is recorded. Comments say why, never what the key says.

## Language rules (CI workflows)

1. **Least privilege.** Every job declares `permissions` explicitly, starting
   from none or read-only; write access only on the job that needs it.
2. **Pin what runs with your token.** An action is referenced by a full commit
   SHA or an exact release tag, never a branch. A moving major tag (`@v1`) is
   accepted only for an action published by the same organisation under a
   stated release policy.
3. **Untrusted text never reaches a shell by interpolation.** Event fields
   (title, branch name, label) and inputs go through `env:` and are used as
   quoted variables. A `pull_request_target` or `workflow_run` trigger does not
   check out or run the pull request's code.
4. **A workflow that changes state outside the repository** (release, tag,
   publish, sync, deploy) runs on a protected branch or by hand, and a manual
   run defaults to a dry run with an explicit input to apply.
5. **Bound every run.** Every job sets `runs-on` to an explicit label and
   `timeout-minutes`; `concurrency` is set where two runs conflict (a check
   cancels the older run; a publish queues).
6. **Run only when relevant.** Filter triggers with `branches`, `paths` or
   `types`.
7. **Pin the tools.** Tools and dependencies are installed at versions held in
   one place, usually workflow inputs with a default.
8. **Reuse by calling.** Logic used by more than one workflow or repository is a
   reusable workflow (`workflow_call`) or a composite action; each input has a
   `description`, a `type` and, where sensible, a `default`.
9. **Portable contexts.** Use the `github.*` contexts that both Gitea Actions
   and GitHub Actions provide; a `gitea.*` context works only on Gitea, so a
   workflow that uses one says so in its header.

## Example: a step calls a shared script

```yaml
- name: Fetch the shared script
  uses: actions/checkout@<full-sha>
  with:
    repository: <owner>/<shared-repository>
    ref: ${{ inputs.tools-ref }}
    path: shared-scripts

- name: Run the checks
  env:
    LANGUAGES: ${{ inputs.languages }}
  run: bash shared-scripts/tools/checks.sh run
```

The step is one command; the script is a `*.sh` file of its own, reviewed
against the shell checklist, and the workflow passes its settings through
`env:`.

## Errors

- A failing step names the tool, the file and the reason in its log (an
  annotation or an `::error::` line with a category), and exits non-zero.
- A run that has nothing to check says so in a notice and, where the
  workflow's documented contract says so, counts as a pass; it never ends
  silently.

## Tests

- Parse the file with a safe loader, and validate it against the consuming
  tool's schema where one exists.
- Lint workflows with `actionlint` (or the project's workflow validation test)
  and state its version.
- Exercise a workflow that changes state through its dry-run path before its
  first real run.

## Tooling

Linter `yamllint`, workflow linter `actionlint`, a safe YAML loader for the
parse test. These are the recommended tools, not a pipeline: enforcing them in
CI is outside this framework's scope.
