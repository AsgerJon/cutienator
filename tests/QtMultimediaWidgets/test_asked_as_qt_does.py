"""
TestAskedAsQtDoes calls what Qt calls of a QVideoWidget, the way it goes for
one Qt made itself: Python asks C++, and C++ asks the object. By hand:
Charon opens no window.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from unittest import SkipTest

from cutienator.QtCore import QEvent, QPoint, QSize
from cutienator.QtGui import QHideEvent, QMoveEvent, QResizeEvent
from cutienator.QtGui import QShowEvent
from cutienator.QtWidgets import QApplication
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts

for each in ('QtMultimedia', 'QtMultimediaWidgets'):
  if each not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % each)

from cutienator.QtMultimediaWidgets import QVideoWidget

KIND = QEvent.Type


class TestAskedAsQtDoes(AskedThroughCpp):
  """QVideoWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_asked(self) -> None:
    """Each event goes through, and each answer comes back."""
    base = QVideoWidget
    self.asked(base, 'sizeHint', answer=QSize(64, 48))
    self.asked(base, 'event', QEvent(KIND.Show), answer=True)
    self.asked(base, 'showEvent', QShowEvent())
    self.asked(base, 'hideEvent', QHideEvent())
    self.asked(base, 'resizeEvent', QResizeEvent(QSize(7, 8), QSize(5, 6)))
    self.asked(base, 'moveEvent', QMoveEvent(QPoint(1, 2), QPoint(3, 4)))

  def test_answers_of_qt(self) -> None:
    """With no video it has no size, and what draws in it follows it."""
    if self.app.platformName().startswith('eglfs'):
      self.skipTest('Qt has no such widget there')
    one = QVideoWidget()
    one.resize(120, 80)
    one.show()
    with asQts(one):
      self.assertFalse(one.sizeHint().isValid())
      self.assertIs(one.event(QEvent(KIND.User)), True)
      self.assertIs(one.event(QEvent(KIND.HideToParent)), False)
      inner, = [each for each in one.children() if each.isWidgetType()]
      one.resizeEvent(QResizeEvent(QSize(60, 40), QSize(120, 80)))
      self.assertEqual(inner.size(), QSize(60, 40))
    one.hide()
