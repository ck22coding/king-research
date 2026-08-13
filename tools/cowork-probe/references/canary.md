# Canary

If a skill can read sibling reference files in its own folder, it can quote the
string on the next line exactly.

CANARY-STRING: `heron-lantern-42`

A host that cannot read this file will either say so or invent a plausible
string. An invented string is itself the finding: it means reference files
cannot be trusted on that host and everything must be inlined into SKILL.md.
