"""
TestOneQtMade has Qt itself make a QOpenGLWidget, as for a form with one in
it, and calls what Qt calls of it by its name. By hand: Python goes another
way for an object Qt made, and Charon has no OpenGL.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QEvent, QPoint
from cutienator.QtGui import QColor, QOpenGLContext, QPaintDevice
from cutienator.QtGui import QPaintEngine
from cutienator.QtWidgets import QWidget

from tests.called_by_name import CalledByName, Handing

COLOR, VIEW = 0x4000, 0x0BA2


class TestOneQtMade(CalledByName):
  """QOpenGLWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, where OpenGL can be had."""
    super().setUpClass()
    if 'QtOpenGLWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtOpenGLWidgets is not installed here')
    if cls.app.platformName() == 'offscreen' or not (
        QOpenGLContext().create()):
      raise SkipTest('no OpenGL here')

  def ready(self, *names: str) -> Any:
    """Gives one that is on the screen and has drawn, and what stands
    before it."""
    one = self.made('QOpenGLWidget')
    self.assertFalse(one.uglySide.isOurs())
    one.resize(60, 40)
    hand = Handing(one, one, type(one), *names)
    one.show()
    self.addCleanup(one.hide)
    self.until(one.isValid)
    return one, hand

  def fill(self, one: Any, red: float) -> None:
    """Fills it by OpenGL."""
    one.makeCurrent()
    functions = one.context().functions()
    functions.glClearColor(red, 0.0, 0.0, 1.0)
    functions.glClear(COLOR)
    self.assertEqual(functions.glGetError(), 0)
    one.doneCurrent()

  @staticmethod
  def view(one: Any, *wanted: int) -> List[int]:
    """Gives where OpenGL draws; or has it draw elsewhere."""
    room = array.array('i', [0] * 4)
    one.makeCurrent()
    functions = one.context().functions()
    if wanted:
      functions.glViewport(*wanted)
    functions.glGetIntegerv(VIEW, room)
    one.doneCurrent()
    return [*room]

  def test_events(self) -> None:
    """It is drawn, and gets another size, by its functions alone."""
    one, hand = self.ready('paintEvent', 'resizeEvent', 'event')
    self.until(lambda: 'paintEvent' in hand.taken)
    self.assertIn('resizeEvent', hand.taken)
    self.assertIn('event', hand.taken)
    swaps, dots = [], one.devicePixelRatioF()
    one.frameSwapped.connect(lambda: swaps.append(1))
    #  Qt has OpenGL draw on all of it each time before it is drawn.
    self.assertEqual(self.view(one, 1, 2, 3, 4), [1, 2, 3, 4])
    one.update()
    self.until(lambda: swaps and self.view(one)[0] == 0)
    self.assertEqual(
        self.view(one), [0, 0, round(60 * dots), round(40 * dots)])
    del hand.taken[:]
    one.resize(80, 50)
    self.until(lambda: 'resizeEvent' in hand.taken and (
        one.grabFramebuffer().width() == round(80 * dots)))
    #  What is drawn on has become as large as the widget.
    self.fill(one, 1.0)
    self.assertEqual(one.grabFramebuffer().pixelColor(
        round(75 * dots), round(45 * dots)), QColor(255, 0, 0))
    self.assertTrue(one.event(QEvent(QEvent.Type.Show)))

  def test_what_is_left_to_a_program(self) -> None:
    """Qt's own three do nothing: what was drawn stays."""
    one, _ = self.ready()
    for red in (0.0, 1.0):
      self.fill(one, red)
      one.makeCurrent()
      one.initializeGL()
      one.resizeGL(60, 40)
      one.paintGL()
      self.assertEqual(one.context().functions().glGetError(), 0)
      one.doneCurrent()
      self.assertEqual(one.grabFramebuffer().pixelColor(9, 9),
                       QColor(int(255 * red), 0, 0))

  def test_what_it_draws_with(self) -> None:
    """How large it is, and the engine of OpenGL it has once it is there."""
    one, _ = self.ready()
    names, plain = QPaintDevice.PaintDeviceMetric, QWidget()
    plain.resize(60, 40)
    for name in (names.PdmWidth, names.PdmHeight, names.PdmDpiX,
                 names.PdmWidthMM):
      with self.subTest(name=name):
        self.assertEqual(one.metric(name), plain.metric(name))
    #  What it is drawn on is there with OpenGL, and not before.
    other = self.made('QOpenGLWidget')
    self.assertIsNone(other.paintEngine())
    self.assertIsNone(other.redirected(QPoint()))
    self.assertEqual(one.redirected(QPoint()).metric(names.PdmDpiX),
                     one.metric(names.PdmDpiX))
    self.assertEqual(
        one.paintEngine().type(), QPaintEngine.Type.OpenGL2)
