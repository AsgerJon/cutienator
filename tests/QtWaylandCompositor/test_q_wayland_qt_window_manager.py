"""
TestQWaylandQtWindowManager asks each function of QWaylandQtWindowManager
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandQtWindowManager

from tests.charon_test import CharonTest


class TestQWaylandQtWindowManager(CharonTest):
  """The functions of QWaylandQtWindowManager."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandQtWindowManager()
    self.other = QWaylandQtWindowManager()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandQtWindowManager::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWaylandQtWindowManager.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandQtWindowManager.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandQtWindowManager.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandQtWindowManager.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandQtWindowManager::interface()
    self.assertIsNotNone(QWaylandQtWindowManager.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandQtWindowManager::interfaceName()
    self.assertAnswer(
        QWaylandQtWindowManager.interfaceName(),
        QByteArray(b'qt_windowmanager'))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandQtWindowManager::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_show_is_full_screen(self) -> None:
    """What 'showIsFullScreen' answers."""
    one, other = self.one, self.other
    #  bool QWaylandQtWindowManager::showIsFullScreen() const
    self.assertAnswer(one.showIsFullScreen(), False)
    self.assertAnswer(other.showIsFullScreen(), False)

  def test_set_show_is_full_screen(self) -> None:
    """What 'setShowIsFullScreen' answers."""
    one, other = self.one, self.other
    #  void QWaylandQtWindowManager::setShowIsFullScreen(bool value)
    one.setShowIsFullScreen(True)
    self.assertAnswer(one.showIsFullScreen(), True)
    other.setShowIsFullScreen(False)

  def test_made(self) -> None:
    """What a new QWaylandQtWindowManager answers."""
    #  QWaylandQtWindowManager::QWaylandQtWindowManager()
    made = QWaylandQtWindowManager()
    #  QWaylandQtWindowManager::QWaylandQtWindowManager(QWaylandCompositor
    #      *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandQtWindowManager(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandQtWindowManager(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandQtWindowManager::initialize()
    one.initialize()
    other.initialize()

  def test_show_is_full_screen_changed(self) -> None:
    """What 'showIsFullScreenChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandQtWindowManager::showIsFullScreenChanged()
    self.assertEmits(one.showIsFullScreenChanged, (), ())
    self.assertEmits(other.showIsFullScreenChanged, (), ())

class TestQWaylandQtWindowManagerOfQt(TestQWaylandQtWindowManager):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
