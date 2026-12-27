"""Public UID archive contracts, without artifact-builder fingerprints.

Run after ./gradlew build:
    python3 -m unittest discover -s tests -p 'test_uid_page_metadata.py' -v
"""

import unittest
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
OTHER_PAGES = (
    "fragment-load-more-test",
    "layout-bonita",
    "layout-without-menu",
    "page-admin-case-details",
    "page-admin-case-list",
    "page-admin-group-list",
    "page-admin-install-export-organization",
    "page-admin-process-list",
    "page-admin-profile-list",
    "page-admin-resource-list",
    "page-admin-role-list",
    "page-admin-task-details",
    "page-admin-task-list",
    "page-admin-user-list",
    "page-application-directory",
    "page-application-home",
    "page-error-403",
    "page-error-404",
    "page-error-500",
    "page-error-503",
    "page-platform-maintenance",
    "page-user-case-details",
    "page-user-case-list",
)


def archive(page):
    return ROOT / "uid-pages" / page / "build-gradle" / (page + "-10.1.0.zip")


class UIDPageMetadataTest(unittest.TestCase):
    def test_other_page_archives_have_unambiguous_runtime_entries(self):
        for name in OTHER_PAGES:
            with self.subTest(page=name), ZipFile(archive(name)) as page:
                self.assertEqual(len(page.namelist()), len(set(page.namelist())))
                self.assertTrue(page.read("resources/index.html"))
                self.assertTrue(page.read("resources/page.json"))

    def test_public_names_survive_versioned_designer_ids(self):
        # These public import names are supplied by src/resources/page.properties,
        # not generated from the versioned designer IDs.
        expected_names = {
            "page-admin-case-details": "custompage_adminCaseDetailsBonita",
            "layout-bonita": "custompage_layoutBonita",
        }
        for name, expected in expected_names.items():
            with self.subTest(page=name), ZipFile(archive(name)) as page:
                metadata = dict(
                    line.split("=", 1)
                    for line in page.read("page.properties").decode("latin-1").splitlines()
                    if "=" in line and not line.startswith(("#", "!"))
                )
                self.assertEqual(metadata["name"], expected)


if __name__ == "__main__":
    unittest.main()
