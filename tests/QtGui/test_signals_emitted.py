"""
TestSignalsEmitted emits, from Python, the signals of what a program has one
of: the application, the screen, the clipboard, the input method, the hints
of the desktop, a drag. Each comes to who is connected with just what was
handed over, and changes nothing itself. By hand: Charon needs two objects of
a class to emit a signal, and of these there is one.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List, Tuple

from cutienator.QtCore import QObject, QRect, QSizeF, Qt
from cutienator.QtGui import QClipboard, QColor, QDrag, QFont
from cutienator.QtGui import QGuiApplication, QOffscreenSurface, QPalette
from cutienator.QtGui import QSessionManager, QWindow

from tests.kept_test import KeptTest


class TestSignalsEmitted(KeptTest):
  """QGuiApplication, QScreen, QClipboard, QInputMethod, QStyleHints, QDrag,
  QWindow and QOffscreenSurface."""

  @classmethod
  def setUpClass(cls) -> None:
    """All of them come with the application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def assertEmitted(self, one: Any, *signals: Tuple) -> None:
    """
    Emits signals, and asserts that each is heard once, by itself, with the
    values handed over; and not once it is disconnected.

    Parameters
    ----------

    one : Any
      The object that has them.

    *signals : Tuple
      The name of each, and what it hands over.
    """
    heard = []  # type: List[Any]

    def hearer(name: str) -> Any:
      """Gives a function that notes which signal came."""
      return lambda *args: heard.append((name, args))

    kept = {name: hearer(name) for name, *_ in signals}
    for name, call in kept.items():
      getattr(one, name).connect(call)
    try:
      for name, *args in signals:
        with self.subTest(one=type(one).__name__, name=name):
          del heard[:]
          getattr(one, name).emit(*args)
          self.assertEqual(heard, [(name, tuple(args))])
    finally:
      for name, call in kept.items():
        getattr(one, name).disconnect(call)
    name, *args = signals[0]
    del heard[:]
    getattr(one, name).emit(*args)
    self.assertEqual(heard, [])

  def test_application(self) -> None:
    """What happens to the whole program."""
    app, screen = self.app, QGuiApplication.primaryScreen()
    window, thing = QWindow(), QObject()
    before = app.layoutDirection(), app.applicationState()
    colors = QPalette(QColor(1, 2, 3))
    self.assertEmitted(
        app, ('fontDatabaseChanged',), ('screenAdded', screen),
        ('screenRemoved', screen), ('primaryScreenChanged', screen),
        ('lastWindowClosed',), ('focusObjectChanged', thing),
        ('focusWindowChanged', window),
        ('applicationStateChanged', Qt.ApplicationState.ApplicationHidden),
        ('layoutDirectionChanged', Qt.LayoutDirection.RightToLeft),
        ('applicationDisplayNameChanged',), ('paletteChanged', colors),
        ('fontChanged', QFont('Serif', 33)))
    self.assertEqual((app.layoutDirection(), app.applicationState()), before)
    self.assertIn(screen, [*app.screens()])
    self.assertIsNot(app.focusWindow(), window)

  def test_session(self) -> None:
    """The desktop ends: both signals lend what speaks with it."""
    managers = [each for each in self.app.children()
                if isinstance(each, QSessionManager)]
    if not managers:
      self.skipTest('Qt is here without the management of sessions')
    self.assertEmitted(self.app, ('commitDataRequest', managers[0]),
                       ('saveStateRequest', managers[0]))

  def test_screen(self) -> None:
    """What a screen says when it changes."""
    one, way = QGuiApplication.primaryScreen(), Qt.ScreenOrientation
    before = one.geometry(), one.refreshRate(), one.orientation()
    self.assertEmitted(
        one, ('geometryChanged', QRect(1, 2, 3, 4)),
        ('availableGeometryChanged', QRect(5, 6, 7, 8)),
        ('physicalSizeChanged', QSizeF(1.5, 2.5)),
        ('physicalDotsPerInchChanged', 77.5),
        ('logicalDotsPerInchChanged', 88.5),
        ('virtualGeometryChanged', QRect(9, 8, 7, 6)),
        ('primaryOrientationChanged', way.PortraitOrientation),
        ('orientationChanged', way.InvertedLandscapeOrientation),
        ('refreshRateChanged', 12.5))
    self.assertEqual(
        (one.geometry(), one.refreshRate(), one.orientation()), before)

  def test_clipboard(self) -> None:
    """What the clipboard says when its content changes."""
    one, mode = QGuiApplication.clipboard(), QClipboard.Mode
    self.assertEmitted(
        one, ('changed', mode.Selection), ('changed', mode.Clipboard),
        ('selectionChanged',), ('findBufferChanged',), ('dataChanged',))

  def test_input_method(self) -> None:
    """What the keyboard on the screen says when it comes and goes."""
    one = QGuiApplication.inputMethod()
    self.assertEmitted(
        one, ('cursorRectangleChanged',), ('anchorRectangleChanged',),
        ('keyboardRectangleChanged',), ('inputItemClipRectangleChanged',),
        ('visibleChanged',), ('animatingChanged',), ('localeChanged',),
        ('inputDirectionChanged', Qt.LayoutDirection.RightToLeft))

  def test_hints(self) -> None:
    """What the hints of the desktop say when one of them changes."""
    one = QGuiApplication.styleHints()
    names = ('cursorFlashTime', 'startDragDistance', 'wheelScrollLines')
    before = [getattr(one, name)() for name in names]
    self.assertEmitted(
        one, ('cursorFlashTimeChanged', 1), ('keyboardInputIntervalChanged',
                                             2),
        ('mouseDoubleClickIntervalChanged', 3),
        ('mousePressAndHoldIntervalChanged', 4),
        ('startDragDistanceChanged', 5), ('startDragTimeChanged', 6),
        ('tabFocusBehaviorChanged',
         Qt.TabFocusBehavior.TabFocusListControls),
        ('useHoverEffectsChanged', True),
        ('showShortcutsInContextMenusChanged', False),
        ('contextMenuTriggerChanged', Qt.ContextMenuTrigger.Release),
        ('wheelScrollLinesChanged', 7),
        ('mouseQuickSelectionThresholdChanged', 8),
        ('colorSchemeChanged', Qt.ColorScheme.Dark),
        ('toolTipWakeUpDelayChanged', 9),
        ('toolTipWakeUpDelayAsMSecChanged', 10))
    self.assertEqual([getattr(one, name)() for name in names], before)

  def test_windows(self) -> None:
    """What windows and drags say of where they are."""
    screen, thing = QGuiApplication.primaryScreen(), QObject()
    self.assertEmitted(QWindow(), ('screenChanged', screen),
                       ('screenChanged', None))
    self.assertEmitted(QOffscreenSurface(), ('screenChanged', screen))
    self.assertEmitted(
        QDrag(thing), ('actionChanged', Qt.DropAction.LinkAction),
        ('targetChanged', thing), ('targetChanged', None))
