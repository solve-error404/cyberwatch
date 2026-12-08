# Release checklist

## Before publishing
- [ ] Confirm README, CHANGELOG, and `pyproject.toml` all identify version 0.1.0.
- [ ] Install the project in a clean virtual environment.
- [ ] Run `pytest -q` and review the output.
- [ ] Confirm every supported Python CI matrix job is green.
- [ ] Confirm the utility remains read-only and accurately documents procfs/permission limitations.
- [ ] Confirm no credentials, personal data, or unrelated system snapshots are committed.
- [ ] Confirm All Rights Reserved notices remain intact.

## Publish
- [ ] Create tag `v0.1.0`.
- [ ] Create GitHub Release titled `CyberWatch v0.1.0 — Initial MVP`.
- [ ] Use `RELEASE_NOTES_v0.1.0.md` as the release description.
- [ ] Attach no binaries unless they have been built and independently verified.

## After publishing
- [ ] Verify the release page and tag.
- [ ] Verify README release links and CI badge.
- [ ] Record follow-up fixes in CHANGELOG.

Do not publish a package to a public registry without a separate licensing and distribution decision. The project is marked All Rights Reserved; no public reuse license is granted.
