"""
TestQWaylandWlShell asks each function of QWaylandWlShell what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandWlShell
from cutienator.QtWaylandCompositor import QWaylandWlShellSurface

from tests.charon_test import CharonTest


class TestQWaylandWlShell(CharonTest):
  """The functions of QWaylandWlShell."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandWlShell()
    self.other = QWaylandWlShell()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandWlShell::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandWlShell.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandWlShell.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandWlShell.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandWlShell.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandWlShell::interface()
    self.assertIsNotNone(QWaylandWlShell.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandWlShell::interfaceName()
    self.assertAnswer(
        QWaylandWlShell.interfaceName(), QByteArray(b'wl_shell'))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandWlShell::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_shell_surfaces(self) -> None:
    """What 'shellSurfaces' answers."""
    one, other = self.one, self.other
    #  QList<QWaylandWlShellSurface *> QWaylandWlShell::shellSurfaces() const
    self.assertEqual(len(one.shellSurfaces()), 0)
    self.assertEqual(len(other.shellSurfaces()), 0)

  def test_mapped_popups(self) -> None:
    """What 'mappedPopups' answers."""
    one, other = self.one, self.other
    #  QList<QWaylandWlShellSurface *> QWaylandWlShell::mappedPopups() const
    self.assertEqual(len(one.mappedPopups()), 0)
    self.assertEqual(len(other.mappedPopups()), 0)

  def test_popup_client(self) -> None:
    """What 'popupClient' answers."""
    one, other = self.one, self.other
    #  QWaylandClient *QWaylandWlShell::popupClient() const
    self.assertIsNone(one.popupClient())
    self.assertIsNone(other.popupClient())

  def test_made(self) -> None:
    """What a new QWaylandWlShell answers."""
    #  QWaylandWlShell::QWaylandWlShell()
    made = QWaylandWlShell()
    #  QWaylandWlShell::QWaylandWlShell(QWaylandCompositor *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandWlShell(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandWlShell(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShell::initialize()
    one.initialize()
    other.initialize()

  def test_close_all_popups(self) -> None:
    """What 'closeAllPopups' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShell::closeAllPopups()
    one.closeAllPopups()
    other.closeAllPopups()

  def test_wl_shell_surface_created(self) -> None:
    """What 'wlShellSurfaceCreated' answers."""
    one, other = self.one, self.other
    #  void QWaylandWlShell::wlShellSurfaceCreated(QWaylandWlShellSurface
    #      *shellSurface)
    shellSurface = QWaylandWlShellSurface()
    self.assertEmits(
        one.wlShellSurfaceCreated, (shellSurface,), (shellSurface,))
    shellSurface2 = QWaylandWlShellSurface()
    self.assertEmits(
        other.wlShellSurfaceCreated, (shellSurface2,), (shellSurface2,))

class TestQWaylandWlShellOfQt(TestQWaylandWlShell):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
