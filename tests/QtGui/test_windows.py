"""
TestWindows shows windows, moves them and asks what the screen, the cursor
and the application say. By hand: Charon leaves what works on the desktop to
it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QEvent, QObject, QPoint, QPointF, QRect, QRectF
from cutienator.QtCore import QSize, Qt
from cutienator.QtGui import QBitmap, QColor, QCursor, QGuiApplication, QIcon
from cutienator.QtGui import QFont, QPainter, QPalette, QPixmap
from cutienator.QtGui import QRasterWindow, QRegion, QScreen, QSurface
from cutienator.QtGui import QSurfaceFormat, QWindow

from tests.kept_test import KeptTest

STATE = Qt.WindowState


class Painted(QRasterWindow):
  """A window of a program, which notes what comes to it."""

  def __init__(self) -> None:
    """Nothing has come yet."""
    super().__init__()
    self.seen = []  # type: List[str]

  def paintEvent(self, event: Any) -> None:
    """Paints it blue."""
    self.seen.append('paint')
    painter = QPainter(self)
    painter.fillRect(event.region().boundingRect(), QColor(0, 0, 255))
    painter.end()

  def resizeEvent(self, event: Any) -> None:
    """Notes the size."""
    self.seen.append('resize')
    super().resizeEvent(event)

  def showEvent(self, event: Any) -> None:
    """Notes that it is shown."""
    self.seen.append('show')

  def hideEvent(self, event: Any) -> None:
    """Notes that it is gone."""
    self.seen.append('hide')

  def closeEvent(self, event: Any) -> None:
    """Notes that it is closed, and lets it."""
    self.seen.append('close')
    event.accept()


class TestWindows(KeptTest):
  """QWindow, QRasterWindow, QScreen, QCursor, QStyleHints and
  QGuiApplication."""

  @classmethod
  def setUpClass(cls) -> None:
    """Windows need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_settings_of_a_window(self) -> None:
    """Each is read back."""
    one = QWindow()
    self.assertKept(
        one, 'title', 'Hay', 'stack', signal='windowTitleChanged')
    #  Qt tells of it once the window is made, and not before.
    self.assertKept(one, 'opacity', .5, 1.0, signal='none')
    self.assertKept(one, 'modality', Qt.WindowModality.WindowModal,
                    Qt.WindowModality.NonModal)
    self.assertFalse(one.isModal())
    self.assertKept(one, 'flags', Qt.WindowType.Tool, Qt.WindowType.Window)
    one.setFlag(Qt.WindowType.WindowStaysOnTopHint)
    self.assertTrue(one.flags() & Qt.WindowType.WindowStaysOnTopHint)
    self.assertEqual(one.type(), Qt.WindowType.Window)
    self.assertKept(one, 'minimumSize', QSize(20, 10))
    self.assertEqual((one.minimumWidth(), one.minimumHeight()), (20, 10))
    self.assertKept(one, 'maximumSize', QSize(400, 300))
    self.assertEqual((one.maximumWidth(), one.maximumHeight()), (400, 300))
    for name in ('minimumWidth', 'minimumHeight'):
      self.assertKept(one, name, 30, 40)
    for name in ('maximumWidth', 'maximumHeight'):
      self.assertKept(one, name, 500, 600)
    self.assertKept(one, 'baseSize', QSize(5, 6))
    self.assertKept(one, 'sizeIncrement', QSize(2, 3))
    for name in ('x', 'y'):
      self.assertKept(one, name, 50, 60)
    for name in ('width', 'height'):
      self.assertKept(one, name, 100, 120)
    one.setGeometry(QRect(10, 20, 130, 140))
    self.assertEqual(one.geometry(), QRect(10, 20, 130, 140))
    one.setGeometry(11, 21, 131, 141)
    self.assertEqual(one.geometry(), QRect(11, 21, 131, 141))
    self.assertEqual(one.size(), QSize(131, 141))
    one.setPosition(QPoint(3, 4))
    self.assertEqual(one.position(), QPoint(3, 4))
    one.setPosition(5, 6)
    self.assertEqual(one.position(), QPoint(5, 6))
    one.resize(QSize(70, 80))
    self.assertEqual(one.size(), QSize(70, 80))
    one.resize(90, 100)
    self.assertEqual(one.size(), QSize(90, 100))
    self.assertKept(one, 'surfaceType', QSurface.SurfaceType.OpenGLSurface,
                    QSurface.SurfaceType.RasterSurface)
    self.assertKept(one, 'mask', QRegion(1, 2, 3, 4), QRegion())
    self.assertKept(one, 'filePath', 'a.txt', '')
    shape = QSurfaceFormat()
    shape.setDepthBufferSize(24)
    one.setFormat(shape)
    self.assertEqual(one.format().depthBufferSize(), 24)
    picture = QPixmap(4, 4)
    picture.fill(QColor(255, 0, 0))
    one.setIcon(QIcon(picture))
    self.assertFalse(one.icon().isNull())
    one.setCursor(QCursor(Qt.CursorShape.CrossCursor))
    self.assertEqual(one.cursor().shape(), Qt.CursorShape.CrossCursor)
    one.unsetCursor()
    self.assertEqual(one.cursor().shape(), Qt.CursorShape.ArrowCursor)
    one.reportContentOrientationChange(
        Qt.ScreenOrientation.LandscapeOrientation)
    self.assertEqual(one.contentOrientation(),
                     Qt.ScreenOrientation.LandscapeOrientation)

  def test_windows_in_windows(self) -> None:
    """Which one is above which, and places from one to the other."""
    one, two, three = QWindow(), QWindow(), QWindow()
    self.assertTrue(one.isTopLevel())
    two.setParent(one)
    self.assertIs(two.parent(), one)
    self.assertFalse(two.isTopLevel())
    self.assertTrue(one.isAncestorOf(two))
    self.assertFalse(two.isAncestorOf(one))
    three.setTransientParent(one)
    self.assertIs(three.transientParent(), one)
    self.assertTrue(one.isAncestorOf(
        three, QWindow.AncestorMode.IncludeTransients))
    one.setGeometry(10, 20, 100, 100)
    two.setGeometry(1, 2, 50, 50)
    self.assertEqual(two.mapToGlobal(QPoint(3, 4)), QPoint(14, 26))
    self.assertEqual(two.mapToGlobal(QPointF(.5, .5)), QPointF(11.5, 22.5))
    self.assertEqual(two.mapFromGlobal(QPoint(14, 26)), QPoint(3, 4))
    self.assertEqual(two.mapFromGlobal(QPointF(11.5, 22.5)), QPointF(.5, .5))
    two.setParent(None)
    self.assertTrue(two.isTopLevel())

  def test_shown(self) -> None:
    """It is painted, hears of it, and is closed."""
    one, shown, seen = Painted(), [], []
    one.visibleChanged.connect(shown.append)
    one.visibilityChanged.connect(seen.append)
    self.assertFalse(one.isVisible())
    self.assertEqual(one.visibility(), QWindow.Visibility.Hidden)
    one.resize(60, 40)
    one.show()
    self.assertTrue(one.isVisible())
    self.assertEqual(shown, [True])
    self.until(lambda: 'paint' in one.seen)
    self.assertTrue(one.isExposed())
    self.assertIsNotNone(one.handle())
    self.assertIn('show', one.seen)
    self.assertIn('resize', one.seen)
    self.assertIn(one, [*QGuiApplication.topLevelWindows()])
    self.assertIn(one, [*QGuiApplication.allWindows()])
    self.assertGreater(one.devicePixelRatio(), 0.0)
    self.assertIsInstance(one.screen(), QScreen)
    margins = one.frameMargins()
    self.assertEqual(
        one.frameGeometry().width(),
        one.width() + margins.left() + margins.right())
    for name, state in (('showMaximized', STATE.WindowMaximized),
                        ('showFullScreen', STATE.WindowFullScreen),
                        ('showNormal', STATE.WindowNoState)):
      getattr(one, name)()
      self.assertEqual(one.windowState(), state, name)
    one.setWindowState(STATE.WindowMaximized)
    self.assertEqual(one.windowState(), STATE.WindowMaximized)
    one.setWindowStates(Qt.WindowStates(STATE.WindowNoState))
    self.assertEqual(one.windowStates(), STATE.WindowNoState)
    one.setVisibility(QWindow.Visibility.Windowed)
    one.requestActivate()
    one.raise_()
    one.lower()
    one.alert(1)
    self.assertTrue(one.close())
    self.assertFalse(one.isVisible())
    self.assertEqual(seen[-1], QWindow.Visibility.Hidden)
    self.assertEqual(shown, [True, False])
    self.assertEqual([each for each in one.seen if each in (
        'close', 'hide')], ['close', 'hide'])
    one.setVisible(True)
    one.hide()
    self.assertFalse(one.isVisible())
    one.destroy()

  def test_screen(self) -> None:
    """The first one there is."""
    one = QGuiApplication.primaryScreen()
    self.assertIs(QGuiApplication.screens()[0], one)
    box = one.geometry()
    self.assertEqual(one.size(), box.size())
    self.assertEqual(one.availableSize(), one.availableGeometry().size())
    self.assertIs(QGuiApplication.screenAt(box.center()), one)
    self.assertIs(one.virtualSiblingAt(box.center()), one)
    self.assertIn(one, [*one.virtualSiblings()])
    self.assertEqual(one.virtualSize(), one.virtualGeometry().size())
    self.assertEqual(one.availableVirtualSize(),
                     one.availableVirtualGeometry().size())
    self.assertAlmostEqual(one.logicalDotsPerInch(), (
        one.logicalDotsPerInchX() + one.logicalDotsPerInchY()) / 2)
    self.assertAlmostEqual(one.physicalDotsPerInch(), (
        one.physicalDotsPerInchX() + one.physicalDotsPerInchY()) / 2)
    self.assertGreater(one.refreshRate(), 0.0)
    way = Qt.ScreenOrientation
    flat, tall = way.LandscapeOrientation, way.PortraitOrientation
    self.assertEqual(one.primaryOrientation(),
                     flat if box.width() >= box.height() else tall)
    self.assertTrue(one.isLandscape(flat))
    self.assertTrue(one.isPortrait(tall))
    self.assertFalse(one.isPortrait(flat))
    self.assertEqual(one.angleBetween(flat, tall), 90)
    self.assertEqual(
        one.mapBetween(flat, tall, QRect(1, 2, 3, 4)), QRect(2, 1, 4, 3))
    turned = one.transformBetween(flat, tall, QRect(0, 0, 40, 30))
    self.assertEqual(
        turned.mapRect(QRectF(0.0, 0.0, 40.0, 30.0)).size().toSize(),
        QSize(30, 40))

  def test_cursor(self) -> None:
    """Of a shape, of a picture, and where it is."""
    one = QCursor()
    self.assertEqual(one.shape(), Qt.CursorShape.ArrowCursor)
    one.setShape(Qt.CursorShape.WaitCursor)
    self.assertEqual(one.shape(), Qt.CursorShape.WaitCursor)
    self.assertEqual(QCursor(one), one)
    self.assertNotEqual(QCursor(), one)
    picture = QPixmap(8, 8)
    picture.fill(QColor(0, 255, 0))
    drawn = QCursor(picture, 2, 3)
    self.assertEqual(drawn.shape(), Qt.CursorShape.BitmapCursor)
    self.assertEqual(drawn.hotSpot(), QPoint(2, 3))
    self.assertEqual(drawn.pixmap().size(), QSize(8, 8))
    bits = QCursor(QBitmap(8, 8), QBitmap(8, 8), 1, 1)
    self.assertEqual(bits.hotSpot(), QPoint(1, 1))
    self.assertEqual(bits.bitmap().size(), QSize(8, 8))
    self.assertEqual(bits.mask().size(), QSize(8, 8))
    one.swap(drawn)
    self.assertEqual(one.hotSpot(), QPoint(2, 3))
    if QGuiApplication.platformName() in ('offscreen', 'xcb'):
      QCursor.setPos(QPoint(30, 40))
      self.assertEqual(QCursor.pos(), QPoint(30, 40))
      QCursor.setPos(50, 60)
      self.assertEqual(QCursor.pos(), QPoint(50, 60))

  def test_hints(self) -> None:
    """What the desktop would have, and what a program sets instead."""
    one = QGuiApplication.styleHints()
    for name, value in (
        ('mouseDoubleClickInterval', 444),
        ('mousePressAndHoldInterval', 777),
        ('startDragDistance', 13), ('startDragTime', 333),
        ('keyboardInputInterval', 555), ('cursorFlashTime', 888),
        ('wheelScrollLines', 5), ('mouseQuickSelectionThreshold', 12),
        ('toolTipWakeUpDelay', 432),
        ('tabFocusBehavior', Qt.TabFocusBehavior.TabFocusTextControls)):
      before = getattr(one, name)()
      self.assertKept(one, name, value, before)
    for name in ('useHoverEffects', 'showShortcutsInContextMenus'):
      before = getattr(one, name)()
      self.assertKept(one, name, not before, before)
    for name in ('mouseDoubleClickDistance', 'touchDoubleTapDistance',
                 'startDragVelocity', 'keyboardAutoRepeatRate',
                 'passwordMaskDelay'):
      self.assertGreaterEqual(getattr(one, name)(), 0, name)
    self.assertGreater(one.keyboardAutoRepeatRateF(), 0.0)
    self.assertGreater(one.fontSmoothingGamma(), 0.0)
    self.assertNotEqual(one.passwordMaskCharacter().unicode(), 0)
    for name in ('showIsFullScreen', 'showIsMaximized', 'menuSelectionWraps',
                 'useRtlExtensions', 'setFocusOnTouchRelease',
                 'singleClickActivation'):
      self.assertIsInstance(getattr(one, name)(), bool, name)
    self.assertIn(one.colorScheme(), [*Qt.ColorScheme])
    one.setColorScheme(Qt.ColorScheme.Dark)
    one.unsetColorScheme()

  def test_application(self) -> None:
    """What it is called, and what all of it has."""
    app = self.app
    before = app.applicationDisplayName()
    self.assertKept(app, 'applicationDisplayName', 'Hay and stack', before)
    before = app.desktopFileName()
    self.assertKept(app, 'desktopFileName', 'hay.desktop', before)
    self.assertKept(app, 'quitOnLastWindowClosed', False, True)
    way = Qt.LayoutDirection
    self.assertKept(app, 'layoutDirection', way.RightToLeft)
    self.assertTrue(app.isRightToLeft())
    self.assertKept(app, 'layoutDirection', way.LeftToRight)
    self.assertTrue(app.isLeftToRight())
    before = app.font()
    font = QFont(before)
    font.setPointSize(before.pointSize() + 3)
    app.setFont(font)
    self.assertEqual(app.font().pointSize(), before.pointSize() + 3)
    app.setFont(before)
    colours = QPalette(app.palette())
    colours.setColor(QPalette.ColorRole.Window, QColor(1, 2, 3))
    app.setPalette(colours)
    self.assertEqual(app.palette().color(
        QPalette.ColorRole.Window), QColor(1, 2, 3))
    app.setPalette(QPalette())
    self.assertIsNone(app.overrideCursor())
    app.setOverrideCursor(QCursor(Qt.CursorShape.WaitCursor))
    self.assertEqual(
        app.overrideCursor().shape(), Qt.CursorShape.WaitCursor)
    app.changeOverrideCursor(QCursor(Qt.CursorShape.CrossCursor))
    self.assertEqual(
        app.overrideCursor().shape(), Qt.CursorShape.CrossCursor)
    app.restoreOverrideCursor()
    self.assertIsNone(app.overrideCursor())
    self.assertGreater(app.devicePixelRatio(), 0.0)
    self.assertEqual(app.keyboardModifiers(),
                     Qt.KeyboardModifier.NoModifier)
    self.assertEqual(app.mouseButtons(), Qt.MouseButton.NoButton)
    self.assertIn(app.applicationState(), [*Qt.ApplicationState])
    self.assertFalse(app.isSessionRestored())
    self.assertFalse(app.isSavingSession())
    self.assertIsNone(app.modalWindow())

  def test_events_handed_on(self) -> None:
    """'notify' hands an event to an object, and says whether it is taken."""

    class Hearer(QObject):
      """Notes the numbers of the events that come."""

      def __init__(self) -> None:
        """Nothing has come yet."""
        super().__init__()
        self.seen = []  # type: List[QEvent.Type]

      def event(self, event: QEvent) -> bool:
        """Takes one."""
        self.seen.append(event.type())
        return True

    one = Hearer()
    self.assertTrue(self.app.notify(one, QEvent(QEvent.Type.User)))
    self.assertEqual(one.seen, [QEvent.Type.User])
