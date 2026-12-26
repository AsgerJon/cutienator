"""
TestLedgerEldritchScreen tests what was written by hand on 2026-12-15 for
what Qt's platform has behind a screen: the eldritch classes
QPlatformScreen, with its struct 'Mode', and QPlatformCursor of QtGui,
'handle' of QScreen and 'screen' of QPlatformSurface. They run against the
real target file, on Qt's platform 'offscreen', which needs no display; two
screens and the pointer of the mouse are tried in programs of their own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import json
import os
import re
import subprocess
import sys
import tempfile
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The functions Qt's headers offer a program, and what is written for them:
#  the class, the stem of its file, the functions, how many rituals its
#  ritual files have and the stems of those.
_CLASSES = (
  ('QPlatformScreen', '_q_platform_screen', (
    'isPlaceholder', 'grabWindow', 'geometry', 'availableGeometry', 'depth',
    'format', 'colorSpace', 'physicalSize', 'logicalDpi', 'logicalBaseDpi',
    'devicePixelRatio', 'refreshRate', 'nativeOrientation', 'orientation',
    'topLevelAt', 'windows', 'virtualSiblings', 'screenForPosition',
    'screen', 'platformScreenForWindow', 'name', 'manufacturer', 'model',
    'serialNumber', 'cursor', 'subpixelAntialiasingTypeHint', 'powerState',
    'setPowerState', 'modes', 'currentMode', 'preferredMode',
    'angleBetween', 'transformBetween', 'mapBetween', 'overrideDpi'),
   52, ('q_platform_screen', 'q_platform_screen__mode')),
  ('QPlatformCursor', '_q_platform_cursor', (
    'pointerEvent', 'changeCursor', 'setOverrideCursor',
    'clearOverrideCursor', 'pos', 'setPos', 'size', 'capabilities',
    'setCapabilities', 'setCapability'),
   10, ('q_platform_cursor',)),
  ('QPlatformSurface', '_q_platform_surface', (
    'format', 'surface', 'screen'), 4, ('q_platform_surface',)),
)

#  Two screens, as Qt's platform 'offscreen' reads them.
_SCREENS = {
  'synchronousWindowSystemEvents': True, 'windowFrameMargins': False,
  'screens': [
    {'name': 'left', 'x': 0, 'y': 0, 'width': 800, 'height': 600},
    {'name': 'right', 'x': 800, 'y': 0, 'width': 1024, 'height': 768,
     'logicalDpi': 192, 'logicalBaseDpi': 96, 'dpr': 2.0,
     'availableGeometry': {
       'x': 800, 'y': 40, 'width': 1024, 'height': 728}}]}

#  What a program with those two screens runs.
_TWO = """
import sys
from cutienator.QtCore import QList, QPoint
from cutienator.QtGui import QGuiApplication, QPlatformScreen, QWindow
app = QGuiApplication(sys.argv[:1])
left, right = [screen.handle() for screen in app.screens()]
print(left.name(), right.name())
print([one.name() for one in left.virtualSiblings()])
whole, rest = right.geometry(), right.availableGeometry()
print(whole.x(), whole.width(), rest.y(), rest.height())
print(right.logicalDpi(), right.logicalBaseDpi(), right.devicePixelRatio())
print(right.screen().geometry().width())
print(left.screenForPosition(QPoint(900, 10)) is right,
      right.screenForPosition(QPoint(10, 10)) is left,
      left.screenForPosition(QPoint(9999, 10)) is left)
window = QWindow()
window.setScreen(right.screen())
print(QPlatformScreen.platformScreenForWindow(window) is right,
      [one is window for one in right.windows()], left.windows().size())
made = QList[QPlatformScreen]([right, left])
print(made.size(), made.at(0) is right)
"""

#  What a program that moves the pointer of the mouse runs, on 'offscreen'.
_POINTER = """
import gc, sys
from cutienator.QtCore import QEvent, QObject, QPoint, QPointF, Qt
from cutienator.QtGui import QCursor, QGuiApplication, QMouseEvent
from cutienator.QtGui import QPlatformCursor, QRasterWindow
app = QGuiApplication(sys.argv[:1])
assert app.platformName() == 'offscreen'
screen = app.primaryScreen().handle()
cursor = screen.cursor()
print(type(cursor) is QPlatformCursor, cursor is screen.cursor())
print(cursor.pos().x(), cursor.pos().y())
cursor.setPos(QPoint(40, 50))
print(cursor.pos().x(), cursor.pos().y(), QCursor.pos().x(),
      QCursor.pos().y())
