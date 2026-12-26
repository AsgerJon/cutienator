"""
TestQWaylandTextInputManager asks each function of QWaylandTextInputManager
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
from cutienator.QtWaylandCompositor import QWaylandTextInputManager

from tests.charon_test import CharonTest


class TestQWaylandTextInputManager(CharonTest):
  """The functions of QWaylandTextInputManager."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandTextInputManager()
    self.other = QWaylandTextInputManager()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandTextInputManager::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWaylandTextInputManager.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandTextInputManager.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandTextInputManager.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandTextInputManager.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandTextInputManager::interface()
    self.assertIsNotNone(QWaylandTextInputManager.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandTextInputManager::interfaceName()
    self.assertAnswer(
        QWaylandTextInputManager.interfaceName(),
        QByteArray(b'zwp_text_input_manager_v2'))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandTextInputManager::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandTextInputManager answers."""
    #  QWaylandTextInputManager::QWaylandTextInputManager()
    made = QWaylandTextInputManager()
    #  QWaylandTextInputManager::QWaylandTextInputManager(QWaylandCompositor
    #      *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandTextInputManager(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandTextInputManager(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandTextInputManager::initialize()
    one.initialize()
    other.initialize()

class TestQWaylandTextInputManagerOfQt(TestQWaylandTextInputManager):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
