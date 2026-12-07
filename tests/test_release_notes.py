import unittest

from scripts.extract_release_notes import ReleaseNotesError, extract_release_notes


class ReleaseNotesTests(unittest.TestCase):
    def test_extracts_only_the_requested_version_section(self):
        changelog = """# Changelog

## [Unreleased]

### Added
- Work in progress

## [1.2.0] - 2026-12-07

### Added
- New dashboard feature

### Fixed
- Corrected data loading

## [1.1.0] - 2026-11-01

- Previous release
"""
        notes = extract_release_notes(changelog, "1.2.0")
        self.assertIn("New dashboard feature", notes)
        self.assertIn("Corrected data loading", notes)
        self.assertNotIn("Work in progress", notes)
        self.assertNotIn("Previous release", notes)

    def test_rejects_missing_version_section(self):
        with self.assertRaisesRegex(ReleaseNotesError, "no .* release section"):
            extract_release_notes("# Changelog\n\n## [Unreleased]\n", "1.0.0")

    def test_rejects_empty_release_section(self):
        changelog = "## [1.0.0] - 2026-12-07\n\n## [Unreleased]\n"
        with self.assertRaisesRegex(ReleaseNotesError, "is empty"):
            extract_release_notes(changelog, "1.0.0")

    def test_rejects_duplicate_release_sections(self):
        changelog = (
            "## [1.0.0] - 2026-12-07\n\nFirst\n\n"
            "## [1.0.0] - 2026-12-08\n\nSecond\n"
        )
        with self.assertRaisesRegex(ReleaseNotesError, "duplicate"):
            extract_release_notes(changelog, "1.0.0")

    def test_rejects_invalid_semver_and_date(self):
        with self.assertRaisesRegex(ReleaseNotesError, "Semantic Version"):
            extract_release_notes("## [Unreleased]\n", "v1.0")
        with self.assertRaisesRegex(ReleaseNotesError, "Semantic Version"):
            extract_release_notes("## [Unreleased]\n", "1.0.0-01")
        with self.assertRaisesRegex(ReleaseNotesError, "Invalid release date"):
            extract_release_notes("## [1.0.0] - 2026-02-30\n\nNotes\n", "1.0.0")


if __name__ == "__main__":
    unittest.main()
