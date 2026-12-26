"""
TestQWaylandTextInputManagerV3 asks each function of
QWaylandTextInputManagerV3 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandTextInputManagerV3

from tests.charon_test import CharonTest


class TestQWaylandTextInputManagerV3(CharonTest):
  """The functions of QWaylandTextInputManagerV3."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandTextInputManagerV3()
    self.other = QWaylandTextInputManagerV3()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandTextInputManagerV3::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QWaylandTextInputManagerV3.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandTextInputManagerV3.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandTextInputManagerV3.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandTextInputManagerV3.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandTextInputManagerV3::interface()
    self.assertIsNotNone(QWaylandTextInputManagerV3.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandTextInputManagerV3::interfaceName()
    self.assertAnswer(
        QWaylandTextInputManagerV3.interfaceName(),
        QByteArray(b'zwp_text_input_manager_v3'))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandTextInputManagerV3::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandTextInputManagerV3 answers."""
    #  QWaylandTextInputManagerV3::QWaylandTextInputManagerV3()
    made = QWaylandTextInputManagerV3()
    #  QWaylandTextInputManagerV3::QWaylandTextInputManagerV3(
    #      QWaylandCompositor *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandTextInputManagerV3(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandTextInputManagerV3(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandTextInputManagerV3::initialize()
    one.initialize()
    other.initialize()

class TestQWaylandTextInputManagerV3OfQt(TestQWaylandTextInputManagerV3):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
