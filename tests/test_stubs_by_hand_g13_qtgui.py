"""
TestStubsByHandG13QtGui tests the stubs of QtGui written by hand on
2026-12-06 (group g13): 'QRegion.rects', 'QOpenGLFunctionsPrivate.init',
'QPointerEvent.passiveGrabbers',
'QNativeInterface.Private.QWaylandWindow._surfaceRole',
'QRhiScissor.scissor', 'QRhiViewport.viewport',
'QShaderDescription.computeShaderLocalSize' and
'QQuaternion.eulerAngles'. They run against the real target files.
Where a check stands on a ritual the target files here do not have yet
(one written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestStubsByHandG13QtGui(BaseTest):
  """The stubs of QtGui of group g13, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which events and contexts want."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def test_scissor(self) -> None:
    """The four numbers of a scissor, as a list of Python's own."""
    from cutienator.QtGui import QRhiScissor
    scissor = QRhiScissor(1, 2, 3, 4)
    found = scissor.scissor()
    self.assertIsInstance(found, list)
    self.assertEqual(found, [1, 2, 3, 4])
    found[0] = 99
    self.assertEqual(scissor.scissor(), [1, 2, 3, 4])
    self.assertEqual(QRhiScissor().scissor(), [0, 0, 0, 0])
    edge = QRhiScissor(-2 ** 31, 2 ** 31 - 1, 0, -1)
    self.assertEqual(edge.scissor(), [-2 ** 31, 2 ** 31 - 1, 0, -1])
    scissor.setScissor(5, 6, 7, 8)
    x, y, w, h = scissor.scissor()
    self.assertEqual((x, y, w, h), (5, 6, 7, 8))

  def test_viewport(self) -> None:
    """The four numbers of a viewport, each as C's 'float' holds it."""
    from cutienator.QtGui import QRhiViewport
    viewport = QRhiViewport(0.5, 2.0, 3.0, 4.0)
    found = viewport.viewport()
    self.assertIsInstance(found, list)
    self.assertEqual(found, [0.5, 2.0, 3.0, 4.0])
    tenth = QRhiViewport(0.1, -1.0, 1e30, 0.0).viewport()
    self.assertEqual(tenth[0], ctypes.c_float(0.1).value)
    self.assertEqual(tenth[1:], [-1.0, ctypes.c_float(1e30).value, 0.0])
    self.assertEqual(QRhiViewport().viewport(), [0.0, 0.0, 0.0, 0.0])
    viewport.setViewport(1.0, 2.0, 3.0, 4.0)
    self.assertEqual(viewport.viewport(), [1.0, 2.0, 3.0, 4.0])

  def test_compute_shader_local_size(self) -> None:
    """The three numbers of the local size, all 0 for a description of
    no compute shader."""
    from cutienator.QtGui import QShaderDescription
    found = QShaderDescription().computeShaderLocalSize()
    self.assertIsInstance(found, list)
    self.assertEqual(found, [0, 0, 0])

  def test_rects(self) -> None:
    """The rectangles of a region, each a copy of Python's own."""
    from cutienator.QtCore import QRect
    from cutienator.QtGui import QRegion
    self.assertEqual(QRegion().rects(), [])
    region = QRegion(QRect(0, 0, 10, 10)) | QRegion(QRect(20, 20, 5, 5))
    found = self._orSkip(region.rects)
    self.assertIsInstance(found, list)
    self.assertEqual(len(found), region.rectCount())
    self.assertEqual(found, [QRect(0, 0, 10, 10), QRect(20, 20, 5, 5)])
    found[0].setWidth(1)
    self.assertEqual(region.rects()[0], QRect(0, 0, 10, 10))
    region -= QRegion(QRect(20, 20, 5, 5))
    self.assertEqual(region.rects(), [QRect(0, 0, 10, 10)])
    self.assertEqual(found[1], QRect(20, 20, 5, 5))

  def test_euler_angles(self) -> None:
    """The Euler angles of a rotation, as Qt's 'getEulerAngles' gives
    them."""
    from cutienator.QtGui import QQuaternion
    rotation = QQuaternion.fromEulerAngles(10.0, 20.0, 30.0)
    found = self._orSkip(rotation.eulerAngles)
    self.assertIsInstance(found, tuple)
    self.assertEqual(found, rotation.getEulerAngles())
    pitch, yaw, roll = found
    self.assertAlmostEqual(pitch, 10.0, places=4)
    self.assertAlmostEqual(yaw, 20.0, places=4)
    self.assertAlmostEqual(roll, 30.0, places=4)
    self.assertEqual(QQuaternion().eulerAngles(), (0.0, 0.0, 0.0))

  def test_passive_grabbers(self) -> None:
    """The passive grabbers of a point, None for one that is gone."""
    from cutienator.QtCore import (QCoreApplication, QEvent, QObject,
                                   QPointF, Qt)
    from cutienator.QtGui import QMouseEvent
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress, QPointF(1, 1), QPointF(1, 1),
        Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    point = event.point(0)
    none = self._orSkip(lambda: event.passiveGrabbers(point))
    self.assertEqual(len(none), 0)
    first, second = QObject(), QObject()
    self.assertTrue(event.addPassiveGrabber(point, first))
    self.assertTrue(event.addPassiveGrabber(point, second))
    found = event.passiveGrabbers(point)
    self.assertEqual(len(found), 2)
    self.assertIs(found[0], first)
    self.assertIs(found[1], second)
    second.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    after = event.passiveGrabbers(point)
    self.assertIs(after[0], first)
    self.assertIsNone(after[1])
    with self.assertRaises(TypeError):
      event.passiveGrabbers(None)

  def test_open_gl_functions_private_init(self) -> None:
    """Every one of the 144 functions filled from a context, nothing
    from one that is not created, and nothing written after them."""
    from cutienator.QtCore import QObject
    from cutienator.QtGui import QOpenGLContext, QOpenGLFunctionsPrivate
    from worktoy.waitaminute import TypeException
    memory = (ctypes.c_void_p * 200)(*([1] * 200))
    functions = QOpenGLFunctionsPrivate._cuteAt(ctypes.addressof(memory))
    context = QOpenGLContext()
    self._orSkip(lambda: functions.init(context))
    self.assertEqual([memory[i] for i in range(144)], [None] * 144)
    self.assertEqual([memory[i] for i in range(144, 200)], [1] * 56)
    with self.assertRaises(TypeException):
      functions.init(None)
    with self.assertRaises(TypeException):
      functions.init(QObject())

  def test_surface_role(self) -> None:
    """A cute function of its own, on a ritual of the sigil files: a
    window of Wayland is not to be had where the tests run."""
    from cutienator.occult import Rituals
    from cutienator.QtGui import QNativeInterface
    window = QNativeInterface.Private.QWaylandWindow
    self.assertNotIsInstance(window.__dict__['_surfaceRole'], staticmethod)
    self.assertIn('ritual_cute_surface_role_held',
                  Rituals.getSigils('QtGui'))

  def test_d_pointers_stay(self) -> None:
    """Qt's pointers to its own inner data stay stubs."""
    from cutienator.QtGui import QBrush, QPen, QPicture, QPixmap
    for cls in (QBrush, QPen, QPicture, QPixmap):
      with self.assertRaises(NotImplementedError):
        cls.data_ptr()
