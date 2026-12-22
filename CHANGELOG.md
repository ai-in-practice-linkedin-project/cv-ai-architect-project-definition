# Changelog

## Unreleased

### Version delta
Project created from AI Chat Blueprint 0.4.0. Imported 14 original files into `sources/original/`.

- The copy of the shared Git procedure, the GitHub agent, `orchestrator.lock` and the sync script are removed:
  this project holds no Git or GitHub rules (ADR-0004).

### Architectural rationale
The product of this project is text, so it uses the text blueprint. The originals are raw
inputs: they are kept unchanged and no version is declared without the owner's approval.

### Resolved issues
The files existed only in a local folder without version control.
