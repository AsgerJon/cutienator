"""
TestExtensions asks the classes of QtWaylandCompositor that Qt builds on a
class template what they have from the class below it. By hand: see the
ledger's P339.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any
from unittest import SkipTest

from worktoy.waitaminute import TypeException

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.QtGui import QGuiApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

EXTENSIONS = (
    'IdleInhibitManagerV1', 'IviApplication', 'QtTextInputMethodManager',
    'QtShell', 'QtWindowManager', 'TextInputManager', 'TextInputManagerV3',
    'Viewporter', 'XdgDecorationManagerV1', 'XdgOutputManagerV1')
INPUTS = ('QtTextInputMethod', 'TextInput', 'TextInputV3')
SHELLS = ('WlShell', 'XdgShell')
SURFACES = ('IviSurface', 'QtShellSurface', 'WlShellSurface', 'XdgSurface')
#  Those Qt gives no 'interfaceName', by which 'findIn' looks.
NAMELESS = ('IdleInhibitManagerV1', 'Viewporter', 'XdgDecorationManagerV1',
            'XdgOutputManagerV1')


class TestExtensions(KeptTest, InFolder):
  """19 classes, as QWaylandXdgShell."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, where Qt has the package."""
    super().setUpClass()
    for name in ('QtWaylandCompositor', 'QtWaylandCompositorQtShell'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def setUp(self) -> None:
    """Sockets lie in the folder of the test."""
    super().setUp()
    before = os.environ.get('XDG_RUNTIME_DIR')
    os.chmod(self.folder, 0o700)
    os.environ['XDG_RUNTIME_DIR'] = self.folder
    if before is None:
      self.addCleanup(os.environ.pop, 'XDG_RUNTIME_DIR', None)
    else:
      self.addCleanup(os.environ.__setitem__, 'XDG_RUNTIME_DIR', before)

  @staticmethod
  def kind(name: str) -> Any:
    """Gives a class by its name."""
    from cutienator import QtWaylandCompositor, QtWaylandCompositorQtShell
    if name.startswith('QtShell'):
      return getattr(QtWaylandCompositorQtShell, 'QWayland%s' % name)
    return getattr(QtWaylandCompositor, 'QWayland%s' % name)

  def give(self, kind: Any, server: Any) -> Any:
    """Makes one for a compositor, and has Qt add it there."""
    if 'Decoration' in kind.__name__ or 'Decoration' in (
        kind.__bases__[0].__name__):
      #  Qt gives it no constructor that takes one.
      with self.assertRaises(TypeError):
        kind(server)
      one = kind()
      one.setExtensionContainer(server)
      #  Every other constructor posts this one.
      QCoreApplication.postEvent(one, QEvent(QEvent.Type.Polish))
    else:
      one = kind(server)
    return one

  def test_base(self) -> None:
    """Each is built on what Qt builds it on."""
    for names, base in (
        (EXTENSIONS, 'CompositorExtension'), (INPUTS, 'CompositorExtension'),
        (SHELLS, 'Shell'), (SURFACES, 'ShellSurface')):
      for name in names:
        with self.subTest(name=name):
          self.assertIs(self.kind(name).__bases__[0], self.kind(base))
          self.assertTrue(issubclass(self.kind(name), QObject))

  def test_what_an_object_has(self) -> None:
    """One is a QObject, that Python calls by its functions."""
    for name in (*EXTENSIONS, *SHELLS, *SURFACES):
      with self.subTest(name=name):
        above, one, gone = QObject(), self.kind(name)(), []
        one.setObjectName('mine')
        self.assertEqual(one.objectName(), 'mine')
        self.assertFalse(one.isInitialized())
        self.assertIsNone(one.extensionContainer())
        one.destroyed.connect(lambda *_: gone.append(name))
        one.setParent(above)
        self.assertIs(one.parent(), above)
        self.assertEqual(one.extensionInterface(), type(one).interface())
        self.assertNotIn(one.extensionInterface(), (None, 0))
        above.deleteLater()
        self.app.sendPostedEvents(above, QEvent.Type.DeferredDelete.value)
        self.assertEqual(gone, [name])

  def test_found(self) -> None:
    """Each is found in its compositor, by its class and by its name."""
    from cutienator.QtWaylandCompositor import QWaylandCompositor
    for name in (*EXTENSIONS, *SHELLS):
      with self.subTest(name=name):
        kind, server = self.kind(name), QWaylandCompositor()
        server.setSocketName(b'charon-' + name.encode())
        server.create()
        if name in NAMELESS:
          self.assertFalse(hasattr(kind, 'findIn'))
          one = self.give(kind, server)
          self.until(one.isInitialized)
          self.assertIs(server.extension(kind.interface()), one)
          continue
        self.assertIsNone(kind.findIn(server))
        self.assertIsNone(kind.findIn(None))
        one = self.give(kind, server)
        self.until(one.isInitialized)
        self.assertIs(kind.findIn(server), one)
        self.assertIs(server.extension(kind.interfaceName()), one)
        self.assertEqual(
            [each for each in server.extensions() if each is one], [one])
        self.assertIs(one.extensionContainer(), server)
        with self.assertRaises(TypeException):
          kind.findIn(QObject())

  def test_of_a_program(self) -> None:
    """What a class of a program writes, Qt calls."""
    from cutienator.QtWaylandCompositor import QWaylandCompositor
    for name in (*EXTENSIONS, *SHELLS):
      with self.subTest(name=name):
        kind, seen = self.kind(name), []

        class Own(kind):
          """Notes what comes to it."""

          def initialize(self) -> None:
            """Notes it, and does what Qt does."""
            seen.append('initialize')
            super().initialize()

          def event(self, event: QEvent) -> bool:
            """Notes one of a program."""
            if event.type() == QEvent.Type.User:
              seen.append('event')
              return True
            return super().event(event)

        server = QWaylandCompositor()
        server.setSocketName(b'charon-' + name.encode())
        one = self.give(Own, server)
        QCoreApplication.sendEvent(one, QEvent(QEvent.Type.User))
        self.assertEqual(seen, ['event'])
        server.create()
        self.until(one.isInitialized)
        self.assertEqual(seen, ['event', 'initialize'])

  def test_focus_of_a_shell(self) -> None:
    """What a shell has from QWaylandShell."""
    for name in SHELLS:
      policy, one = self.kind('Shell').FocusPolicy, self.kind(name)()
      self.assertKept(one, 'focusPolicy', policy.ManualFocus,
                      policy.AutomaticFocus)

  def test_surface_private(self) -> None:
    """A class of a program cannot write what Qt keeps private."""
    for name in SURFACES:
      own = type('Own', (self.kind(name),), {
          'initialize': lambda self, *args: None})
      with self.assertRaises(NotImplementedError):
        own().objectName()

  def test_no_item(self) -> None:
    """A surface is shown by an item that has it, and by no other."""
    from cutienator.QtWaylandCompositor import QWaylandQuickShellSurfaceItem
    for name in ('IviSurface', 'QtShellSurface', 'WlShellSurface'):
      for item in (None, QWaylandQuickShellSurfaceItem()):
        with self.assertRaises(ValueError):
          self.kind(name)().createIntegration(item)
