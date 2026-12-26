"""
TestQWaylandQtTextInputMethodManager asks each function of
QWaylandQtTextInputMethodManager what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandQtTextInputMethodManager

from tests.charon_test import CharonTest


class TestQWaylandQtTextInputMethodManager(CharonTest):
  """The functions of QWaylandQtTextInputMethodManager."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandQtTextInputMethodManager()
    self.other = QWaylandQtTextInputMethodManager()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandQtTextInputMethodManager::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QWaylandQtTextInputMethodManager.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandQtTextInputMethodManager.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QWaylandQtTextInputMethodManager.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandQtTextInputMethodManager.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface
    #      *QWaylandQtTextInputMethodManager::interface()
    self.assertIsNotNone(QWaylandQtTextInputMethodManager.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandQtTextInputMethodManager::interfaceName()
    self.assertAnswer(
        QWaylandQtTextInputMethodManager.interfaceName(),
        QByteArray(b'qt_text_input_method_manager_v1'))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandQtTextInputMethodManager::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandQtTextInputMethodManager answers."""
    #  QWaylandQtTextInputMethodManager::QWaylandQtTextInputMethodManager()
    made = QWaylandQtTextInputMethodManager()
    #  QWaylandQtTextInputMethodManager::QWaylandQtTextInputMethodManager(QWa
    #      ylandCompositor *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandQtTextInputMethodManager(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandQtTextInputMethodManager(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandQtTextInputMethodManager::initialize()
    one.initialize()
    other.initialize()

class TestQWaylandQtTextInputMethodManagerOfQt(
    TestQWaylandQtTextInputMethodManager):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
