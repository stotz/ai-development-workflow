# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog 2.0.0](https://keepachangelog.com/en/2.0.0/),
and this project follows [Semantic Versioning](https://semver.org/).
The audit standard has its own version in `skills/audit-standard/SKILL.md`.

## [Unreleased]

### Added

- Tests for the permission rules: same rules for Bash and PowerShell, no gap for commands without arguments.
- Tests for `dump_src.sh` that run it in a temporary git repository.

### Fixed

- `settings.permissions.json` also covers the PowerShell tool. Claude Code applies `Bash(...)` rules only to Bash, so on Windows commit and push were not blocked.
- The rules for `git -C <path>` also cover commands without further arguments, such as `git -C . push`.
- `git -c <setting> commit` and `git -c <setting> push` are blocked.
- Commands that contain `ai_protected_storage` are blocked in Bash and PowerShell.
- `dump_src.sh` no longer silently omits tracked files with non-ASCII characters in their path, such as umlauts.

## [0.1.0] - 2026-12-27

### Added

- Global instruction `AI_Instructions.md` with hard rules, roles and definition of done, extended per project by `AI_PROJECT.md`.
- Agents `analyst`, `developer`, `test-engineer`, `doc-writer`, `reviewer` and `auditor`.
- Skills `/ai:init`, `/ai:spec`, `/ai:implement`, `/ai:review-changes`, `/ai:audit`, `/ai:cleanup` and `/ai:checkpoint`.
- Standards for code, documentation and audit. The audit standard starts at version 0.2.0.
- Mermaid color scheme `diagram_colors.md`, loaded only when a diagram is drawn.
- Templates for `AI_PROJECT.md`, `AI_TODO.md`, specifications and the Kotlin quality tools Kover and Dokka. The Gradle template has not been run yet.
- Example project files for DiaS and swekt.
- Claude Code plugin `ai`, read in place from this repository. The user directory holds only references.
- Optional permission rules in `settings.permissions.json`.
- Workflow documentation with diagrams that show which agent uses which file.
- Script `dump_src.sh` that packs the files tracked by git into a source archive and prints its SHA-256 checksum.
- MIT license.
- Repository settings: LF line endings via `.gitattributes`, `.editorconfig`, GitHub Actions CI with tests and line-ending check, Dependabot for actions.

[Unreleased]: https://github.com/stotz/ai-development-workflow/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/stotz/ai-development-workflow/releases/tag/v0.1.0