print(cursor.size().width(), cursor.size().height())
Capability = QPlatformCursor.Capability
QPlatformCursor.setCapabilities(QPlatformCursor.Capabilities())
print(QPlatformCursor.capabilities() is Capability.NULL)
QPlatformCursor.setCapability(Capability.OverrideCursor)
print(QPlatformCursor.capabilities() is Capability.OverrideCursor)
QPlatformCursor.setCapabilities(Capability.NULL)
print(cursor.capabilities() is Capability.NULL)
shape, window = QCursor(Qt.CursorShape.WaitCursor), QRasterWindow()
window.create()
cursor.setOverrideCursor(shape)
cursor.clearOverrideCursor()
cursor.changeCursor(shape, window)
cursor.changeCursor(None, window)
place = QPointF(1, 2)
cursor.pointerEvent(QMouseEvent(
    QEvent.Type.MouseMove, place, place, Qt.MouseButton.NoButton,
    Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier))
print(shape.shape() is Qt.CursorShape.WaitCursor)
address = cursor.uglySide.getAddress()
del cursor
gc.collect()
plain = QObject._cuteAt(address)
print(type(plain) is QObject, type(screen.cursor()) is QPlatformCursor)
"""

#  What a program on a platform that has nothing behind the pointer runs.
_NO_POINTER = """
import sys
from cutienator.QtGui import QGuiApplication
app = QGuiApplication(sys.argv[:1])
screen = app.primaryScreen().handle()
print(app.platformName(), screen.cursor(), screen.modes().size())
"""


class TestLedgerEldritchScreen(BaseTest):
  """What Qt's platform has behind a screen and the pointer of the mouse."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _getScreen() -> Any:
    """The screen of the program, and what is behind it."""
    from cutienator.QtGui import QGuiApplication
    screen = QGuiApplication.primaryScreen()
    return screen, screen.handle()

  @staticmethod
  def _rect(rect: Any) -> tuple:
    """The four numbers of a QRect."""
    return rect.x(), rect.y(), rect.width(), rect.height()

  def _runApart(self, script: str, platform: str) -> List[str]:
    """Runs a script in a program of its own, on a platform of Qt that
    needs no display, and gives the lines it printed."""
    here = os.path.dirname(os.path.abspath(__file__))
    paths = [os.path.join(here, '..', 'src'), *sys.path]
    env = dict(
        os.environ, QT_QPA_PLATFORM=platform,
        PYTHONPATH=os.pathsep.join(
            os.path.abspath(path) for path in paths if path))
    for name in ('DISPLAY', 'WAYLAND_DISPLAY'):
      env.pop(name, None)
    with tempfile.TemporaryDirectory() as folder:
      with open(os.path.join(folder, 'screens.json'), 'w') as file:
        json.dump(_SCREENS, file)
      done = subprocess.run(
          [sys.executable, '-B', '-c', script], cwd=folder, env=env,
          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    self.assertEqual(done.returncode, 0, done.stderr.decode())
    return done.stdout.decode().splitlines()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The classes  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_classes_are_eldritch(self) -> None:
    """The classes are in the package of QtGui, have every function Qt
    offers a program, leave nothing out, and cannot be made."""
    from cutienator import QtGui
    from cutienator.cute import EldritchError, MetaCute
    for name, _, functions, *__ in _CLASSES:
      cls = getattr(QtGui, name)
      self.assertIn(name, QtGui.__all__)
      self.assertEqual(cls.__qt_class__, name)
      self.assertTrue(MetaCute.isEldritch(cls))
      with self.assertRaises(EldritchError):
        cls()
      for function in functions:
        self.assertIn(function, vars(cls), name)
        self.assertIn("'%s'" % function, cls.__doc__)
      self.assertIn('%d in all' % len(functions), cls.__doc__)
      self.assertNotIn('What is left out', cls.__doc__)

  def test_every_ritual_has_a_sigil_and_is_named(self) -> None:
    """Each ritual is written once, has its sigil, and is named in the
    class file; so is the one of 'QScreen.handle'."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    for _, classStem, __, count, stems in _CLASSES:
      with open(os.path.join(package, 'QtGui', classStem + '.py')) as file:
        named = re.findall(r"'(ritual_cute_\w+)'", file.read())
      written, sigils = [], []
      for stem in stems:
        with open(os.path.join(folder, '%s.cpp' % stem)) as file:
          written += re.findall(r'(ritual_cute_\w+)\(', file.read())
        with open(os.path.join(folder, '%s.json' % stem)) as file:
          #  The type of its address is asked for by QDebug.
          sigils += [one for one in json.load(file)['sigils']
                     if not one.startswith('ritual_address_type_')]
      self.assertEqual(written, sigils)
      #  Those of a list for Qt's meta-type system are found by the name
      #  of the one making it; see 'CuteContainer.getMetaRitual'.
      written = [each for each in written if '_list_meta_' not in each]
      self.assertEqual(len(written), count)
      self.assertEqual(sorted(set(named)), sorted(written))
    with open(os.path.join(folder, 'q_screen.cpp')) as file:
      self.assertEqual(file.read().count('ritual_cute_screen_handle('), 1)
    with open(os.path.join(folder, 'q_screen.json')) as file:
      self.assertIn('ritual_cute_screen_handle', json.load(file)['sigils'])

  def test_the_members_have_the_numbers_of_qt(self) -> None:
    """The members of the enumerating classes, in the order Qt has them."""
    from cutienator.QtGui import QPlatformCursor, QPlatformScreen
    kinds = QPlatformScreen.SubpixelAntialiasingType
    self.assertEqual([(one.name, one.value) for one in kinds], [
      ('Subpixel_None', 0), ('Subpixel_RGB', 1), ('Subpixel_BGR', 2),
      ('Subpixel_VRGB', 3), ('Subpixel_VBGR', 4)])
    states = QPlatformScreen.PowerState
    self.assertEqual([(one.name, one.value) for one in states], [
      ('PowerStateOn', 0), ('PowerStateStandby', 1),
      ('PowerStateSuspend', 2), ('PowerStateOff', 3)])
    self.assertEqual(QPlatformCursor.Capability.OverrideCursor.value, 1)
    self.assertIs(
        QPlatformCursor.Capabilities, QPlatformCursor.Capability)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QPlatformScreen  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_screen_gives_what_is_behind_it(self) -> None:
    """'handle' gives one cute object for as long as it is held, which
    knows its screen and answers as the QScreen does."""
    from cutienator.QtGui import QPlatformScreen
    screen, handle = self._getScreen()
    self.assertIsInstance(handle, QPlatformScreen)
    self.assertIs(handle, screen.handle())
    self.assertIs(handle.screen(), screen)
    self.assertFalse(handle.isPlaceholder())
    self.assertEqual(handle.name(), screen.name())
    self.assertEqual(handle.manufacturer(), screen.manufacturer())
    self.assertEqual(handle.model(), screen.model())
    self.assertEqual(handle.serialNumber(), screen.serialNumber())
    self.assertEqual(handle.depth(), screen.depth())
    #  A QScreen says 60 where the system names no rate, as a screen in
    #  memory.
    rate = handle.refreshRate()
    self.assertEqual(rate if rate >= 1. else 60., screen.refreshRate())
    self.assertEqual(
        handle.physicalSize().width(), screen.physicalSize().width())
    self.assertEqual(
        self._rect(handle.geometry())[2],
        screen.geometry().width() * screen.devicePixelRatio())
    self.assertTrue(
        handle.geometry().contains(handle.availableGeometry()))

  def test_what_the_platform_offscreen_says(self) -> None:
    """The answers of Qt's platform 'offscreen', whose screen is always
    the same."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QGuiApplication, QImage, QPlatformScreen
    if QGuiApplication.platformName() != 'offscreen':
      self.skipTest("the program runs on another platform of Qt")
    _, handle = self._getScreen()
    self.assertEqual(handle.depth(), 32)
    self.assertIs(handle.format(), QImage.Format.Format_RGB32)
    self.assertTrue(handle.colorSpace().isValid())
    self.assertEqual(handle.logicalDpi(), (96.0, 96.0))
    self.assertEqual(handle.logicalBaseDpi(), (96.0, 96.0))
    self.assertEqual(handle.devicePixelRatio(), 1.0)
    primary = Qt.ScreenOrientation.PrimaryOrientation
    self.assertIs(handle.nativeOrientation(), primary)
    self.assertIs(handle.orientation(), primary)
    self.assertIsInstance(
        handle.subpixelAntialiasingTypeHint(),
        QPlatformScreen.SubpixelAntialiasingType)
    grabbed = handle.grabWindow(0, 0, 0, 30, 20)
    self.assertEqual((grabbed.width(), grabbed.height()), (30, 20))
    #  Never on another platform: there it may turn a real screen off.
    states = QPlatformScreen.PowerState
    handle.setPowerState(states.PowerStateOff)
    self.assertIs(handle.powerState(), states.PowerStateOn)

  def test_the_modes_of_a_screen(self) -> None:
    """The modes come as a cute list of 'Mode', and the two places named
    are in it."""
    from cutienator.QtCore import QList
    from cutienator.QtGui import QPlatformScreen
    _, handle = self._getScreen()
    modes = handle.modes()
    self.assertIsInstance(modes, QList[QPlatformScreen.Mode])
    for place in (handle.currentMode(), handle.preferredMode()):
      mode = modes.at(place)
      self.assertIsInstance(mode, QPlatformScreen.Mode)
      self.assertEqual(
          mode.size.width(), handle.geometry().width())
      self.assertEqual(mode.refreshRate, handle.refreshRate())

  def test_the_windows_on_a_screen(self) -> None:
    """A window is found by its place and its screen, and the surface of
    the window knows the same screen."""
    from cutienator.QtCore import QPoint, Qt
    from cutienator.QtGui import QGuiApplication, QPlatformScreen
    from cutienator.QtGui import QRasterWindow
    if QGuiApplication.platformName() != 'offscreen':
      self.skipTest("no window is shown on a display")
    _, handle = self._getScreen()
    window = QRasterWindow()
    window.setFlags(Qt.WindowType.FramelessWindowHint)
    window.setGeometry(310, 320, 100, 50)
    self.assertIsNone(handle.topLevelAt(QPoint(315, 325)))
    window.show()
    self.app.processEvents()
    self.assertIs(handle.topLevelAt(QPoint(315, 325)), window)
    self.assertTrue(any(one is window for one in handle.windows()))
    self.assertIs(QPlatformScreen.platformScreenForWindow(window), handle)
    self.assertIs(window.surfaceHandle().screen(), handle)
    grabbed = handle.grabWindow(window.winId(), 0, 0, -1, -1)
    self.assertEqual((grabbed.width(), grabbed.height()), (100, 50))
    window.close()

  def test_two_screens(self) -> None:
    """Two screens know each other, what lies where, and how far each is
    scaled; a list of them is made in Python too."""
    lines = self._runApart(_TWO, 'offscreen:configfile=screens.json')
    self.assertEqual(lines, [
      'left right', "['left', 'right']", '800 1024 40 728',
      '(192.0, 192.0) (96.0, 96.0) 2.0', '512', 'True True True',
      'True [True] 0', '2 True'])

  def test_the_statics(self) -> None:
    """An orientation turned into another, as Qt counts it. For the
    primary orientation, which the class alone cannot know, Qt gives what
    changes nothing."""
    from cutienator.QtCore import QPoint, QRect, Qt
    from cutienator.QtGui import QPlatformScreen
    sides = Qt.ScreenOrientation
    wide, tall = sides.LandscapeOrientation, sides.PortraitOrientation
    angle = QPlatformScreen.angleBetween
    self.assertEqual(angle(wide, wide), 0)
    self.assertEqual(angle(wide, tall), 90)
    self.assertEqual(angle(tall, wide), 270)
    self.assertEqual(angle(wide, sides.InvertedLandscapeOrientation), 180)
    self.assertEqual(angle(sides.PrimaryOrientation, wide), 0)
    rect = QRect(1, 2, 30, 20)
    turned = QPlatformScreen.mapBetween(tall, wide, rect)
    self.assertEqual(self._rect(turned), (2, 1, 20, 30))
    same = QPlatformScreen.mapBetween(wide, wide, rect)
    self.assertEqual(self._rect(same), (1, 2, 30, 20))
    transform = QPlatformScreen.transformBetween(tall, wide, rect)
    corner = transform.map(QPoint(0, 0))
    self.assertEqual((corner.x(), corner.y()), (0, 20))
    self.assertTrue(
        QPlatformScreen.transformBetween(wide, wide, rect).isIdentity())

  def test_dots_per_inch_are_a_pair(self) -> None:
    """'overrideDpi' takes two numbers and gives two, and refuses anything
    else before it reaches C++."""
    from cutienator.QtGui import QPlatformScreen
    if not os.environ.get('QT_FONT_DPI', ''):
      self.assertEqual(
          QPlatformScreen.overrideDpi((97, 98.5)), (97.0, 98.5))
    for wrong in ((), (1,), (1, 2, 3)):
      with self.assertRaises(ValueError):
        QPlatformScreen.overrideDpi(wrong)
    for wrong in (('a', 'b'), (1, None), (True, 1)):
      with self.assertRaises(TypeException):
        QPlatformScreen.overrideDpi(wrong)
    for wrong in (None, 5, [1, 2]):
      with self.assertRaises(DispatchException):
        QPlatformScreen.overrideDpi(wrong)

  def test_nothing_is_refused(self) -> None:
    """None is refused wherever Qt reads an object without looking; the
    window of 'platformScreenForWindow' ended the program 3 of 3 times."""
    from cutienator.QtGui import QPlatformScreen
    _, handle = self._getScreen()
    for call in (
        QPlatformScreen.platformScreenForWindow, handle.topLevelAt,
        handle.screenForPosition, handle.setPowerState):
      with self.assertRaises(DispatchException):
        call(None)
    with self.assertRaises(OverflowError):
      handle.grabWindow(-1, 0, 0, -1, -1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QPlatformScreen.Mode # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_mode_is_a_value(self) -> None:
    """A program makes a 'Mode', sets its attributes, copies it and puts
    it in a list; the size is the member itself and keeps the mode."""
    from cutienator.QtCore import QList, QSize
    from cutienator.QtGui import QPlatformScreen
    Mode = QPlatformScreen.Mode
    self.assertEqual(Mode.__qt_class__, 'QPlatformScreen::Mode')
    mode = Mode()
    self.assertFalse(mode.size.isValid())
    self.assertEqual(mode.refreshRate, 0.0)
    mode.size = QSize(640, 480)
    mode.size.setWidth(641)
    mode.refreshRate = 75
    for other in (Mode(mode), copy.copy(mode), copy.deepcopy(mode)):
      other.refreshRate = 59.94
      self.assertEqual(other.size.width(), 641)
      self.assertEqual(other.refreshRate, 59.94)
      self.assertEqual(mode.refreshRate, 75.0)
    modes = QList[Mode]([mode, Mode()])
    self.assertEqual(modes.size(), 2)
    size = modes.at(0).size
    gc.collect()
    self.assertEqual((size.width(), size.height()), (641, 480))

  def test_a_mode_refuses_what_it_does_not_hold(self) -> None:
    """Anything but a QSize and a number is refused and changes
    nothing."""
    from cutienator.QtGui import QPlatformScreen
    mode = QPlatformScreen.Mode()
    for name, wrong in (
        ('size', None), ('size', (1, 2)), ('refreshRate', None),
        ('refreshRate', '60'), ('refreshRate', True)):
      with self.assertRaises(TypeException):
        setattr(mode, name, wrong)
    self.assertFalse(mode.size.isValid())
    self.assertEqual(mode.refreshRate, 0.0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QPlatformCursor  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_pointer_of_the_mouse(self) -> None:
    """The pointer is moved, shaped and asked; a cute QObject that stood
    for it before is no obstacle. In a program of its own, as it changes
    what the whole program has."""
    self.assertEqual(self._runApart(_POINTER, 'offscreen'), [
      'True True', '10 10', '40 50 40 50', '16 16', 'True', 'True', 'True',
      'True', 'True True'])

  def test_a_platform_without_a_pointer(self) -> None:
    """Where the platform has nothing behind the pointer, 'cursor' gives
    None."""
    self.assertEqual(
        self._runApart(_NO_POINTER, 'minimal'), ['minimal None 1'])

  def test_the_pointer_refuses_nothing(self) -> None:
    """None is refused where Qt reads an object without looking, and
    taken for the cursor of 'changeCursor', the plain arrow."""
    from cutienator.QtGui import QCursor, QPlatformCursor
    _, handle = self._getScreen()
    cursor = handle.cursor()
    if cursor is None:
      self.skipTest('this platform has nothing behind the pointer')
    for call in (
        cursor.setPos, cursor.pointerEvent, cursor.setOverrideCursor,
        QPlatformCursor.setCapability, QPlatformCursor.setCapabilities):
      with self.assertRaises(DispatchException):
        call(None)
    with self.assertRaises(DispatchException):
      cursor.changeCursor(QCursor(), None)
