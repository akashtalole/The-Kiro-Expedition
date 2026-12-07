# Local lab assets

The six JSON manifests define a fixed set of inert scenarios. The runtime accepts only these repository-owned identifiers and uses only the supplied synthetic fixtures. Local state is written beneath `.expedition-state/`, which Git ignores. No manifest contains an endpoint, credential, shell command, or live target.

Run `python -m expedition_lab --help` for the lifecycle interface. An `attack` command refuses to run until `deploy` creates the `LOCAL_SYNTHETIC_ONLY` marker for that scenario.
