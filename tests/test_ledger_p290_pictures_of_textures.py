"""
TestPicturesOfTextures tests that a picture a program makes for a texture of
Qt 3D is used only where it has the bytes its numbers make.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QByteArray, qInstallMessageHandler  # NOQA
from cutienator.QtGui import QImage  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA


class TestPicturesOfTextures(BaseTest):
  """The ledger's P290."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'Qt3DRender' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('Qt3DRender is not here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _picture(size: int, **changes: Any) -> Any:
    """A picture of eight by four points of four bytes, with 'size' bytes,
    after what is to be changed."""
    from cutienator.Qt3DRender import QTextureImageData
    from cutienator.QtOpenGL import QOpenGLTexture
    one = QTextureImageData()
    said = dict(
        Width=8, Height=4, Depth=1, Layers=1, Faces=1, MipLevels=1,
        PixelFormat=QOpenGLTexture.PixelFormat.RGBA,
        PixelType=QOpenGLTexture.PixelType.UInt8)
    said.update(changes)
    for name, value in said.items():
      getattr(one, 'set%s' % name)(value)
    one.setData(QByteArray(bytes(size)), 4, False)
    return one

  def _cases(self) -> Any:
    """How many bytes are enough, and what is said of the picture."""
    from cutienator.QtOpenGL import QOpenGLTexture
    kinds, forms = QOpenGLTexture.PixelType, QOpenGLTexture.PixelFormat
    return (
        (128, {}), (256, dict(Depth=2)), (32, dict(PixelFormat=forms.Red)),
        (96, dict(PixelFormat=forms.RGB)),
        (64, dict(PixelFormat=forms.RG)),
        (512, dict(PixelType=kinds.Float32)),
        (256, dict(PixelType=kinds.UInt16)),
        (64, dict(PixelType=kinds.UInt16_R5G6B5)),
        (128, dict(PixelType=kinds.UInt32_RGB10A2)),
        (16, dict(Width=1, Height=4)))

  def test_an_update(self) -> None:
    """Refused where one byte is missing."""
    from cutienator.Qt3DRender import QTextureDataUpdate
    for size, changes in (*self._cases(), (384, dict(Layers=3))):
      with self.subTest(size=size, changes=str(changes)):
        update = QTextureDataUpdate()
        update.setData(self._picture(size + 5, **changes))
        update.setData(self._picture(size, **changes))
        with self.assertRaises(ValueError):
          update.setData(self._picture(size - 1, **changes))
        self.assertEqual(update.data().width(), changes.get('Width', 8))
    update.setData(None)
    self.assertIsNone(update.data())

  def test_what_says_no_size(self) -> None:
    """Nothing is known of it here, and one of a QImage has all."""
    from cutienator.Qt3DRender import QTextureDataUpdate, QTextureImageData
    update = QTextureDataUpdate()
    update.setData(QTextureImageData())
    picture = QTextureImageData()
    picture.setImage(QImage(7, 5, QImage.Format.Format_RGBA8888))
    update.setData(picture)
    self.assertEqual(update.data().width(), 7)

  def test_a_generator(self) -> None:
    """What it gives is no picture then, and Qt is told so."""
    from cutienator.Qt3DRender import QTextureImageDataGenerator
    given, said = [], []

    class Generator(QTextureImageDataGenerator):
      """Gives what is asked for."""

      def id(self) -> int:
        """Tells one kind from another."""
        return 290

      def __call__(self) -> Any:
        """Called by Qt."""
        return given[-1]

    def hears(kind: Any, context: Any, text: str) -> None:
      """Notes what Qt says."""
      if 'fewer bytes' in text:
        said.append(text)

    generator = Generator()
    ritual = 'ritual_ZN10Qt3DRender26QTextureImageDataGeneratorclEv'
    before = qInstallMessageHandler(hears)
    self.addCleanup(qInstallMessageHandler, before)
    for size, changes in self._cases():
      with self.subTest(size=size, changes=str(changes)):
        for much, count in ((size, 0), (size - 1, 1)):
          del said[:]
          given.append(self._picture(much, **changes))
          self.assertTrue(generator.uglySide.call(ritual))
          self.assertEqual(len(said), count)


if __name__ == '__main__':
  unittest.main()
