"""
TestRhiWidgetHandedOn has a program draw in a QRhiWidget, take what Qt asks
of it and hand it on, and reads the colours back. By hand: Charon has no
graphics card.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QEvent
from cutienator.QtGui import QColor, QOpenGLContext
from cutienator.QtGui import QRhiDepthStencilClearValue
from cutienator.QtWidgets import QApplication, QRhiWidget, QVBoxLayout
from cutienator.QtWidgets import QWidget

from tests.kept_test import KeptTest


class Red(QRhiWidget):
  """Fills itself, and notes what Qt asks of it."""

  def __init__(self) -> None:
    """It has noted nothing."""
    self.taken, self.kinds = [], []  # type: Any
    super().__init__()
    self.setApi(QRhiWidget.Api.OpenGL)

  def initialize(self, commands: Any) -> None:
    """Comes first."""
    self.taken.append('initialize')

  def render(self, commands: Any) -> None:
    """Fills it, where there is something to fill."""
    self.taken.append('render')
    target = self.renderTarget()
    if target is not None:
      commands.beginPass(
          target, QColor('red'), QRhiDepthStencilClearValue(1.0, 0))
      commands.endPass()

  def releaseResources(self) -> None:
    """Notes it, and hands it on."""
    self.taken.append('releaseResources')
    super().releaseResources()

  def paintEvent(self, event: Any) -> None:
    """Notes it, and hands it on."""
    self.taken.append('paintEvent')
    super().paintEvent(event)

  def event(self, event: QEvent) -> bool:
    """Notes it, and hands it on."""
    self.kinds.append(event.type())
    return super().event(event)

  def auto(self, isOn: bool) -> bool:
    """Has Qt make what is drawn on, or not."""
    self.setAutoRenderTarget(isOn)
    return self.isAutoRenderTargetEnabled()


class TestRhiWidgetHandedOn(KeptTest):
  """QRhiWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def shown(self, one: Red) -> Red:
    """Shows it, and waits until it has been drawn."""
    if self.app.platformName() == 'offscreen' or not (
        QOpenGLContext().create()):
      raise SkipTest('no OpenGL here')
    one.resize(60, 40)
    one.show()
    self.addCleanup(one.hide)
    self.until(lambda: 'render' in one.taken)
    return one

  def test_settings(self) -> None:
    """Whether it is upside down, and who makes what is drawn on."""
    one = Red()
    self.assertFalse(one.isMirrorVerticallyEnabled())
    heard = []  # type: List[bool]
    one.mirrorVerticallyChanged.connect(heard.append)
    for wanted in (True, False):
      one.setMirrorVertically(wanted)
      self.assertEqual(one.isMirrorVerticallyEnabled(), wanted)
      self.assertEqual(one.auto(wanted), wanted)
    self.assertEqual(heard, [True, False])

  def test_drawn(self) -> None:
    """Qt has it drawn by the functions of the program."""
    one = self.shown(Red())
    self.assertEqual(one.taken[:3], ['paintEvent', 'initialize', 'render'])
    self.assertIn(QEvent.Type.Show, one.kinds)
    self.assertIn(QEvent.Type.Resize, one.kinds)
    self.assertEqual(
        one.grabFramebuffer().pixelColor(9, 9), QColor('red'))
    self.assertIsNotNone(one.rhi())

  def test_nothing_to_draw_on(self) -> None:
    """Without what Qt makes, there is nothing to draw on."""
    one = Red()
    one.auto(False)
    self.shown(one)
    self.assertIsNone(one.renderTarget())
    self.assertIsNotNone(one.colorTexture())

  def test_let_go_of(self) -> None:
    """As it goes into another window, it is told to let go."""
    one = self.shown(Red())
    self.assertNotIn('releaseResources', one.taken)
    window = QWidget()
    layout = QVBoxLayout(window)
    layout.addWidget(one)
    window.show()
    self.addCleanup(window.hide)
    self.until(lambda: 'releaseResources' in one.taken)
    self.assertIn(QEvent.Type.WindowAboutToChangeInternal, one.kinds)
    del one.taken[:]
    one.update()
    self.until(lambda: 'render' in one.taken)
