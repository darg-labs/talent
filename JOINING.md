# How to add yourself

## Who can join

All four are required. An automated check tests them on every pull request, and a maintainer confirms them before merging.

1. **You have shipped work in darg-labs.** At least one of your pull requests has been merged in a public [darg-labs](https://github.com/darg-labs) repository, or you appear on the contributor wall on the [organisation profile](https://github.com/darg-labs), which credits issues and discussion threads as well as code. The wall is rebuilt every week.
2. **Your GitHub profile is complete.** It has a display name and a bio, plus at least one of: location, company, website, or a linked social account. Edit it at [github.com/settings/profile](https://github.com/settings/profile).
3. **You have a proper profile picture.** A photo or image you uploaded yourself, not GitHub's default generated pattern.
4. **Your account is in good standing** on GitHub and in our projects. It must be a personal account, not an organisation. The check looks your account up in GitHub's public user search; accounts GitHub has flagged or suspended don't appear there and can't be listed.

Not there yet? Pick a [good first issue](https://github.com/issues?q=org%3Adarg-labs%20is%3Aissue%20is%3Aopen%20no%3Aassignee%20label%3A%22good%20first%20issue%22) or a no-code [`new entry` issue](https://github.com/issues?q=org%3Adarg-labs%20is%3Aissue%20is%3Aopen%20no%3Aassignee%20label%3A%22new%20entry%22) in one of the curated lists, and come back once it has merged. The more of your work people can read, the stronger your page.

The [good first issue roundup](https://github.com/orgs/darg-labs/discussions/26) groups them by project, with a no-code section for the curated lists, and the [contributor tracks](https://github.com/orgs/darg-labs/discussions/9) say where your skills fit, from robot learning to robot safety.

Adding a page doesn't give you access to any repository or make you a member of the darg-labs organisation. Contributors are credited on the contributor wall on the [organisation profile](https://github.com/darg-labs) whether or not they have a page here, and contributor teams are separate (see [CONTRIBUTING.md](https://github.com/darg-labs/.github/blob/main/CONTRIBUTING.md#credit-and-contributor-teams)).

## Steps

1. Copy [`TEMPLATE.md`](TEMPLATE.md) to `people/<your-github-username>.md` (lower case, exactly your username).
2. Fill it in for someone deciding whether to hire you: what you can do for them, the evidence, how to reach you.
3. Open a pull request that adds only that one file. The check runs automatically; for a first-time contributor it may wait for a maintainer to start it.
4. A maintainer reviews and merges it, or asks for changes.

Keep your availability current: when you take a job or free up, open a pull request that edits your page. To leave, delete your file in a pull request.

## Rules for a page

- One page per person, and you may only add or change your own. `github:` must be your username, and the file name must match it.
- Up to 300 words, factual. No superlatives about yourself or others, no claims about clients or employers you can't share publicly, nothing confidential.
- Results stay honest: if you quote a benchmark number, say which environment or robot, how many seeds, and whether it was in simulation or on hardware, and link the file it came from.
- Links: up to three `https://` links (your site, LinkedIn, Google Scholar, a video of your robot, a booking page and so on). No email addresses or phone numbers in the page (they attract scrapers; link a contact page instead), and no referral, affiliate, tracking or shortened links.
- You may state rates or say "rates on request".
- Link at least one piece of darg-labs work you did: a merged pull request, or an issue credited on the contributor wall. The check looks for a `https://github.com/darg-labs/<repo>/pull/<n>` or `.../issues/<n>` link.

The maintainers may edit for format, decline a page, or remove one that no longer meets these rules (for example if the account is suspended or flagged by GitHub, or the availability is badly out of date).
