---
name: hive-review
description: Review a committed change against acceptance criteria and report reproducible findings with file locations.
---

# Review a change

Ask for missing acceptance criteria when they would change the verdict.
Record the head and merge base. Inspect the complete diff between them and
trace each changed behavior through its callers. Leave the checkout intact.

For each criterion, identify a concrete input, the expected result and the
evidence. Check a failure or retry as well as a successful run. Distinguish
tests you ran from results reported by the author.

Lead with blocking findings. Give the file and line, triggering conditions,
observed result and expected behavior. Keep optional improvements separate.
Report **Blocked** for missing evidence, **Changes needed** for a confirmed
defect, or **Ready** when the criteria are met. Include both revisions so a
later reviewer can tell when a new review is needed.
