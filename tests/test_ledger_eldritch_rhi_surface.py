"""
TestLedgerEldritchRhiSurface tests the eldritch classes written by hand
on 2026-12-14, on his order of that day: QRhi, QRhiResource,
QRhiTexture, QRhiResourceUpdateBatch and QPlatformSurface of QtGui,
which Qt declares in headers the dev tooling writes no class for and
hands out through its public functions, and 'QSurface.surfaceHandle',
which gives a QPlatformSurface. They run against the real target file of
QtGui, with a QRhi of the Null backend, which draws nothing and needs no
graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The class, the stem of its class file and of its ritual file; for a
#  class with classes written inside it, the stems of their ritual files
#  after it.
_CLASSES = (
  ('QRhi', '_q_rhi', 'q_rhi'),
  ('QRhiResource', '_q_rhi_resource', 'q_rhi_resource'),
  ('QRhiTexture', '_q_rhi_texture', 'q_rhi_texture',
   'q_rhi_texture__native_texture', 'q_rhi_texture__view_format'),
  ('QRhiResourceUpdateBatch', '_q_rhi_resource_update_batch',
   'q_rhi_resource_update_batch'),
  ('QPlatformSurface', '_q_platform_surface', 'q_platform_surface'),
)


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtGui import QGuiApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestLedgerEldritchRhiSurface(BaseTest):
  """QRhi, its texture and batch, and QPlatformSurface, by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and a QRhi of the Null backend."""
    from cutienator.QtGui import QRhi
    cls.app = _app()
    cls.rhi = QRhi.create(QRhi.Implementation.Null, None)

  @classmethod
  def tearDownClass(cls) -> None:
    """Lets go of the QRhi before the application."""
    cls.rhi = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_program_cannot_make_one(self) -> None:
    """Each of the five is in the package of QtGui and is eldritch:
    calling the class raises EldritchError."""
    import cutienator.QtGui as QtGui
    from cutienator.cute import EldritchError
    for name, *_ in _CLASSES:
      cls = getattr(QtGui, name)
      self.assertEqual(cls.__qt_class__, name)
      with self.assertRaises(EldritchError, msg=name):
        cls()

  def test_every_ritual_named_has_a_sigil(self) -> None:
    """Every ritual a class file names is written in its ritual file
    and listed in the sigil file beside it."""
    import cutienator.QtGui as QtGui
    import cutienator.occult as occult
    folder = os.path.join(
        os.path.dirname(occult.__file__), 'rituals', 'QtGuiRituals')
    sigils, written = {}, ''
    for _, __, *stems in (
        *_CLASSES, ('', '', 'q_surface', 'cute_devices')):
      for stem in stems:
        with open(os.path.join(folder, '%s.json' % stem)) as file:
          sigils.update(json.load(file)['sigils'])
        with open(os.path.join(folder, '%s.cpp' % stem)) as file:
          written += file.read()
    count = 0
    for _, stem, *__ in (*_CLASSES, ('', '_q_surface', '')):
      path = os.path.join(os.path.dirname(QtGui.__file__), '%s.py' % stem)
      with open(path) as file:
        named = re.findall(r"'(ritual_cute_\w+)'", file.read())
      for ritual in named:
        count += 1
        self.assertIn(ritual, sigils, stem)
        self.assertIn('%s(' % ritual, written, stem)
    #  63 when the five classes were written; more since, as functions
    #  that give or take newer classes are added to them.
    self.assertGreaterEqual(count, 63)

  def test_the_enums_are_as_qt_has_them(self) -> None:
    """The first and the last name of each enum have Qt's numbers."""
    from cutienator.QtGui import QRhi, QRhiResource, QRhiTexture
    self.assertEqual(QRhi.Implementation.D3D12.value, 5)
    self.assertEqual(QRhi.Feature.MultisampleTexture.value, 1)
    self.assertEqual(QRhi.Feature.ShaderDrawParameters.value, 53)
    self.assertEqual(QRhi.ResourceLimit.ShadingRateImageTileSize.value, 15)
    self.assertEqual(QRhi.FrameOpResult.FrameOpDeviceLost.value, 3)
    self.assertEqual(QRhi.Flag.SuppressSmokeTestWarnings.value, 16)
    self.assertEqual(QRhiResource.Type.ShadingRateMap.value, 12)
    self.assertEqual(QRhiTexture.Format.ASTC_12x12.value, 49)
    self.assertEqual(QRhiTexture.Flag.UsedAsShadingRateMap.value, 0x4000)
    self.assertEqual(QRhi.MAX_MIP_LEVELS, 16)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhi   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_rhi_of_the_null_backend(self) -> None:
    """'create' gives a QRhi that answers what Qt's Null backend
    answers."""
    from cutienator.QtCore import QSize, QThread
    from cutienator.QtGui import QMatrix4x4, QRhi
    rhi = self.rhi
    self.assertIsInstance(rhi, QRhi)
    self.assertIs(rhi.backend(), QRhi.Implementation.Null)
    self.assertEqual(rhi.backendName(), 'Null')
    self.assertEqual(QRhi.backendName(QRhi.Implementation.Vulkan), 'Vulkan')
    self.assertIs(rhi.thread(), QThread.currentThread())
    self.assertFalse(rhi.isRecordingFrame())
    self.assertFalse(rhi.isDeviceLost())
    self.assertIsInstance(rhi.isYUpInNDC(), bool)
    self.assertIsInstance(rhi.isYUpInFramebuffer(), bool)
    self.assertIsInstance(rhi.isClipDepthZeroToOne(), bool)
    self.assertTrue(rhi.isFeatureSupported(QRhi.Feature.Compute))
    limit = rhi.resourceLimit(QRhi.ResourceLimit.TextureSizeMax)
    self.assertGreater(limit, 1024)
    self.assertEqual(rhi.ubufAligned(5), rhi.ubufAlignment())
    self.assertEqual([*rhi.supportedSampleCounts()], [1])
    self.assertIsInstance(rhi.clipSpaceCorrMatrix(), QMatrix4x4)
    self.assertEqual(rhi.pipelineCacheData().size(), 0)
    self.assertIs(rhi.finish(), QRhi.FrameOpResult.FrameOpSuccess)
    self.assertIsNone(rhi.releaseCachedResources())
    self.assertEqual(QRhi.mipLevelsForSize(QSize(64, 64)), 7)
    small = QRhi.sizeForMipLevel(2, QSize(64, 32))
    self.assertEqual((small.width(), small.height()), (16, 8))

  def test_a_backend_wants_its_parameters(self) -> None:
    """'create' for a backend that draws refuses None for its parameters.
    Every backend is there since 2026-12-15; see
    'test_ledger_eldritch_create' and 'test_ledger_eldritch_platform'."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtGui import QRhi
    with self.assertRaises(TypeException):
      QRhi.create(QRhi.Implementation.Vulkan, None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhiTexture and QRhiResource   # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_texture(self) -> None:
    """A texture the QRhi made has what it was made with, takes new
    values, is made on 'create()' and knows its QRhi."""
    from cutienator.QtCore import QByteArray, QSize
    from cutienator.QtGui import QRhiResource, QRhiTexture
    Format, Flag = QRhiTexture.Format, QRhiTexture.Flag
    texture = self.rhi.newTexture(Format.RGBA8, QSize(64, 48))
    self.assertIs(type(texture), QRhiTexture)
    self.assertIs(texture.format(), Format.RGBA8)
    size = texture.pixelSize()
    self.assertEqual((size.width(), size.height()), (64, 48))
    self.assertEqual(texture.sampleCount(), 1)
    self.assertEqual(texture.flags().value, 0)
    self.assertIs(texture.resourceType(), QRhiResource.Type.Texture)
    self.assertIs(texture.rhi(), self.rhi)
    self.assertGreater(texture.globalResourceId(), 0)
    self.assertTrue(texture.create())
    texture.setName(QByteArray(b'mine'))
    self.assertEqual(texture.name().size(), 4)
    texture.setFormat(Format.R8)
    texture.setPixelSize(QSize(8, 4))
    texture.setFlags(Flag.MipMapped | Flag.UsedWithGenerateMips)
    texture.setSampleCount(1)
    self.assertIs(texture.format(), Format.R8)
    self.assertEqual(texture.pixelSize().width(), 8)
    self.assertEqual(texture.flags().value, 0x48)
    self.assertTrue(self.rhi.isTextureFormatSupported(Format.R8))
    self.assertTrue(self.rhi.isTextureFormatSupported(
        Format.R8, Flag.MipMapped))
    texture.destroy()
    texture.deleteLater()

  def test_textures_of_three_dimensions_and_arrays(self) -> None:
    """The other forms of 'newTexture', and 'newTextureArray'."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    Format, Flag = QRhiTexture.Format, QRhiTexture.Flag
    deep = self.rhi.newTexture(
        Format.R8, 4, 4, 5, 1, Flag.ThreeDimensional)
    self.assertEqual(deep.depth(), 5)
    self.assertEqual(deep.flags().value, Flag.ThreeDimensional.value)
    deep.setDepth(2)
    self.assertEqual(deep.depth(), 2)
    array = self.rhi.newTextureArray(Format.R8, 3, QSize(8, 8))
    self.assertEqual(array.arraySize(), 3)
    array.setArraySize(4)
    array.setArrayRange(1, 2)
    self.assertEqual(
        (array.arraySize(), array.arrayRangeStart(),
         array.arrayRangeLength()), (4, 1, 2))
    deep.deleteLater()
    array.deleteLater()

  def test_a_texture_qt_has_removed_refuses_calls(self) -> None:
    """After 'deleteLater()' the cute texture holds nothing."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QRhiTexture
    texture = self.rhi.newTexture(QRhiTexture.Format.RGBA8, QSize(2, 2))
    texture.deleteLater()
    with self.assertRaises(RuntimeError):
      texture.format()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRhiResourceUpdateBatch  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_batch(self) -> None:
    """The QRhi hands out batches, which take an image for a texture, a
    copy and the making of mip levels, and go back unused."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QImage, QRhiResourceUpdateBatch
    from cutienator.QtGui import QRhiTexture
    Format, Flag = QRhiTexture.Format, QRhiTexture.Flag
    first = self.rhi.newTexture(
        Format.RGBA8, QSize(16, 16), 1,
        Flag.MipMapped | Flag.UsedWithGenerateMips)
    second = self.rhi.newTexture(Format.RGBA8, QSize(16, 16))
    self.assertTrue(first.create())
    self.assertTrue(second.create())
    batch = self.rhi.nextResourceUpdateBatch()
    self.assertIs(type(batch), QRhiResourceUpdateBatch)
    self.assertIsInstance(batch.hasOptimalCapacity(), bool)
    image = QImage(16, 16, QImage.Format.Format_RGBA8888)
    self.assertIsNone(batch.uploadTexture(first, image))
    self.assertIsNone(batch.generateMips(first))
    self.assertIsNone(batch.copyTexture(second, first))
    other = self.rhi.nextResourceUpdateBatch()
    self.assertIsNone(batch.merge(other))
    other.release()
    batch.release()
    first.deleteLater()
    second.deleteLater()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QPlatformSurface   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_window_hands_out_its_platform_surface(self) -> None:
    """'surfaceHandle' of a QWindow gives nothing before 'create()' and
    its QPlatformSurface after, a QPlatformWindow; so does a
    QOffscreenSurface, one of either class built on QPlatformSurface."""
    from cutienator.QtGui import QOffscreenSurface, QPlatformSurface
    from cutienator.QtGui import QPlatformWindow, QSurfaceFormat, QWindow
    window = QWindow()
    self.assertIsNone(window.surfaceHandle())
    window.create()
    handle = window.surfaceHandle()
    self.assertIs(type(handle), QPlatformWindow)
    self.assertIsInstance(handle.format(), QSurfaceFormat)
    self.assertIs(handle.surface(), window)
    self.assertIs(window.surfaceHandle(), handle)
    offscreen = QOffscreenSurface()
    offscreen.create()
    self.assertIsInstance(offscreen.surfaceHandle(), QPlatformSurface)

  def test_a_class_of_a_program_gives_one_back(self) -> None:
    """Qt asks a class of a program built on QSurface for its
    QPlatformSurface and gets what its 'surfaceHandle' gives; a class
    that writes none gives nothing."""
    from cutienator.QtCore import QSize
    from cutienator.QtGui import QSurface, QSurfaceFormat, QWindow
    from cutienator.occult import Rituals

    class Plain(QSurface):
      """A surface of a program that writes no 'surfaceHandle'."""

      def __init__(self) -> None:
        """A surface of the class of windows."""
        QSurface.__init__(self, QSurface.SurfaceClass.Window)

      def format(self) -> Any:
        """The format Qt starts from."""
        return QSurfaceFormat()

      def surfaceType(self) -> Any:
        """Drawn by the painter."""
        return QSurface.SurfaceType.RasterSurface

      def size(self) -> Any:
        """Three by four."""
        return QSize(3, 4)

    class Mine(Plain):
      """A surface of a program that draws through a window."""

      window = None

      def surfaceHandle(self) -> Any:
        """The platform surface of the window."""
        return self.window.surfaceHandle()

    window = QWindow()
    window.create()
    mine = Mine()
    mine.window = window
    handle = window.surfaceHandle()
    self.assertIs(mine.surfaceHandle(), handle)
    given = Rituals.callFrom(
        'QtGui', 'ritual_cute_surface_surface_handle',
        mine.uglySide.getAddress())
    self.assertEqual(given, handle.uglySide.getAddress())
    plain = Plain()
    self.assertIsNone(plain.surfaceHandle())
    self.assertFalse(Rituals.callFrom(
        'QtGui', 'ritual_cute_surface_surface_handle',
        plain.uglySide.getAddress()))
