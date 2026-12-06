from __future__ import annotations

import unittest
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

import build_version_info
from version import (
    APP_DISPLAY_NAME,
    APP_NAME,
    APP_VERSION,
    BRAND_FULL_NAME,
    BRAND_NAME,
    PRODUCT_DESCRIPTION,
    RELEASE_ASSET_NAME,
    SETUP_ASSET_NAME,
    TAGLINE,
)


class BrandingTests(unittest.TestCase):
    def test_helper_build_metadata_uses_the_application_version(self) -> None:
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp:
            subprocess.run([sys.executable, str(root / "internal/src/build_version_info.py")], cwd=temp, check=True)
            props = ET.parse(Path(temp) / "build/ImageDrop.Version.props").getroot()
            self.assertEqual(props.findtext("PropertyGroup/Product"), APP_NAME)
            self.assertEqual(props.findtext("PropertyGroup/InformationalVersion"), APP_VERSION)
            self.assertEqual(props.findtext("PropertyGroup/IncludeSourceRevisionInInformationalVersion"), "false")

    def test_image_drop_does_not_reuse_original_app_identity(self) -> None:
        import watcher_support
        import ui_assets
        import version
        root = Path(__file__).resolve().parents[1]
        installer = (root / "installer" / "ImageDrop.iss").read_text(encoding="utf-8")
        self.assertIn("A170F6C4-87DD-4372-B0DB-835DDDB1A513", installer)
        self.assertNotIn("E34DE10D-0D32-4D67-8D2A-2C6C5F103A6C", installer)
        self.assertEqual(ui_assets.WINDOWS_APP_USER_MODEL_ID, "ClintRamey.ImageDrop")
        self.assertEqual(version.GITHUB_REPOSITORY, "Necropolite/image-drop")
        self.assertFalse(version.UPDATES_ENABLED)
        with patch.dict("os.environ", {}, clear=True):
            self.assertEqual(watcher_support.application_data_root(), watcher_support.pictures_folder() / "Image Drop")

    def test_disabled_release_channel_does_not_make_network_requests(self) -> None:
        from types import SimpleNamespace
        from update_ui import UpdateMixin
        with patch("update_ui.updater.check_for_update") as check:
            UpdateMixin.check_for_updates(SimpleNamespace(), silent=True)
        check.assert_not_called()

    def test_product_name_is_primary(self) -> None:
        self.assertEqual(APP_NAME, "Image Drop")
        self.assertEqual(APP_DISPLAY_NAME, APP_NAME)
        self.assertEqual(PRODUCT_DESCRIPTION, "Automatic image converter")
        self.assertEqual(SETUP_ASSET_NAME, "Image-Drop-Setup.exe")
        self.assertEqual(RELEASE_ASSET_NAME, "Image-Drop.exe")

    def test_secondary_nickname_is_preserved(self) -> None:
        self.assertEqual(BRAND_NAME, "Image Drop")
        self.assertEqual(BRAND_FULL_NAME, "Image Drop")
        self.assertEqual(TAGLINE, "Drop • Archive • Deliver")

    def test_windows_metadata_leads_with_product_name(self) -> None:
        metadata = build_version_info.render_version_info()
        self.assertIn(f"StringStruct('ProductVersion', '{APP_VERSION}')", metadata)
        self.assertIn(f"StringStruct('ProductName', '{APP_NAME}')", metadata)
        self.assertIn(f"StringStruct('FileDescription', '{APP_NAME}')", metadata)
        self.assertIn(PRODUCT_DESCRIPTION, metadata)


if __name__ == "__main__":
    unittest.main()
