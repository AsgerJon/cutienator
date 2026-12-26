"""
TestWholeApplication sets what all widgets of a program have in common. By
hand: Charon leaves what the whole program shares to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QEvent, QPoint, QPointF, Qt
from cutienator.QtGui import QColor, QFont, QFontMetrics, QMouseEvent
from cutienator.QtGui import QPalette
from cutienator.QtWidgets import QApplication, QLabel, QPushButton, QStyle
from cutienator.QtWidgets import QStyleFactory, QVBoxLayout, QWidget

from tests.kept_test import KeptTest


class TestWholeApplication(KeptTest):
  """QApplication."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one of them."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_settings(self) -> None:
    """Each is read back, and set to what it was."""
    app = self.app
    for name, value in (
        ('cursorFlashTime', 888), ('doubleClickInterval', 444),
        ('keyboardInputInterval', 555), ('wheelScrollLines', 5),
        ('startDragTime', 333), ('startDragDistance', 13)):
      before = getattr(app, name)()
      self.assertKept(app, name, value, before)
    self.assertKept(app, 'styleSheet', 'QLabel { color: red; }', '')
    before = app.autoSipEnabled()
    self.assertKept(app, 'autoSipEnabled', not before, before)
    effect = Qt.UIEffect.UI_AnimateMenu
    before = app.isEffectEnabled(effect)
    app.setEffectEnabled(effect, not before)
    self.assertIsInstance(app.isEffectEnabled(effect), bool)
    app.setEffectEnabled(effect, before)

  def test_looks(self) -> None:
    """The style, the font and the colours, for all and for one class."""
    app = self.app
    before = app.style().objectName()
    self.assertIsInstance(app.setStyle('Fusion'), QStyle)
    self.assertEqual(app.style().objectName().lower(), 'fusion')
    style = QStyleFactory.create('Fusion')
    app.setStyle(style)
    self.assertIs(app.style(), style)
    if before:
      app.setStyle(before)
    font, plain = QFont(app.font()), app.font().pointSize()
    font.setPointSize(plain + 4)
    app.setFont(font, 'QPushButton')
    self.assertEqual(app.font('QPushButton').pointSize(), plain + 4)
    for one, wanted in ((QPushButton('a'), plain + 4), (QLabel('a'), plain)):
      #  A widget takes it as it is shown, or told to be ready for that.
      one.ensurePolished()
      self.assertEqual(one.font().pointSize(), wanted)
    self.assertEqual(app.font(QPushButton('a')).pointSize(), plain + 4)
    font.setPointSize(plain)
    app.setFont(font)
    self.assertIsInstance(app.fontMetrics(), QFontMetrics)
    colours = QPalette(app.palette())
    colours.setColor(QPalette.ColorRole.Text, QColor(1, 2, 3))
    app.setPalette(colours, 'QLabel')
    self.assertEqual(app.palette('QLabel').color(
        QPalette.ColorRole.Text), QColor(1, 2, 3))
    one = QLabel('a')
    one.ensurePolished()
    self.assertEqual(one.palette().color(
        QPalette.ColorRole.Text), QColor(1, 2, 3))
    app.setPalette(QPalette())

  def test_widgets(self) -> None:
    """Which there are, where, and which has the keys."""
    app, moved = self.app, []  # type: Any, List[Any]
    window = QWidget()
    window.setGeometry(50, 60, 200, 100)
    layout = QVBoxLayout(window)
    one, two = QPushButton('one'), QPushButton('two')
    layout.addWidget(one)
    layout.addWidget(two)

    def note(old: Any, new: Any) -> None:
      """Notes who has the keys."""
      moved.append((old, new))

    app.focusChanged.connect(note)
    self.addCleanup(app.focusChanged.disconnect, note)
    window.show()
    app.setActiveWindow(window)
    self.until(window.isVisible)
    self.assertIn(window, [*app.topLevelWidgets()])
    self.assertIn(one, [*app.allWidgets()])
    place = one.mapToGlobal(one.rect().center())
    self.assertIs(app.widgetAt(place), one)
    self.assertIs(app.widgetAt(place.x(), place.y()), one)
    self.assertIs(app.topLevelAt(place), window)
    if app.activeWindow() is window:
      one.setFocus()
      self.assertIs(app.focusWidget(), one)
      two.setFocus()
      self.assertIs(app.focusWidget(), two)
      self.assertEqual(moved[-1], (one, two))
    app.alert(window, 1)
    app.closeAllWindows()
    self.assertFalse(window.isVisible())
    self.assertIsNone(app.widgetAt(QPoint(-5000, -5000)))

  def test_events(self) -> None:
    """A press handed to a widget by 'notify' reaches it."""
    one, told = QPushButton('one'), []
    one.resize(80, 30)
    one.clicked.connect(lambda *_: told.append(1))
    for kind, held in ((QEvent.Type.MouseButtonPress,
                        Qt.MouseButton.LeftButton),
                       (QEvent.Type.MouseButtonRelease,
                        Qt.MouseButton.NoButton)):
      self.assertTrue(self.app.notify(one, QMouseEvent(
          kind, QPointF(5.0, 5.0), QPointF(5.0, 5.0),
          Qt.MouseButton.LeftButton, held, Qt.KeyboardModifier.NoModifier)))
    self.assertEqual(told, [1])
