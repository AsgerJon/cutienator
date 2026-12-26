"""
TestOwnWidget has a program draw in a QOpenGLWidget and in a QOpenGLWindow,
and reads the colors back. By hand: Charon has no OpenGL.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QSize
from cutienator.QtGui import QColor, QImage, QOpenGLContext, QPainter
from cutienator.QtGui import QPaintDevice, QResizeEvent, QSurfaceFormat
from cutienator.QtWidgets import QApplication

from tests.kept_test import KeptTest

COLOR = 0x4000


class TestOwnWidget(KeptTest):
  """QOpenGLWidget and QOpenGLWindow."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, where OpenGL can be had."""
    super().setUpClass()
    for name in ('QtOpenGL', 'QtOpenGLWidgets'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a widget needs a QApplication')
    if cls.app.platformName() == 'offscreen' or not (
        QOpenGLContext().create()):
      raise SkipTest('no OpenGL here')

  def own(self, base: type, *more: str) -> Any:
    """Gives an object of a class of a program that fills itself in red,
    and notes what Qt asks of it."""
    called = []  # type: List[Any]

    class Own(base):
      """Draws."""

      def initializeGL(self) -> None:
        """Comes first."""
        called.append('initializeGL')
        super().initializeGL()

      def resizeGL(self, width: int, height: int) -> None:
        """Comes with each size."""
        called.append(('resizeGL', width, height))
        super().resizeGL(width, height)

      def paintGL(self) -> None:
        """Fills it."""
        called.append('paintGL')
        super().paintGL()
        functions = self.context().functions()
        functions.glClearColor(1.0, 0.0, 0.0, 1.0)
        functions.glClear(COLOR)

    one = Own()
    one.called = called
    one.resize(60, 40)
    return one

  def shown(self, one: Any) -> Any:
    """Shows it, and waits until it has been drawn."""
    one.show()
    self.addCleanup(one.hide)
    self.until(lambda: 'paintGL' in one.called)
    return one

  def assertRed(self, picture: QImage) -> None:
    """The picture is red."""
    self.assertEqual(
        picture.pixelColor(5, 5).rgb(), QColor(255, 0, 0).rgb())

  def test_widget(self) -> None:
    """It is asked in the right order, and its picture can be had."""
    from cutienator.QtOpenGLWidgets import QOpenGLWidget
    one = self.own(QOpenGLWidget)
    self.assertFalse(one.isValid())
    self.assertIsNone(one.context())
    self.shown(one)
    self.assertEqual(one.called[0], 'initializeGL')
    self.assertEqual(one.called[1], ('resizeGL', 60, 40))
    self.assertTrue(one.isValid())
    self.assertRed(one.grabFramebuffer())
    self.assertEqual(one.grabFramebuffer().size(), QSize(60, 40))
    one.makeCurrent()
    self.assertIs(QOpenGLContext.currentContext(), one.context())
    self.assertGreater(one.defaultFramebufferObject(), 0)
    one.doneCurrent()
    self.assertIsNone(QOpenGLContext.currentContext())
    buffer = QOpenGLWidget.TargetBuffer.LeftBuffer
    one.makeCurrent(buffer)
    self.assertEqual(one.currentTargetBuffer(), buffer)
    self.assertGreater(one.defaultFramebufferObject(buffer), 0)
    one.doneCurrent()
    self.assertRed(one.grabFramebuffer(buffer))
    del one.called[:]
    one.resize(80, 50)
    self.until(lambda: ('resizeGL', 80, 50) in one.called)

  def test_settings(self) -> None:
    """What is said before it is shown."""
    from cutienator.QtOpenGLWidgets import QOpenGLWidget
    one = QOpenGLWidget()
    self.assertKept(one, 'textureFormat', 0x8058, 0x8059)
    wanted = QSurfaceFormat()
    wanted.setSamples(0)
    wanted.setDepthBufferSize(16)
    one.setFormat(wanted)
    self.assertEqual(one.format().depthBufferSize(), 16)
    behavior = QOpenGLWidget.UpdateBehavior
    self.assertKept(one, 'updateBehavior', behavior.PartialUpdate,
                    behavior.NoPartialUpdate)

  def test_what_qt_asks(self) -> None:
    """What a program may write beside the three, handed on."""
    from cutienator.QtOpenGLWidgets import QOpenGLWidget
    asked = []

    class Own(QOpenGLWidget):
      """Hands all on."""

      def paintGL(self) -> None:
        """Draws with a painter: Qt has it draw elsewhere."""
        painter = QPainter(self)
        painter.fillRect(0, 0, 60, 40, QColor('red'))
        painter.end()

      def paintEvent(self, event: Any) -> None:
        """Notes it."""
        asked.append('paintEvent')
        super().paintEvent(event)

      def resizeEvent(self, event: QResizeEvent) -> None:
        """Notes it."""
        asked.append('resizeEvent')
        super().resizeEvent(event)

      def event(self, event: QEvent) -> bool:
        """Notes it."""
        asked.append('event')
        return super().event(event)

      def metric(self, which: QPaintDevice.PaintDeviceMetric) -> int:
        """Notes it."""
        asked.append('metric')
        return super().metric(which)

      def redirected(self, offset: Any) -> Any:
        """Notes it."""
        asked.append('redirected')
        return super().redirected(offset)

      def paintEngine(self) -> Any:
        """Notes it."""
        asked.append('paintEngine')
        return super().paintEngine()

    one = Own()
    one.resize(60, 40)
    one.show()
    self.addCleanup(one.hide)
    self.until(lambda: 'redirected' in asked)
    self.assertRed(one.grabFramebuffer())
    self.assertEqual({*asked}, {
        'paintEvent', 'resizeEvent', 'event', 'metric', 'redirected'})
    one.paintEngine()
    self.assertEqual(asked[-1], 'paintEngine')

  def test_window(self) -> None:
    """A window alone, without widgets."""
    from cutienator.QtOpenGL import QOpenGLWindow
    behavior = QOpenGLWindow.UpdateBehavior
    one, frames = self.own(QOpenGLWindow), []
    self.assertEqual(one.updateBehavior(), behavior.NoPartialUpdate)
    self.assertFalse(one.isValid())
    one.frameSwapped.connect(lambda: frames.append(1))
    self.shown(one)
    self.until(lambda: frames)
    self.assertEqual(one.called[0], 'initializeGL')
    self.assertEqual(one.called[1], ('resizeGL', 60, 40))
    self.assertTrue(one.isValid())
    self.assertRed(one.grabFramebuffer())
    one.makeCurrent()
    self.assertIs(QOpenGLContext.currentContext(), one.context())
    self.assertEqual(one.defaultFramebufferObject(), 0)
    one.doneCurrent()
    self.assertIsNone(one.shareContext())

  def test_window_over_and_under(self) -> None:
    """One that keeps what was drawn draws under and over it as well."""
    from cutienator.QtOpenGL import QOpenGLWindow
    order = []

    class Own(QOpenGLWindow):
      """Notes the order."""

      def paintUnderGL(self) -> None:
        """First."""
        order.append('under')
        super().paintUnderGL()

      def paintGL(self) -> None:
        """In the middle."""
        order.append('it')
        super().paintGL()

      def paintOverGL(self) -> None:
        """Last."""
        order.append('over')
        super().paintOverGL()

    one = Own(QOpenGLWindow.UpdateBehavior.PartialUpdateBlend)
    one.resize(60, 40)
    one.show()
    self.addCleanup(one.hide)
    self.until(lambda: len(order) >= 3)
    self.assertEqual(order[:3], ['under', 'it', 'over'])
    self.assertGreater(one.defaultFramebufferObject(), 0)
