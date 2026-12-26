"""
TestQWaylandXdgShell asks each function of QWaylandXdgShell what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandXdgShell
from cutienator.QtWaylandCompositor import QWaylandXdgSurface

from tests.charon_test import CharonTest


class TestQWaylandXdgShell(CharonTest):
  """The functions of QWaylandXdgShell."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandXdgShell()
    self.other = QWaylandXdgShell()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandXdgShell::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandXdgShell.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandXdgShell.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandXdgShell.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandXdgShell.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandXdgShell::interface()
    self.assertIsNotNone(QWaylandXdgShell.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandXdgShell::interfaceName()
    self.assertAnswer(
        QWaylandXdgShell.interfaceName(), QByteArray(b'xdg_wm_base'))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandXdgShell::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandXdgShell answers."""
    #  QWaylandXdgShell::QWaylandXdgShell()
    made = QWaylandXdgShell()
    #  QWaylandXdgShell::QWaylandXdgShell(QWaylandCompositor *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandXdgShell(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandXdgShell(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgShell::initialize()
    one.initialize()
    other.initialize()

  def test_xdg_surface_created(self) -> None:
    """What 'xdgSurfaceCreated' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgShell::xdgSurfaceCreated(QWaylandXdgSurface
    #      *xdgSurface)
    xdgSurface = QWaylandXdgSurface()
    self.assertEmits(one.xdgSurfaceCreated, (xdgSurface,), (xdgSurface,))
    xdgSurface2 = QWaylandXdgSurface()
    self.assertEmits(other.xdgSurfaceCreated, (xdgSurface2,), (xdgSurface2,))

  def test_pong(self) -> None:
    """What 'pong' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgShell::pong(uint serial)
    self.assertEmits(one.pong, (2,), (2,))
    self.assertEmits(other.pong, (3,), (3,))

class TestQWaylandXdgShellOfQt(TestQWaylandXdgShell):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
