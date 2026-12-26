"""
TestWindowsPainted puts dots on a window and looks at the screen whether
they are there, has parts of a window painted anew, and asks the screens,
the cursor, the clipboard and surfaces that nobody sees. By hand: Charon
leaves what works on a real screen to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from typing import Any, List

from cutienator.QtCore import QPoint, QRect, QSize, Qt
from cutienator.QtGui import QBackingStore, QBitmap, QClipboard, QColor
from cutienator.QtGui import QCursor, QGuiApplication, QOffscreenSurface
from cutienator.QtGui import QPainter, QPixmap, QRasterWindow, QRegion
from cutienator.QtGui import QScreen, QSurface, QSurfaceFormat, QWindow

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)
KNOWN = ('offscreen', 'xcb')
#  Two screens that only Qt has, and a program that takes things from the
#  first to the second.
SCREENS = b'''{"screens": [
  {"name": "left", "x": 0, "y": 0, "width": 800, "height": 600},
  {"name": "right", "x": 800, "y": 0, "width": 700, "height": 600}]}'''
MOVED = '''
import sys
from cutienator.QtCore import QPoint
from cutienator.QtGui import QGuiApplication, QOffscreenSurface
from cutienator.QtGui import QOpenGLContext, QWindow

app = QGuiApplication(sys.argv[:1])
left, right = app.screens()
print(left.name(), right.name(), right.geometry().x(),
      app.screenAt(QPoint(900, 20)) is right)
for make in (QOffscreenSurface, QWindow, QOpenGLContext):
  one, told = make(), []
  if make is not QOpenGLContext:
    one.screenChanged.connect(told.append)
  print(one.screen() is left)
  one.setScreen(right)
  print(one.screen() is right, [each is right for each in told])
'''


class Painted(QRasterWindow):
  """Notes which part of it is to be painted."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.parts = []  # type: List[Any]

  def paintEvent(self, event: Any) -> None:
    """Notes it."""
    self.parts.append(event.region().boundingRect())


class Unseen(QOffscreenSurface):
  """Hands on what Qt asks of it."""

  asked = []  # type: List[str]

  def surfaceType(self) -> QSurface.SurfaceType:
    """Hands it on."""
    self.asked.append('surfaceType')
    return super().surfaceType()

  def size(self) -> QSize:
    """Hands it on."""
    self.asked.append('size')
    return super().size()


