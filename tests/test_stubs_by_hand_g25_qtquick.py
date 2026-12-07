"""
TestStubsByHandG25QtQuick tests the functions of QtQuick taking or
giving handles and enums of Vulkan, written by hand on 2026-12-06 in the
place of their stubs: 'QQuickRenderTarget.fromVulkanImage' and
'QNativeInterface.QSGVulkanTexture' ('fromNative', 'nativeImage',
'nativeImageLayout'). A handle is its whole number, an enum its number.
They run against the real target files, on the rituals RitualGenerator
wrote; where the Qt of the machine has no Vulkan, the target file has no
such ritual and the check is skipped, saying so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable

#  Numbers of Vulkan used below, as vulkan_core.h has them.
VK_IMAGE_LAYOUT_UNDEFINED = 0
VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL = 2
VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL = 5
VK_FORMAT_R8G8B8A8_UNORM = 37
VK_FORMAT_R8G8B8A8_SRGB = 43


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestStubsByHandG25QtQuick(BaseTest):
  """Handles and enums of Vulkan as numbers, in QtQuick."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QQuickWindow wants."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs a ritual the target files here lack: %s'
                    % str(missing)[:120])

  def test_render_target_from_vulkan_image(self) -> None:
    """The first form, with the sample count left out and given."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import (QQuickRenderTarget,
                                    QQuickRenderTargetPrivate)
    Type = QQuickRenderTargetPrivate.Type
    target = self._orSkip(lambda: QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(64, 32)))
    self.assertFalse(target.isNull())
    self.assertEqual(target.d.type, Type.NativeTexture)
    self.assertEqual(target.d.pixelSize, QSize(64, 32))
    self.assertEqual(target.d.sampleCount, 1)
    four = QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(64, 32), 4)
    self.assertEqual(four.d.sampleCount, 4)
    #  Qt compares the handle and the layout: the numbers crossed.
    same = QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(64, 32))
    self.assertTrue(target == same)
    other = QQuickRenderTarget.fromVulkanImage(
        0x1235, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(64, 32))
    self.assertTrue(target != other)
    otherLayout = QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL, QSize(64, 32))
    self.assertTrue(target != otherLayout)
    #  The largest handle, and the one Qt reads as no image.
    top = QQuickRenderTarget.fromVulkanImage(
        2 ** 64 - 1, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(8, 8))
    self.assertFalse(top.isNull())
    self.assertTrue(top != QQuickRenderTarget.fromVulkanImage(
        2 ** 63, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(8, 8)))
    none = QQuickRenderTarget.fromVulkanImage(
        0, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(8, 8))
    self.assertTrue(none.isNull())
    empty = QQuickRenderTarget.fromVulkanImage(
        0x1234, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(0, 8))
    self.assertTrue(empty.isNull())

  def test_render_target_with_format(self) -> None:
    """The second form: the format is a number Qt reads."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import QQuickRenderTarget
    unorm = self._orSkip(lambda: QQuickRenderTarget.fromVulkanImage(
        0x99, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
        VK_FORMAT_R8G8B8A8_UNORM, QSize(16, 16)))
    self.assertFalse(unorm.isNull())
    srgb = QQuickRenderTarget.fromVulkanImage(
        0x99, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
        VK_FORMAT_R8G8B8A8_SRGB, QSize(16, 16), 2)
    self.assertEqual(srgb.d.sampleCount, 2)
    #  sRGB is a flag of Qt's format: the two differ.
    self.assertTrue(unorm != srgb)
    #  The first form takes its format to be R8G8B8A8_UNORM.
    plain = QQuickRenderTarget.fromVulkanImage(
        0x99, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL, QSize(16, 16))
    self.assertTrue(plain == unorm)

  def test_render_target_full_form(self) -> None:
    """The third form: the view format, the layers and the flags."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import (QQuickRenderTarget,
                                    QQuickRenderTargetPrivate)
    Type = QQuickRenderTargetPrivate.Type
    Flag = QQuickRenderTarget.Flag
    one = self._orSkip(lambda: QQuickRenderTarget.fromVulkanImage(
        0x77, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
        VK_FORMAT_R8G8B8A8_SRGB, VK_FORMAT_R8G8B8A8_UNORM, QSize(32, 32),
        4, 1, Flag.MultisampleResolve))
    self.assertEqual(one.d.type, Type.NativeTexture)
    self.assertTrue(one.d.multisampleResolve)
    self.assertEqual(one.d.sampleCount, 4)
    two = QQuickRenderTarget.fromVulkanImage(
        0x77, VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
        VK_FORMAT_R8G8B8A8_UNORM, VK_FORMAT_R8G8B8A8_UNORM, QSize(32, 32),
        1, 2, QQuickRenderTarget.Flags())
    self.assertEqual(two.d.type, Type.NativeTextureArray)
    self.assertFalse(two.d.multisampleResolve)

  def test_render_target_refusals(self) -> None:
    """Numbers out of range and wrong types never reach C++."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import QQuickRenderTarget
    make = QQuickRenderTarget.fromVulkanImage
    layout = VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL
    with self.assertRaises(OverflowError):
      make(-1, layout, QSize(8, 8))
    with self.assertRaises(OverflowError):
      make(2 ** 64, layout, QSize(8, 8))
    with self.assertRaises(OverflowError):
      make(1, 2 ** 31, QSize(8, 8))
    with self.assertRaises(OverflowError):
      make(1, layout, -2 ** 31 - 1, QSize(8, 8))
    with self.assertRaises(OverflowError):
      make(1, layout, QSize(8, 8), 2 ** 31)
    with self.assertRaises(OverflowError):
      make(1, layout, 37, 2 ** 40, QSize(8, 8), 1, 1,
           QQuickRenderTarget.Flags())
    with self.assertRaises(OverflowError):
      make(1, layout, 37, 37, QSize(8, 8), 1, 2 ** 31,
           QQuickRenderTarget.Flags())
    #  worktoy casts a float that is a whole number, as everywhere.
    with self.assertRaises(TypeError):
      make(1.5, layout, QSize(8, 8))
    with self.assertRaises(TypeError):
      make(None, layout, QSize(8, 8))
    with self.assertRaises(TypeError):
      make(1, layout, (8, 8))

  def test_vulkan_texture_of_a_texture(self) -> None:
    """The native interface of a texture with no image gives Qt's
    VK_NULL_HANDLE and VK_IMAGE_LAYOUT_UNDEFINED, as numbers."""
    from cutienator.QtQuick import QNativeInterface, QSGPlainTexture
    texture = QSGPlainTexture()
    vulkan = self._orSkip(lambda: texture.nativeInterface(
        QNativeInterface.QSGVulkanTexture))
    self.assertIsNotNone(vulkan)
    image = self._orSkip(vulkan.nativeImage)
    self.assertIsInstance(image, int)
    self.assertEqual(image, 0)
    self.assertEqual(vulkan.nativeImageLayout(), VK_IMAGE_LAYOUT_UNDEFINED)

  def test_vulkan_texture_from_native(self) -> None:
    """A window whose scene graph is not made yet gives no texture, as
    Qt says; what Qt cannot take is refused before C++."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import QNativeInterface, QQuickWindow
    fromNative = QNativeInterface.QSGVulkanTexture.fromNative
    window = QQuickWindow()
    layout = VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL
    got = self._orSkip(
        lambda: fromNative(0x42, layout, window, QSize(16, 16)))
    self.assertIsNone(got)
    options = QQuickWindow.CreateTextureOption
    self.assertIsNone(fromNative(
        0x42, layout, window, QSize(16, 16),
        options.TextureHasAlphaChannel | options.TextureHasMipmaps))
    self.assertIsNone(fromNative(
        2 ** 64 - 1, layout, window, QSize(16, 16),
        QQuickWindow.CreateTextureOptions()))
    with self.assertRaises(TypeError):
      fromNative(0x42, layout, None, QSize(16, 16))
    with self.assertRaises(TypeError):
      fromNative(0x42, layout, window, (16, 16))
    with self.assertRaises(TypeError):
      fromNative(0x42, layout, window, QSize(16, 16), 1)
    with self.assertRaises(TypeError):
      fromNative(0x42, layout, window, QSize(16, 16), None)
    with self.assertRaises(TypeError):
      fromNative(None, layout, window, QSize(16, 16))
    with self.assertRaises(OverflowError):
      fromNative(-1, layout, window, QSize(16, 16))
    with self.assertRaises(OverflowError):
      fromNative(2 ** 64, layout, window, QSize(16, 16))
    with self.assertRaises(OverflowError):
      fromNative(0x42, 2 ** 31, window, QSize(16, 16))
