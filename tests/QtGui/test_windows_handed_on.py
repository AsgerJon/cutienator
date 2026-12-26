"""
TestWindowsHandedOn has a program's window take every event Qt sends one,
and hand it on, and asks the input method of what has the focus. By hand:
Charon sends no events to a window.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any

from cutienator.QtCore import QEvent, QLocale, QMargins, QObject, QPoint
from cutienator.QtCore import QRect, QRectF, QSize, QVariant, Qt
from cutienator.QtGui import QColor, QGuiApplication, QInputMethod
from cutienator.QtGui import QInputMethodQueryEvent, QPainter, QRasterWindow
from cutienator.QtGui import QTransform, QWindow

from tests.handed_on import HandedOn

EVENTS = (
    'exposeEvent', 'showEvent', 'focusInEvent', 'mousePressEvent',
    'mouseMoveEvent', 'mouseReleaseEvent', 'mouseDoubleClickEvent',
    'wheelEvent', 'keyPressEvent', 'keyReleaseEvent', 'touchEvent',
    'tabletEvent', 'moveEvent', 'resizeEvent', 'paintEvent',
    'focusOutEvent', 'hideEvent', 'closeEvent')


class Field(QObject):
  """Something that is written in: the focus of a window."""

  def __init__(self) -> None:
    """It holds a word."""
    super().__init__()
    self.answers = {
        Qt.InputMethodQuery.ImEnabled: True,
        Qt.InputMethodQuery.ImCursorRectangle: QRectF(5.0, 6.0, 1.0, 10.0),
        Qt.InputMethodQuery.ImAnchorRectangle: QRectF(2.0, 6.0, 1.0, 10.0),
        Qt.InputMethodQuery.ImInputItemClipRectangle: QRectF(0., 0., 9., 9.),
        Qt.InputMethodQuery.ImSurroundingText: 'needle'}
    self.asked = []

  def event(self, event: QEvent) -> bool:
    """Answers what an input method asks."""
    if event.type() != QEvent.Type.InputMethodQuery:
      return super().event(event)
    event = event if isinstance(
        event, QInputMethodQueryEvent) else QInputMethodQueryEvent(event)
    for query, answer in self.answers.items():
      if event.queries() & query:
        self.asked.append(query)
        event.setValue(query, QVariant(answer))
    event.accept()
    return True


class Written(QWindow):
  """A window whose focus is a field."""

  def __init__(self) -> None:
    """Has one."""
    super().__init__()
    self.field = Field()

  def focusObject(self) -> QObject:
    """Gives it."""
    return self.field


class TestWindowsHandedOn(HandedOn):
  """QWindow, QRasterWindow and QInputMethod."""

  @classmethod
  def setUpClass(cls) -> None:
    """Windows need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def look(one: QWindow) -> Any:
    """What a window stands at."""
    return (one.isVisible(), one.width(), one.height(), one.title(),
            one.visibility())

  def test_events(self) -> None:
    """Each event comes to its function, and does what it does for Qt."""

    def make(kind: type) -> QWindow:
      """Gives a window."""
      one = kind()
      one.resize(120, 80)
      return one

    for base in (QWindow, QRasterWindow):
      self.assertHandedOn(base, EVENTS, make, self.look)

  def test_painted(self) -> None:
    """A window of a program is painted, once it is shown."""
    sizes = []

    class Own(QRasterWindow):
      """Fills itself."""

      def paintEvent(self, event: Any) -> None:
        """In one color."""
        painter = QPainter(self)
        painter.fillRect(0, 0, self.width(), self.height(), QColor('red'))
        sizes.append((painter.device() is self, self.width()))
        painter.end()

    one = Own()
    one.resize(60, 40)
    one.show()
    self.until(lambda: sizes)
    self.assertEqual(sizes[0], (True, one.width()))
    one.hide()

  def test_rest(self) -> None:
    """What only the window system can do, it is asked for."""
    one = QWindow()
    self.assertEqual(one.size(), QSize(one.width(), one.height()))
    self.assertIs(one.focusObject(), one)
    self.assertIsNone(one.accessibleRoot())
    #  Nothing can be held by a window that is not there yet.
    self.assertFalse(one.setMouseGrabEnabled(True))
    self.assertFalse(one.setKeyboardGrabEnabled(True))
    self.assertFalse(one.startSystemMove())
    self.assertFalse(one.startSystemResize(Qt.Edge.LeftEdge))
    self.assertIsInstance(one.safeAreaMargins(), QMargins)
    one.showMinimized()
    self.assertEqual(one.windowState(), Qt.WindowState.WindowMinimized)
    one.hide()

  def test_input_method(self) -> None:
    """The input method asks what has the focus."""
    one, method = Written(), QGuiApplication.inputMethod()
    one.setGeometry(QRect(QPoint(10, 10), QSize(100, 50)))
    one.show()
    one.requestActivate()
    self.until(lambda: QGuiApplication.focusObject() is one.field)
    self.assertIs(QGuiApplication.focusWindow(), one)
    query = Qt.InputMethodQuery
    self.assertEqual(QInputMethod.queryFocusObject(
        query.ImSurroundingText, QVariant()).value(), 'needle')
    self.assertIn(query.ImSurroundingText, one.field.asked)
    told = []
    method.cursorRectangleChanged.connect(lambda: told.append('cursor'))
    method.anchorRectangleChanged.connect(lambda: told.append('anchor'))
    method.inputItemClipRectangleChanged.connect(
        lambda: told.append('clip'))
    move = QTransform.fromTranslate(100.0, 200.0)
    self.addCleanup(method.setInputItemTransform, QTransform())
    method.setInputItemTransform(move)
    self.assertEqual(method.inputItemTransform(), move)
    self.assertIn('cursor', told)
    self.assertEqual(
        method.cursorRectangle(), QRectF(105.0, 206.0, 1.0, 10.0))
    self.assertEqual(
        method.anchorRectangle(), QRectF(102.0, 206.0, 1.0, 10.0))
    self.assertEqual(
        method.inputItemClipRectangle(), QRectF(100.0, 200.0, 9.0, 9.0))
    self.addCleanup(method.setInputItemRectangle, QRectF())
    method.setInputItemRectangle(QRectF(1.0, 2.0, 3.0, 4.0))
    self.assertEqual(
        method.inputItemRectangle(), QRectF(1.0, 2.0, 3.0, 4.0))
    del told[:]
    method.update(query.ImCursorRectangle | query.ImAnchorRectangle)
    self.assertEqual(sorted(set(told)), ['anchor', 'cursor'])
    #  No keyboard is on the screen here.
    for name in ('show', 'hide', 'reset', 'commit'):
      getattr(method, name)()
    method.setVisible(True)
    self.assertFalse(method.isVisible())
    self.assertFalse(method.isAnimating())
    self.assertTrue(method.keyboardRectangle().isEmpty())
    self.assertIsInstance(method.locale(), QLocale)
    self.assertIn(method.inputDirection(), [*Qt.LayoutDirection])
    method.invokeAction(QInputMethod.Action.Click, 2)
    one.hide()