class TestWindowsPainted(KeptTest, InFolder):
  """QBackingStore, QScreen, QPaintDeviceWindow, QCursor, QClipboard,
  QOffscreenSurface and QSurface."""

  @classmethod
  def setUpClass(cls) -> None:
    """Windows need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def window(self) -> QWindow:
    """Gives a window that is shown, without a frame around it."""
    one = QWindow()
    one.setFlags(Qt.WindowType.FramelessWindowHint)
    one.setGeometry(100, 120, 80, 40)
    one.show()
    self.until(one.isExposed)
    self.addCleanup(one.hide)
    return one

  def seen(self, one: QWindow, x: int, y: int) -> QColor:
    """Gives the color the screen shows at a place of a window."""
    picture = one.screen().grabWindow(one.winId(), x, y, 1, 1)
    if picture.isNull():
      return QColor()
    return picture.toImage().pixelColor(0, 0)

  def test_store(self) -> None:
    """What is painted into the store of a window is seen once it is
    flushed, and what is scrolled is seen where it went."""
    if QGuiApplication.platformName() not in KNOWN:
      self.skipTest('a program may not look at the screen there')
    if QGuiApplication.platformName() == 'offscreen' and (
        self.app.devicePixelRatio() != 1.0):
      self.skipTest('Qt has this screen in dots of one size alone')
    window = self.window()
    store, whole = QBackingStore(window), QRegion(0, 0, 80, 40)
    self.assertIs(store.window(), window)
    self.assertTrue(store.size().isEmpty())
    store.resize(QSize(80, 40))
    self.assertEqual(store.size(), QSize(80, 40))
    store.beginPaint(whole)
    painter = QPainter(store.paintDevice())
    painter.fillRect(0, 0, 80, 40, BLUE)
    painter.fillRect(0, 0, 20, 40, RED)
    painter.end()
    store.endPaint()
    store.flush(whole)
    self.until(lambda: self.seen(window, 10, 10) == RED)
    self.assertEqual(self.seen(window, 50, 10), BLUE)
    #  The left twenty columns go forty to the right.
    self.assertTrue(store.scroll(QRegion(0, 0, 20, 40), 40, 0))
    store.flush(whole, window, QPoint())
    self.until(lambda: self.seen(window, 50, 10) == RED)
    self.assertEqual(self.seen(window, 30, 10), BLUE)

  def test_what_stays(self) -> None:
    """The part of a window that stays as it is when that gets larger."""
    store, part = QBackingStore(self.window()), QRegion(0, 0, 9, 8)
    self.assertFalse(store.hasStaticContents())
    store.setStaticContents(part)
    self.assertTrue(store.hasStaticContents())
    self.assertEqual(store.staticContents(), part)
    store.setStaticContents(QRegion())
    self.assertFalse(store.hasStaticContents())

  def test_painted_anew(self) -> None:
    """A part of a window, some parts, and all of it."""
    if QGuiApplication.platformName() not in KNOWN:
      self.skipTest('another desktop paints more than it is told')
    one, parts = Painted(), QRegion(1, 2, 3, 4).united(QRegion(20, 5, 6, 7))
    one.setFlags(Qt.WindowType.FramelessWindowHint)
    one.setGeometry(50, 60, 90, 70)
    one.show()
    self.until(lambda: one.isExposed() and one.parts)
    for args, wanted in (((QRect(5, 6, 7, 8),), QRect(5, 6, 7, 8)),
                         ((parts,), parts.boundingRect()),
                         ((), QRect(0, 0, 90, 70))):
      with self.subTest(args=args):
        self.until(lambda args=args: self.found(one, args) == wanted)
    one.hide()

  def found(self, one: Painted, args: Any) -> QRect:
    """Has a part painted, and gives the part that was. The desktop may
    want all of it painted just then, so one may have to ask again."""
    del one.parts[:]
    one.update(*args)
    self.assertEqual(one.parts, [])
    self.until(lambda: one.parts)
    return one.parts[0]

  def test_screen(self) -> None:
    """Which way it is held, what is seen on it, and what it is beneath."""
    one, way = QGuiApplication.primaryScreen(), Qt.ScreenOrientation
    self.assertIn(one.orientation(), (
        way.PrimaryOrientation, one.primaryOrientation()))
    self.assertIsNone(one.resolveInterface('QNoSuchScreen', 1))
    name = QGuiApplication.platformName()
    if name == 'xcb':
      self.assertTrue(one.resolveInterface('QXcbScreen', 1))
    if name in KNOWN:
      #  Neither knows which way the screen was built.
      self.assertEqual(one.nativeOrientation(), way.PrimaryOrientation)
      picture = one.grabWindow(0, 0, 0, 30, 20)
      dots = one.devicePixelRatio()
      self.assertEqual(picture.size(), QSize(
          round(30 * dots), round(20 * dots)))

  def test_two_screens(self) -> None:
    """A window, a surface and a context go from one screen to the other:
    in a program of its own, as no machine has to have two."""
    self.write('two.json', SCREENS)
    out = subprocess.run(
        [sys.executable, '-c', MOVED], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=100, env=dict(
            os.environ, PYTHONPATH=os.pathsep.join(sys.path),
            QT_QPA_PLATFORM='offscreen:configfile=two.json'))
    self.assertEqual(out.returncode, 0, out.stderr.decode())
    self.assertEqual(out.stdout.decode().splitlines(), [
        'left right 800 True', 'True', 'True [True]', 'True', 'True [True]',
        'True', 'True []'])

  def test_cursor(self) -> None:
    """The two pictures a cursor is made of, and a cursor on a screen."""
    way = Qt.ReturnByValueConstant.ReturnByValue
    bits, mask = QBitmap(8, 8), QBitmap(8, 8)
    bits.fill(Qt.GlobalColor.color1)
    mask.fill(Qt.GlobalColor.color0)
    painter = QPainter(mask)
    painter.setPen(Qt.GlobalColor.color1)
    painter.drawPoint(3, 4)
    painter.end()
    one = QCursor(bits, mask, 1, 2)
    first, second = one.bitmap(way).toImage(), one.mask(way).toImage()
    self.assertEqual(first, bits.toImage())
    self.assertEqual(second, mask.toImage())
    self.assertNotEqual(first, second)
    if QGuiApplication.platformName() in KNOWN:
      screen = QGuiApplication.primaryScreen()
      before = QCursor.pos()
      self.addCleanup(QCursor.setPos, before)
      QCursor.setPos(screen, QPoint(33, 44))
      self.assertEqual(QCursor.pos(screen), QPoint(33, 44))
      self.assertEqual(QCursor.pos(), QPoint(33, 44))
      QCursor.setPos(screen, 55, 66)
      self.assertEqual(QCursor.pos(screen), QPoint(55, 66))

  def test_clipboard(self) -> None:
    """Pictures and texts of a kind, and what a desktop has besides."""
    one, mode = QGuiApplication.clipboard(), QClipboard.Mode
    name = QGuiApplication.platformName()
    if name in KNOWN:
      #  X11 has a second one, of what is selected; only macOS a third.
      self.assertIs(one.supportsSelection(), name == 'xcb')
      self.assertFalse(one.supportsFindBuffer())
      self.assertFalse(one.ownsFindBuffer())
      self.assertFalse(one.ownsSelection())
    if name != 'offscreen':
      self.skipTest('the clipboard of a real desktop is left alone')
    self.addCleanup(one.clear)
    picture = QPixmap(5, 4)
    picture.fill(RED)
    one.setPixmap(picture)
    self.assertEqual(one.pixmap().size(), QSize(5, 4))
    self.assertEqual(one.pixmap().toImage().pixelColor(2, 2), RED)
    self.assertEqual(one.image().pixelColor(2, 2), RED)
    one.setText('needle')
    self.assertEqual(one.text('plain', mode.Clipboard), ('needle', 'plain'))
    self.assertEqual(one.text('html', mode.Clipboard)[0], '')
    self.assertEqual(one.text(''), ('needle', 'plain'))
    self.assertTrue(one.pixmap().isNull())

  def test_surfaces_nobody_sees(self) -> None:
    """What OpenGL draws on without a window."""
    one, shape = QOffscreenSurface(), QSurfaceFormat()
    shape.setDepthBufferSize(17)
    shape.setSamples(2)
    one.setFormat(shape)
    self.assertEqual(one.requestedFormat().depthBufferSize(), 17)
    self.assertEqual(one.requestedFormat().samples(), 2)
    self.assertEqual(one.surfaceClass(), QSurface.SurfaceClass.Offscreen)
    self.assertEqual(QWindow().surfaceClass(), QSurface.SurfaceClass.Window)
    self.assertIs(one.screen(), QGuiApplication.primaryScreen())
    self.assertIsNone(one.resolveInterface('QNoSuchSurface', 1))
    own = Unseen()
    self.assertEqual(own.surfaceType(), QSurface.SurfaceType.OpenGLSurface)
    self.assertEqual(own.size(), QOffscreenSurface().size())
    self.assertEqual(own.asked, ['surfaceType', 'size'])
    self.assertIsInstance(one.screen(), QScreen)
