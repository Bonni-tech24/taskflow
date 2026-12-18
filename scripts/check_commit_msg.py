import re
import sys

PATTERN = re.compile(
    r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)"
    r"(\([a-z0-9_./-]+\))?!?: \S.*"
)

first_line = open(sys.argv[1]).readline().strip()
if first_line.startswith(("Merge ", "Revert ")) or PATTERN.match(first_line):
    sys.exit(0)
print("Commit message rejected.")
print("Use: type(scope): description, e.g. 'feat(api): add task filter'")
print("Types: feat fix docs style refactor perf test build ci chore revert")
sys.exit(1)
