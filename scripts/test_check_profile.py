from pathlib import Path
import shutil
import tempfile
import unittest

if __package__:
    from . import check_profile as profile
else:
    import check_profile as profile


class ProfileTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.assets = self.root / "profile/assets"
        self.assets.mkdir(parents=True)
        for name in ("mrgreen.svg", "mrgreen-avatar.png"):
            shutil.copyfile(profile.ROOT / "profile/assets" / name, self.assets / name)
        for page in profile.PAGES:
            (self.root / page).write_text("# MrGreen\n[Inicio](#mrgreen)\n", encoding="utf-8")

    def test_destinations(self):
        page = self.root / "profile/README.md"
        page.write_text('[EN](README.en.md) <img src="assets/mrgreen.svg"> [Web](https://mrgreen.sh/)')
        self.assertEqual(profile.check(self.root), 5)
        for bad in ('<img src="assets/missing.svg">', "[Missing](../../outside.md)",
                    "[Repo](https://github.com/mrgreen-hq/private)",
                    "https://github.com/mrgreen-hq/bloodcode/%2e%2e/private",
                    '<img src="https://raw.githubusercontent.com/mrgreen-hq/private/main/image.png">',
                    "[Logo](https://raw.githubusercontent.com/mrgreen-hq/.github/main/missing.svg)",
                    "[Web](https://mrgreen.sh.example.org/)"):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "profile/README.md, línea 2"):
                page.write_text("# MrGreen\n" + bad, encoding="utf-8")
                profile.check(self.root)

    def test_identity(self):
        for name in ("mrgreen-avatar.png", "mrgreen.svg"):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, name):
                image = self.assets / name
                image.write_bytes(image.read_bytes()[:-1])
                profile.check(self.root)
            shutil.copyfile(profile.ROOT / "profile/assets" / name, self.assets / name)
