"""
TestLedgerEldritchWindow tests what was written by hand on 2026-12-15 for
what Qt's platform has behind a window: the eldritch classes QPlatformWindow
and QPlatformOffscreenSurface of QtGui, 'handle' of QWindow and of
QOffscreenSurface, and that one Qt has removed is refused. They run against
the real target file, on Qt's platform 'offscreen', which needs no display.
What changes a window runs there alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import json
import os
import re
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  The functions Qt's headers offer a program besides 'format' and 'screen',
#  which the class both are built on has: the class, how many functions Qt
#  has in all, the stem of its files, and those functions.
_CLASSES = (
  ('QPlatformWindow', 61, 'q_platform_window', (
    'initialize', 'window', 'parent', 'setGeometry', 'geometry',
    'normalGeometry', 'frameMargins', 'safeAreaMargins', 'setVisible',
    'setWindowFlags', 'setWindowState', 'winId', 'setParent',
    'setWindowTitle', 'windowTitle', 'setWindowFilePath', 'setWindowIcon',
    'close', 'raise_', 'lower', 'isExposed', 'isActive', 'isAncestorOf',
    'isEmbedded', 'isForeignWindow', 'mapToGlobal', 'mapToGlobalF',
    'mapFromGlobal', 'mapFromGlobalF', 'propagateSizeHints', 'setOpacity',
    'setMask', 'requestActivateWindow', 'handleContentOrientationChange',
    'devicePixelRatio', 'setKeyboardGrabEnabled', 'setMouseGrabEnabled',
    'setWindowModified', 'windowEvent', 'startSystemResize',
    'startSystemMove', 'setFrameStrutEventsEnabled',
    'frameStrutEventsEnabled', 'setAlertState', 'isAlertState',
    'invalidateSurface', 'initialGeometry', 'requestUpdate',
    'hasPendingUpdateRequest', 'deliverUpdateRequest',
    'allowsIndependentThreadedRendering', 'windowMinimumSize',
    'windowMaximumSize', 'windowBaseSize', 'windowSizeIncrement',
    'windowGeometry', 'windowFrameGeometry',
    'windowClosestAcceptableGeometry', 'closestAcceptableGeometry')),
  ('QPlatformOffscreenSurface', 4, 'q_platform_offscreen_surface', (
    'offscreenSurface', 'isValid')),
)


class TestLedgerEldritchWindow(BaseTest):
  """What Qt's platform has behind a window and an offscreen surface."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  def _needOffscreen(self) -> None:
    """Skips a test that shows or changes a window anywhere else."""
    from cutienator.QtGui import QGuiApplication
    if QGuiApplication.platformName() != 'offscreen':
      self.skipTest('no window is shown or changed on a display')

  @staticmethod
  def _getWindow(cls: Any = None) -> Any:
    """A window with a place, a size and a title, created, not shown."""
    from cutienator.QtGui import QRasterWindow
    window = (cls or QRasterWindow)()
    window.setGeometry(10, 20, 300, 200)
    window.setTitle('a window')
    window.create()
    return window

  @staticmethod
  def _remove(window: Any) -> None:
    """Has Qt remove a window while its cute object is still held, as one
    whose class writes 'event' anew has to be (the ledger's P96)."""
    from cutienator.QtCore import QCoreApplication, QEvent
    window.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _rect(rect: Any) -> tuple:
    """The four numbers of a QRect."""
    return rect.x(), rect.y(), rect.width(), rect.height()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_classes_are_eldritch(self) -> None:
    """The classes are in the package of QtGui, built on QPlatformSurface,
    have every function Qt offers a program, and cannot be made."""
    from cutienator import QtGui
    from cutienator.cute import EldritchError, MetaCute
    for name, count, _, functions in _CLASSES:
      cls = getattr(QtGui, name)
      self.assertIn(name, QtGui.__all__)
      self.assertEqual(cls.__qt_class__, name)
      self.assertTrue(issubclass(cls, QtGui.QPlatformSurface))
      self.assertTrue(MetaCute.isEldritch(cls))
      with self.assertRaises(EldritchError):
        cls()
      for function in functions:
        self.assertIn(function, vars(cls), name)
        self.assertIn("'%s'" % function, cls.__doc__)
      self.assertEqual(len(functions) + 2, count)
      self.assertIn('%d in all' % count, cls.__doc__)

  def test_every_ritual_has_a_sigil_and_is_named(self) -> None:
    """Each ritual is written once, has its sigil, and is named in the
    class file; so is the one of 'handle' of both surfaces."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    for _, __, stem, functions in _CLASSES:
      with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
        named = set(re.findall(r"'(ritual_cute_platform_\w+)'", file.read()))
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        written = re.findall(r'(ritual_cute_\w+)\(', file.read())
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        self.assertEqual(written, [*json.load(file)['sigils']])
      self.assertEqual(len(written), len(functions))
      self.assertEqual(named, set(written))
    for stem in ('q_window', 'q_offscreen_surface'):
      name = 'ritual_cute_%s_handle' % stem[2:]
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        self.assertEqual(file.read().count('%s(' % name), 1)
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        self.assertIn(name, json.load(file)['sigils'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QPlatformWindow  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_window_gives_what_is_behind_it(self) -> None:
    """'handle' gives None before 'create()', and then one cute object for
    as long as it is held, the one 'surfaceHandle' gives."""
    from cutienator.QtGui import QGuiApplication, QPlatformWindow
    from cutienator.QtGui import QSurfaceFormat, QWindow
    self.assertIsNone(QWindow().handle())
    window = self._getWindow()
    handle = window.handle()
    self.assertIs(type(handle), QPlatformWindow)
    self.assertIs(handle, window.handle())
    self.assertIs(handle, window.surfaceHandle())
    self.assertIs(handle.window(), window)
    self.assertIs(handle.surface(), window)
    self.assertIsNone(handle.parent())
    self.assertIsInstance(handle.format(), QSurfaceFormat)
    self.assertIs(
        handle.screen(), QGuiApplication.primaryScreen().handle())
    self.assertEqual(handle.winId(), window.winId())
    self.assertFalse(handle.isEmbedded())
    self.assertFalse(handle.isForeignWindow())

  def test_geometry_in_the_pixels_of_the_screen(self) -> None:
    """What the platform has is what the QWindow has, times the ratio of
    the two sorts of pixel, with the frame around it."""
    from cutienator.QtCore import QPoint, QPointF, QSize
    self._needOffscreen()
    window = self._getWindow()
    window.setMinimumSize(QSize(30, 40))
    window.setMaximumSize(QSize(1000, 900))
    window.setBaseSize(QSize(5, 6))
    window.setSizeIncrement(QSize(7, 8))
    handle = window.handle()
    if window.devicePixelRatio() != handle.devicePixelRatio():
      self.skipTest('Qt draws with a scale of its own here')
    place = (10, 20, 300, 200)
    self.assertEqual(self._rect(handle.geometry()), place)
    self.assertEqual(self._rect(handle.windowGeometry()), place)
    sides = handle.frameMargins()
    self.assertEqual(self._rect(handle.windowFrameGeometry()), (
      10 - sides.left(), 20 - sides.top(),
      300 + sides.left() + sides.right(),
      200 + sides.top() + sides.bottom()))
    self.assertEqual(handle.safeAreaMargins().left(), 0)
    self.assertFalse(handle.normalGeometry().isValid())
    for size, numbers in (
        (handle.windowMinimumSize(), (30, 40)),
        (handle.windowMaximumSize(), (1000, 900)),
        (handle.windowBaseSize(), (5, 6)),
        (handle.windowSizeIncrement(), (7, 8))):
      self.assertEqual((size.width(), size.height()), numbers)
    point = handle.mapToGlobal(QPoint(1, 2))
    self.assertEqual((point.x(), point.y()), (11, 22))
    point = handle.mapFromGlobal(point)
    self.assertEqual((point.x(), point.y()), (1, 2))
    point = handle.mapToGlobalF(QPointF(1.25, 2.5))
    self.assertEqual((point.x(), point.y()), (11.25, 22.5))
    point = handle.mapFromGlobalF(point)
    self.assertEqual((point.x(), point.y()), (1.25, 2.5))

  def test_a_window_is_shown_and_moved(self) -> None:
    """What is changed here is the real window, and the QWindow hears of
    its new place from the system."""
    from cutienator.QtCore import QRect, Qt
    self._needOffscreen()
    window = self._getWindow()
    window.setFlags(Qt.WindowType.FramelessWindowHint)
    handle = window.handle()
    self.assertFalse(handle.isExposed())
    window.show()
    self.app.processEvents()
    self.assertTrue(handle.isExposed())
    handle.setGeometry(QRect(40, 50, 160, 90))
    self.app.processEvents()
    self.assertEqual(self._rect(handle.geometry()), (40, 50, 160, 90))
    self.assertEqual(
        window.geometry().width() * window.devicePixelRatio(),
        160 * handle.devicePixelRatio())
    handle.setVisible(False)
    self.assertTrue(window.isVisible())
    handle.setVisible(True)
    states = Qt.WindowState
    handle.setWindowState(states.WindowMaximized)
    self.app.processEvents()
    self.assertEqual(
        self._rect(handle.geometry()),
        self._rect(handle.screen().availableGeometry()))
    handle.setWindowState(states.WindowNoState)
    self.app.processEvents()
    self.assertEqual(self._rect(handle.geometry()), (40, 50, 160, 90))
    window.close()

  def test_every_change_is_taken(self) -> None:
    """Each function that changes a window takes what Qt takes; the
    platform 'offscreen' does little of it and says so."""
    from cutienator.QtCore import QEvent, Qt
    from cutienator.QtGui import QIcon, QRegion
    self._needOffscreen()
    window = self._getWindow()
    handle = window.handle()
    self.assertEqual(handle.windowTitle(), 'a window')
    kinds = Qt.WindowType
    for done in (
        handle.setWindowFlags(kinds.Window),
        handle.setWindowFlags(kinds.Window | kinds.FramelessWindowHint),
        handle.setWindowTitle('another'),
        handle.setWindowFilePath('/a/file.txt'),
        handle.setWindowIcon(QIcon()), handle.setOpacity(0.5),
        handle.setOpacity(1), handle.setMask(QRegion(0, 0, 10, 10)),
        handle.propagateSizeHints(), handle.raise_(), handle.lower(),
        handle.setParent(None), handle.setFrameStrutEventsEnabled(True),
        handle.setAlertState(True), handle.invalidateSurface(),
        handle.initialize(), handle.handleContentOrientationChange(
            Qt.ScreenOrientation.PortraitOrientation)):
      self.assertIsNone(done)
    edges = Qt.Edge
    for answer in (
        handle.setKeyboardGrabEnabled(True),
        handle.setKeyboardGrabEnabled(False),
        handle.setMouseGrabEnabled(True),
        handle.setMouseGrabEnabled(False), handle.setWindowModified(True),
        handle.startSystemResize(edges.LeftEdge),
        handle.startSystemResize(edges.LeftEdge | edges.TopEdge),
        handle.startSystemMove(), handle.frameStrutEventsEnabled(),
        handle.isAlertState(), handle.isActive(),
        handle.windowEvent(QEvent(QEvent.Type.Enter))):
      self.assertIs(answer, False)
    self.assertTrue(handle.allowsIndependentThreadedRendering())

  def test_the_window_in_use(self) -> None:
    """'requestActivateWindow' makes the window the one in use."""
    self._needOffscreen()
    window = self._getWindow()
    window.show()
    window.handle().requestActivateWindow()
    self.app.processEvents()
    self.assertTrue(window.isActive())
    window.close()

  def test_a_window_inside_another(self) -> None:
    """A window inside another knows the platform's window of that one, and
    its place is counted from there."""
    from cutienator.QtCore import QPoint
    from cutienator.QtGui import QWindow
    self._needOffscreen()
    outer = self._getWindow()
    inner = QWindow(outer)
    inner.setGeometry(5, 6, 50, 40)
    inner.create()
    around, inside = outer.handle(), inner.handle()
    self.assertIs(inside.parent(), around)
    self.assertTrue(around.isAncestorOf(inside))
    self.assertFalse(inside.isAncestorOf(around))
    self.assertFalse(around.isAncestorOf(around))
    if outer.devicePixelRatio() == around.devicePixelRatio():
      point = inside.mapToGlobal(QPoint(1, 1))
      self.assertEqual((point.x(), point.y()), (16, 27))
    self.assertIsNone(inside.setParent(around))
    outer.destroy()
    for handle in (around, inside):
      with self.assertRaises(RuntimeError):
        handle.geometry()

  def test_a_window_is_told_to_draw(self) -> None:
    """'deliverUpdateRequest' sends the event a window that asked to draw
    waits for."""
    from cutienator.QtCore import QEvent
    from cutienator.QtGui import QRasterWindow
    self._needOffscreen()

    class Drawn(QRasterWindow):
      """Counts what tells it to draw."""

      count = 0

      def event(self, event: Any) -> bool:
        """Every event of the window."""
        if event.type() is QEvent.Type.UpdateRequest:
          self.count += 1
        return QRasterWindow.event(self, event)

    window = self._getWindow(Drawn)
    handle = window.handle()
    self.assertFalse(handle.hasPendingUpdateRequest())
    window.requestUpdate()
    self.assertTrue(handle.hasPendingUpdateRequest())
    self.assertEqual(window.count, 0)
    handle.deliverUpdateRequest()
    self.assertFalse(handle.hasPendingUpdateRequest())
    self.assertEqual(window.count, 1)
    self.assertIsNone(handle.requestUpdate())
    self._remove(window)

  def test_the_statics(self) -> None:
    """'initialGeometry' puts a window with no place in the middle of its
    screen, and gives the screen beside the place; 'closestAcceptable
    Geometry' gives what a plain window takes: anything."""
    from cutienator.QtCore import QRect, QRectF
    from cutienator.QtGui import QGuiApplication, QPlatformWindow, QWindow
    window = QWindow()
    given = QPlatformWindow.initialGeometry(window, QRect(), 320, 240)
    self.assertIs(type(given), tuple)
    screen = QGuiApplication.primaryScreen()
    if len(QGuiApplication.screens()) == 1:
      self.assertIs(given[1], screen)
      if screen.devicePixelRatio() == 1.0:
        rect = QRect(0, 0, 320, 240)
        rect.moveCenter(screen.availableGeometry().center())
        self.assertEqual(self._rect(given[0]), self._rect(rect))
    window.setGeometry(1, 2, 30, 40)
    rect, _ = QPlatformWindow.initialGeometry(
        window, QRect(1, 2, 30, 40), 320, 240)
    self.assertEqual(self._rect(rect), (1, 2, 30, 40))
    wanted = (1.5, 2.0, 30.0, 40.0)
    self.assertEqual(self._rect(QPlatformWindow.closestAcceptableGeometry(
        window, QRectF(*wanted))), wanted)
    window.create()
    self.assertEqual(self._rect(
        window.handle().windowClosestAcceptableGeometry(
            QRectF(*wanted))), wanted)

  def test_nothing_is_refused(self) -> None:
    """None is refused wherever Qt reads an object without looking: the
    other window of 'isAncestorOf', the window of both statics and the
    event of 'windowEvent' ended the program 3 of 3 times each."""
    from cutienator.QtCore import QRect, QRectF
    from cutienator.QtGui import QPlatformWindow
    handle = self._getWindow().handle()
    for call in (
        handle.isAncestorOf, handle.windowEvent, handle.setGeometry,
        handle.setWindowTitle, handle.setWindowIcon, handle.setMask,
        handle.setWindowFlags, handle.startSystemResize,
        handle.mapToGlobal, handle.setVisible):
      with self.assertRaises(DispatchException):
        call(None)
    with self.assertRaises(DispatchException):
      QPlatformWindow.initialGeometry(None, QRect(), 1, 2)
    with self.assertRaises(DispatchException):
      QPlatformWindow.closestAcceptableGeometry(None, QRectF())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  One Qt has removed # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_one_qt_has_removed_is_refused(self) -> None:
    """After 'destroy()' every call on the cute object, and its use as an
    argument, raises RuntimeError: the ritual alone ended the program 9 of
    9 times."""
    window, other = self._getWindow(), self._getWindow()
    handle = window.handle()
    window.destroy()
    self.assertIsNone(window.handle())
    self.assertIsNone(window.surfaceHandle())
    for call in (
        handle.geometry, handle.window, handle.surface, handle.format,
        handle.screen, handle.close, handle.windowTitle,
        lambda: other.handle().setParent(handle),
        lambda: other.handle().isAncestorOf(handle)):
      with self.assertRaises(RuntimeError) as context:
        call()
      self.assertIn('QPlatformWindow', str(context.exception))
      self.assertIn("'handle()'", str(context.exception))
    self.assertIn('QPlatformWindow', repr(handle))

  def test_a_window_made_anew_has_another(self) -> None:
    """A window destroyed and created again gives what is there now; the
    cute object of before stands for that where it is at the same address,
    and is refused where it is not."""
    window = self._getWindow()
    handle = window.handle()
    for turn in range(12):
      window.destroy()
      held = self._getWindow() if turn % 2 else None
      window.create()
      now = window.handle()
      self.assertIs(now.window(), window)
      self.assertEqual(now.windowTitle(), 'a window')
      if now is not handle:
        with self.assertRaises(RuntimeError):
          handle.geometry()
      handle = now
      del held

  def test_a_window_closed_or_gone(self) -> None:
    """'close()' removes it as the window closes, and so does the end of
    the window."""
    self._needOffscreen()
    window = self._getWindow()
    window.show()
    self.app.processEvents()
    handle = window.handle()
    self.assertTrue(handle.close())
    self.assertFalse(window.isVisible())
    with self.assertRaises(RuntimeError):
      handle.isExposed()
    window = self._getWindow()
    handle = window.handle()
    self._remove(window)
    with self.assertRaises(RuntimeError) as context:
      handle.geometry()
    self.assertIn('QPlatformWindow', str(context.exception))

  def test_it_is_there_while_qt_says_it_goes(self) -> None:
    """A window told that its surface is about to be removed still finds
    it."""
    from cutienator.QtCore import QEvent
    from cutienator.QtGui import QPlatformSurfaceEvent, QRasterWindow
    told = []

    class Told(QRasterWindow):
      """Looks at its platform window as Qt removes it."""

      def event(self, event: Any) -> bool:
        """Every event of the window."""
        if event.type() is QEvent.Type.PlatformSurface:
          title = self.handle().windowTitle()
          told.append((event.surfaceEventType(), title))
        return QRasterWindow.event(self, event)

    window = self._getWindow(Told)
    window.destroy()
    types = QPlatformSurfaceEvent.SurfaceEventType
    self.assertEqual(told, [
      (types.SurfaceCreated, 'a window'),
      (types.SurfaceAboutToBeDestroyed, 'a window')])
    self._remove(window)

  def test_it_holds_its_window(self) -> None:
    """A program that holds the platform's window alone keeps the window;
    nothing holds the platform's window but the program."""
    from cutienator.QtCore import QCoreApplication, QEvent
    handle = self._getWindow().handle()
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(handle.windowTitle(), 'a window')
    window = weakref.ref(handle.window())
    self.assertIsNotNone(window())
    mine = weakref.ref(handle)
    del handle
    gc.collect()
    self.assertIsNone(mine())
    self.assertIsNone(window())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QPlatformOffscreenSurface  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_what_is_behind_an_offscreen_surface(self) -> None:
    """A platform has an object of its own behind an offscreen surface, or
    a hidden window, as the platform 'offscreen' has."""
    from cutienator.QtGui import QOffscreenSurface, QPlatformWindow
    from cutienator.QtGui import QPlatformOffscreenSurface, QWindow
    surface = QOffscreenSurface()
    self.assertIsNone(surface.handle())
    self.assertIsNone(surface.surfaceHandle())
    surface.create()
    behind, handle = surface.surfaceHandle(), surface.handle()
    if handle is None:
      self.assertIs(type(behind), QPlatformWindow)
      hidden = behind.window()
      self.assertIs(type(hidden), QWindow)
      self.assertFalse(hidden.isVisible())
      self.assertIs(hidden.handle(), behind)
      self.assertIs(behind.surface(), hidden)
    else:  # pragma: no cover, the platforms of X11, Wayland and macOS
      self.assertIs(type(handle), QPlatformOffscreenSurface)
      self.assertIs(handle, behind)
      self.assertIs(handle.offscreenSurface(), surface)
      self.assertIsInstance(handle.isValid(), bool)
    self.assertIs(surface.surfaceHandle(), behind)
    surface.destroy()
    self.assertIsNone(surface.surfaceHandle())
    with self.assertRaises(RuntimeError):
      behind.format()

  def test_behind_a_widget(self) -> None:
    """The window of a widget gives its platform's window as any."""
    from cutienator.QtGui import QPlatformWindow
    from cutienator.QtWidgets import QWidget
    widget = QWidget()
    widget.setGeometry(30, 40, 200, 100)
    widget.winId()
    window = widget.windowHandle()
    handle = window.handle()
    self.assertIs(type(handle), QPlatformWindow)
    self.assertIs(handle.window(), window)
    self.assertEqual(handle.winId(), widget.winId())
