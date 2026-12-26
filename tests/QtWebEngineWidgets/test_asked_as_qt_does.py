"""
TestAskedAsQtDoes asks a web view for its menu, the way it goes for one Qt
made itself: Python asks C++, and C++ asks the object. By hand: a view
starts programs, and Charon has none of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QPoint, Qt
from cutienator.QtGui import QContextMenuEvent
from cutienator.QtWidgets import QApplication
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp


class TestAskedAsQtDoes(AskedThroughCpp):
  """QWebEngineView."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, as a web view wants it."""
    super().setUpClass()
    for name in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      QCoreApplication.setAttribute(
          Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
      cls.app = QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a web view needs a QApplication')

  def test_menu(self) -> None:
    """The event comes to the program as it was sent."""
    from cutienator.QtWebEngineCore import QWebEngineProfile
    from cutienator.QtWebEngineWidgets import QWebEngineView
    profile = QWebEngineProfile()
    event = QContextMenuEvent(
        QContextMenuEvent.Reason.Mouse, QPoint(3, 4), QPoint(5, 6))
    self.asked(QWebEngineView, 'contextMenuEvent', event, make=(profile,))
