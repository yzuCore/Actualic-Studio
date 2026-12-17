"""Studio opens by itself: every room, with and without a bot folder."""

import asyncio
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, mock

import actualic_studio
from ecosystem.studio.launch import build

PROJECT = Path(__file__).resolve().parent


class StudioTests(TestCase):
    def test_every_room_opens_without_a_bot_folder(self):
        async def visit():
            app = build(root=PROJECT, reduced_motion=True)
            async with app.run_test(size=(140, 45)) as pilot:
                for key in "123456780":
                    await pilot.press(key)
                    await pilot.pause(0.3)
                self.assertIsNone(app.return_code)

        asyncio.run(visit())

    def test_samples_are_only_shown_when_asked_for(self):
        from ecosystem import __main__ as studio

        for argv in ([], ["--sample"]):
            with mock.patch.object(studio, "main") as opened, \
                    mock.patch.object(actualic_studio, "bot_folder", return_value=None):
                actualic_studio.main(argv)
            opened.assert_called_once_with(argv)

    def test_the_bot_folder_is_checked_and_remembered(self):
        with TemporaryDirectory() as tmp:
            folder, note = Path(tmp).resolve() / "bot", Path(tmp) / "note"
            with mock.patch.object(actualic_studio, "PREFERENCE", note):
                with self.assertRaises(ValueError):
                    actualic_studio.bot_folder(folder)
                (folder / "management").mkdir(parents=True)
                (folder / "bot.py").touch()
                self.assertEqual(actualic_studio.bot_folder(folder), folder)
                self.assertEqual(actualic_studio.bot_folder(), folder)

    def test_a_bot_folder_beside_studio_is_found_by_either_name(self):
        for name in ("Actualic", "Actualic-Bot"):
            with self.subTest(name=name), TemporaryDirectory() as tmp:
                project, bot = Path(tmp) / "Actualic-Studio", Path(tmp) / name
                (bot / "management").mkdir(parents=True)
                (bot / "bot.py").touch()
                with mock.patch.multiple(actualic_studio, PROJECT=project, PREFERENCE=project / "note"):
                    self.assertEqual(actualic_studio.bot_folder(), bot)

    def test_rehearsals_and_rules_use_the_bots_real_code(self):
        from ecosystem.simulation import laboratory
        from ecosystem.workflows import composer

        self.assertTrue(laboratory())
        self.assertTrue(composer(None))

    def test_the_launcher_runs_from_any_folder(self):
        with TemporaryDirectory() as tmp:
            done = subprocess.run([sys.executable, "-B", str(PROJECT / "actualic_studio.py"), "--help"],
                                  cwd=tmp, capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("composer", done.stdout)
