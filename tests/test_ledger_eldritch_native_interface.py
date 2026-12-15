"""
TestLedgerEldritchNativeInterface tests what was written by hand on
2026-12-15 for what Qt's platform has of the system's own: the eldritch class
QPlatformNativeInterface of QtGui and 'platformNativeInterface' of
QGuiApplication. One function it gives has Qt's platform 'offscreen' take a
screen away as the program runs, so it tests too that a QPlatformScreen whose
screen was unplugged is refused, where the program ended before. They run
against the real target file, with no display. 'display' of a screen is never
asked for: 'offscreen' opens a connection to the real display for it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import json
import os
import re
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  Every name Qt's header offers a program, the signal last.
_NAMES = (
  'tr', 'nativeResourceForIntegration', 'nativeResourceForContext',
  'nativeResourceForScreen', 'nativeResourceForWindow',
  'nativeResourceForBackingStore', 'nativeResourceForCursor',
  'nativeResourceFunctionForIntegration', 'nativeResourceFunctionForContext',
  'nativeResourceFunctionForScreen', 'nativeResourceFunctionForWindow',
  'nativeResourceFunctionForBackingStore', 'platformFunction',
  'windowProperties', 'windowProperty', 'setWindowProperty',
  'windowPropertyChanged')


class TestLedgerEldritchNativeInterface(BaseTest):
  """What Qt's platform has of the system's own."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and whether a program before it had none."""
    from cutienator.QtGui import QGuiApplication
    cls.before = QGuiApplication.platformNativeInterface()
    cls.app = QGuiApplication.instance()
    cls.made = cls.app is None
    if cls.made:
      cls.app = QGuiApplication(sys.argv[:1])
    cls.interface = QGuiApplication.platformNativeInterface()

  def _needOffscreen(self) -> None:
    """Skips a test that asks for what 'offscreen' alone has, or that
    changes the screens."""
    from cutienator.QtGui import QGuiApplication
    if QGuiApplication.platformName() != 'offscreen':
      self.skipTest("this asks Qt's platform 'offscreen' alone")

  def _setScreens(self, *names: str) -> None:
    """Has the platform take these screens, side by side, by the function of
    C++ it gives for 'setConfiguration'."""
    from cutienator.QtCore import QByteArray, QJsonDocument
    address = self.interface.nativeResourceForIntegration(
      QByteArray(b'setConfiguration'))
    call = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)(address)
    screens = [dict(name=name, x=640 * place, y=0, width=640, height=480)
               for place, name in enumerate(names)]
    text = json.dumps(dict(screens=screens)).encode()
    given = QJsonDocument.fromJson(QByteArray(text)).object()
    call(given.uglySide.getAddress(), self.interface.uglySide.getAddress())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The class  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """The class is in the package of QtGui, built on QObject, has every
    name Qt offers a program, and cannot be made."""
    from cutienator import QtGui
    from cutienator.QtCore import QObject
    from cutienator.cute import EldritchError, MetaCute
    cls = QtGui.QPlatformNativeInterface
    self.assertIn('QPlatformNativeInterface', QtGui.__all__)
    self.assertEqual(cls.__qt_class__, 'QPlatformNativeInterface')
    self.assertTrue(issubclass(cls, QObject))
    self.assertTrue(MetaCute.isEldritch(cls))
    with self.assertRaises(EldritchError):
      cls()
    for name in _NAMES:
      self.assertIn(name, vars(cls))
      self.assertIn("'%s'" % name, cls.__doc__)
    self.assertIn('%d names in' % len(_NAMES), cls.__doc__)

  def test_every_ritual_has_a_sigil_and_is_named(self) -> None:
    """Each ritual is written once, has its sigil, and is named in the
    class file; so is the one of QGuiApplication."""
    here = os.path.dirname(os.path.abspath(__file__))
    package = os.path.join(here, '..', 'src', 'cutienator')
    folder = os.path.join(package, 'occult', 'rituals', 'QtGuiRituals')
    stem = 'q_platform_native_interface'
    with open(os.path.join(package, 'QtGui', '_%s.py' % stem)) as file:
      named = re.findall(r"'(ritual_cute_\w+)'", file.read())
    with open(os.path.join(folder, '%s.cpp' % stem)) as file:
      written = re.findall(r'(ritual_cute_\w+)\(', file.read())
    with open(os.path.join(folder, '%s.json' % stem)) as file:
      self.assertEqual(written, [*json.load(file)['sigils']])
    self.assertEqual(len(written), 18)
    self.assertEqual(sorted(named), sorted(written))
    name = 'ritual_cute_gui_application_native_interface'
    with open(os.path.join(folder, 'q_gui_application.cpp')) as file:
      self.assertEqual(file.read().count('%s(' % name), 1)
    with open(os.path.join(folder, 'q_gui_application.json')) as file:
      self.assertIn(name, json.load(file)['sigils'])

  def test_there_is_one_in_a_program(self) -> None:
    """None before there is an application, and then the same cute object
    each time."""
    from cutienator.QtGui import QGuiApplication, QPlatformNativeInterface
    if self.made:
      self.assertIsNone(self.before)
    self.assertIs(type(self.interface), QPlatformNativeInterface)
    self.assertIs(QGuiApplication.platformNativeInterface(), self.interface)
    self.assertEqual(self.interface.tr('a text'), 'a text')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What is asked for  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_address_or_none(self) -> None:
    """What the platform knows comes as a whole number, what it does not
    know as None; bytes are a name, and text or None is none."""
    from cutienator.QtCore import QByteArray
    self._needOffscreen()
    get = self.interface.nativeResourceForIntegration
    given = get(QByteArray(b'setConfiguration'))
    self.assertIs(type(given), int)
    self.assertNotEqual(given, get(QByteArray(b'configuration')))
    self.assertIsNone(get(QByteArray(b'nothing of the kind')))
    self.assertIsNone(get(QByteArray()))
    self.assertEqual(get(b'setConfiguration'), given)
    for wrong in (None, 'setConfiguration', 3):
      with self.assertRaises(DispatchException):
        get(wrong)

  def test_functions_of_the_platform(self) -> None:
    """'offscreen' has no function of C++ under any of the names."""
    from cutienator.QtCore import QByteArray
    self._needOffscreen()
    name = QByteArray(b'setmargins')
    for end in ('Integration', 'Context', 'Screen', 'Window',
                'BackingStore'):
      ask = getattr(self.interface, 'nativeResourceFunctionFor%s' % end)
      self.assertIsNone(ask(name))
      with self.assertRaises(DispatchException):
        ask(None)
    self.assertIsNone(self.interface.platformFunction(name))

  def test_things_of_the_program(self) -> None:
    """A window, created or not, a screen, a cursor, a backing store and a
    context are asked of; None is refused for each but the window."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtGui import QBackingStore, QCursor, QGuiApplication
    from cutienator.QtGui import QOpenGLContext, QWindow
    self._needOffscreen()
    name, window = QByteArray(b'handle'), QWindow()
    interface = self.interface
    self.assertIsNone(interface.nativeResourceForWindow(name, window))
    window.create()
    self.assertIsNone(interface.nativeResourceForWindow(name, window))
    self.assertIsNone(interface.nativeResourceForWindow(name, None))
    for ask, what in (
        (interface.nativeResourceForScreen, QGuiApplication.primaryScreen()),
        (interface.nativeResourceForCursor, QCursor()),
        (interface.nativeResourceForBackingStore, QBackingStore(window)),
        (interface.nativeResourceForContext, QOpenGLContext())):
      self.assertIsNone(ask(name, what))
      with self.assertRaises(DispatchException):
        ask(name, None)

  def test_no_window_where_qt_reads_one(self) -> None:
    """None for the window is taken for what belongs to no window, and
    refused where Qt's platform would read through it."""
    check = self.interface._checkNoWindow
    for platform, name in (
        ('xcb', 'display'), ('xcb', 'Connection'), ('xcb', 'screen'),
        ('wayland', 'display'), ('wayland-egl', 'compositor'),
        ('windows', 'handle'), ('offscreen', 'anything')):
      self.assertIsNone(check(platform, name))
    for platform, name, words in (
        ('xcb', 'vksurface', "'display', 'connection', 'screen'"),
        ('xcb', 'egldisplay', "'display', 'connection', 'screen'"),
        ('wayland', 'surface', "'display', 'compositor'"),
        ('wayland-egl', 'connection', "'display', 'compositor'"),
        ('cocoa', 'nsview', 'is nothing')):
      with self.assertRaises(ValueError) as caught:
        check(platform, name)
      self.assertIn("'%s'" % name, str(caught.exception))
      self.assertIn("platform '%s'" % platform, str(caught.exception))
      self.assertIn(words, str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Properties of a window # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_properties_of_a_window(self) -> None:
    """Every platform but Wayland has none: an empty map, an empty QVariant
    and never the default."""
    from cutienator.QtCore import QMap, QVariant
    from cutienator.QtGui import QWindow
    self._needOffscreen()
    window = QWindow()
    window.create()
    handle, interface = window.handle(), self.interface
    found = interface.windowProperties(handle)
    self.assertIsInstance(found, QMap[str, QVariant])
    self.assertEqual(len(found), 0)
    self.assertIsNone(
      interface.setWindowProperty(handle, 'name', QVariant(3)))
    self.assertFalse(interface.windowProperty(handle, 'name').isValid())
    given = interface.windowProperty(handle, 'name', QVariant(5))
    self.assertFalse(given.isValid())
    for wrong in (None, window):
      with self.assertRaises(DispatchException):
        interface.windowProperties(wrong)
      with self.assertRaises(DispatchException):
        interface.windowProperty(wrong, 'name')
      with self.assertRaises(DispatchException):
        interface.setWindowProperty(wrong, 'name', QVariant(3))
    window.destroy()
    with self.assertRaises(RuntimeError):
      interface.windowProperties(handle)

  def test_the_signal(self) -> None:
    """The signal hands on the one cute object of the platform's window and
    the name."""
    from cutienator.QtGui import QWindow
    self._needOffscreen()
    window, told = QWindow(), []
    window.create()
    handle = window.handle()

    def tell(which: Any, name: str) -> None:
      """Notes what the signal hands on."""
      told.append((which is handle, name))

    self.interface.windowPropertyChanged.connect(tell)
    self.interface.windowPropertyChanged.emit(handle, 'color')
    self.interface.windowPropertyChanged.disconnect(tell)
    self.interface.windowPropertyChanged.emit(handle, 'color')
    self.assertEqual(told, [(True, 'color')])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A screen unplugged # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_screen_is_unplugged(self) -> None:
    """What is behind an unplugged screen is refused, as the screen is, and
    a window on it goes on on the one that is left."""
    from cutienator.QtGui import QWindow
    self._needOffscreen()
    self.addCleanup(self._setScreens, '')
    self._setScreens('left', 'right')
    left, right = self.app.screens()
    self.assertEqual((left.name(), right.name()), ('left', 'right'))
    behind, cursor = right.handle(), right.handle().cursor()
    self.assertIs(behind, right.handle())
    self.assertIs(behind.screen(), right)
    self.assertIn(behind, [*left.handle().virtualSiblings()])
    window = QWindow()
    window.setGeometry(700, 100, 200, 100)
    window.create()
    self.assertIs(window.handle().screen(), behind)
    self._setScreens('left')
    self.assertEqual([one.name() for one in self.app.screens()], ['left'])
    for ask in (behind.name, behind.geometry, behind.modes, behind.screen):
      with self.assertRaises(RuntimeError) as caught:
        ask()
      self.assertIn('QPlatformScreen', str(caught.exception))
    for ask in (right.name, cursor.pos):
      with self.assertRaises(RuntimeError):
        ask()
    self.assertIs(window.screen(), left)
    self.assertIs(window.handle().screen(), left.handle())

  def test_what_is_behind_a_screen_is_one_object(self) -> None:
    """It is one cute object for as long as it is held, holds its screen,
    and is made anew after."""
    from cutienator.QtGui import QGuiApplication, QPlatformScreen
    screen = QGuiApplication.primaryScreen()
    behind = screen.handle()
    self.assertIs(type(behind), QPlatformScreen)
    self.assertIs(behind, screen.handle())
    self.assertIs(screen.__platform_side__(), behind)
    del behind
    gc.collect()
    self.assertIsNone(screen.__platform_side__())
    self.assertIs(screen.handle().screen(), screen)
