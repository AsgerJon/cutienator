"""
Ledger P258: 'glGetString' gives a text and 'QMatrix4x4.data' its numbers,
in the place of an address.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
from unittest import SkipTest, TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtGui import (  # NOQA
    QGuiApplication, QMatrix4x4, QOffscreenSurface, QOpenGLContext,
    QVector3D)
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.cute import GlMemory  # NOQA

#  GL_VENDOR, GL_RENDERER, GL_VERSION, and GL_EXTENSIONS.
NAMES, EXTENSIONS = (0x1F00, 0x1F01, 0x1F02), 0x1F03


class TestNumbersOfAMatrix(TestCase):
  """As the other matrices have it."""

  def test_data(self) -> None:
    """Column by column, a copy; a function taking memory takes it."""
    matrix = QMatrix4x4()
    matrix.translate(QVector3D(5, 6, 7))
    held = matrix.data()
    self.assertEqual(held, [
        1., 0., 0., 0., 0., 1., 0., 0., 0., 0., 1., 0., 5., 6., 7., 1.])
    self.assertEqual(matrix.constData(), held)
    matrix[0, 0] = 9.
    self.assertEqual((held[0], matrix.data()[0]), (1., 9.))
    matrix[1, 3] += 2
    self.assertEqual((matrix[1, 3], matrix(1, 3)), (8., 8.))
    self.assertEqual(matrix.map(QVector3D(1, 1, 1)), QVector3D(14, 9, 8))
    for wrong, error in (((4, 0), IndexError), ((0, -1), IndexError),
                         (3, TypeError), ((1, 2, 3), TypeError)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(error):
          matrix[wrong] = 1.
        with self.assertRaises(error):
          _ = matrix[wrong]
    with self.assertRaises(TypeError):
      matrix[0, 0] = 'one'
    self.assertEqual(QMatrix4x4(matrix.data()), matrix.transposed())


class TestTexts(TestCase):
  """The texts OpenGL keeps."""

  def test_at_an_address(self) -> None:
    """Read there; none for no address."""
    held = ctypes.create_string_buffer(b'4.6 \xc3\xa6 \xff')
    self.assertEqual(
        GlMemory._textAt(ctypes.addressof(held)), '4.6 \u00e6 \ufffd')
    self.assertIsNone(GlMemory._textAt(None))

  def test_of_opengl(self) -> None:
    """The functions of the context, and those of a version."""
    self.app = QGuiApplication.instance() or QApplication([])
    surface, context = QOffscreenSurface(), QOpenGLContext()
    surface.create()
    if not (context.create() and context.makeCurrent(surface)):
      raise SkipTest('no OpenGL here')
    self.addCleanup(context.doneCurrent)
    functions = context.functions()
    texts = [functions.glGetString(name) for name in NAMES]
    for text in texts:
      self.assertIsInstance(text, str)
    self.assertRegex(texts[2], r'\d\.\d')
    more = context.extraFunctions()
    self.assertIn(
        more.glGetStringi(EXTENSIONS, 0), [
            bytes(one).decode() for one in context.extensions()])
    from cutienator.QtOpenGL import (
        QOpenGLVersionFunctionsFactory, QOpenGLVersionProfile)
    profile = QOpenGLVersionProfile()
    profile.setVersion(2, 0)
    found = QOpenGLVersionFunctionsFactory.get(profile, context)
    if found is not None:
      self.assertEqual(found.glGetString(NAMES[2]), texts[2])
