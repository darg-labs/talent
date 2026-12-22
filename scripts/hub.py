"""Settings for this hub: the organisation whose work qualifies, its maintainers and its contributor wall."""

ORG = "darg-labs"
MAINTAINERS = {"dipankar"}

# The organisation profile README with the contributor wall (built by darg-labs/.github's
# scripts/contributors.py). Someone on the wall has credited work in the organisation (an issue, a
# discussion thread or a commit) even without a merged pull request, and qualifies too.
WALL_URL = f"https://raw.githubusercontent.com/{ORG}/.github/main/profile/README.md"

# Extra page rules: (regular expression, message, an example the tests expect it to catch).
EXTRA_RULES: list[tuple[str, str, str]] = []
