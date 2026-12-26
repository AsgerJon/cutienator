"""
TestQWaylandXdgOutputManagerV1 asks each function of
QWaylandXdgOutputManagerV1 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandXdgOutputManagerV1

from tests.charon_test import CharonTest


class TestQWaylandXdgOutputManagerV1(CharonTest):
  """The functions of QWaylandXdgOutputManagerV1."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandXdgOutputManagerV1()
    self.other = QWaylandXdgOutputManagerV1()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandXdgOutputManagerV1::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QWaylandXdgOutputManagerV1.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandXdgOutputManagerV1.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandXdgOutputManagerV1.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandXdgOutputManagerV1.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const wl_interface *QWaylandXdgOutputManagerV1::interface()
    self.assertIsNotNone(QWaylandXdgOutputManagerV1.interface())

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandXdgOutputManagerV1::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandXdgOutputManagerV1 answers."""
    #  QWaylandXdgOutputManagerV1::QWaylandXdgOutputManagerV1()
    made = QWaylandXdgOutputManagerV1()
    #  QWaylandXdgOutputManagerV1::QWaylandXdgOutputManagerV1(
    #      QWaylandCompositor *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandXdgOutputManagerV1(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandXdgOutputManagerV1(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandXdgOutputManagerV1::initialize()
    one.initialize()
    other.initialize()

class TestQWaylandXdgOutputManagerV1OfQt(TestQWaylandXdgOutputManagerV1):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
