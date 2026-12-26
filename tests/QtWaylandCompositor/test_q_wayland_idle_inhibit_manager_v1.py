"""
TestQWaylandIdleInhibitManagerV1 asks each function of
QWaylandIdleInhibitManagerV1 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandIdleInhibitManagerV1

from tests.charon_test import CharonTest


class TestQWaylandIdleInhibitManagerV1(CharonTest):
  """The functions of QWaylandIdleInhibitManagerV1."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandIdleInhibitManagerV1()
    self.other = QWaylandIdleInhibitManagerV1()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandIdleInhibitManagerV1::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QWaylandIdleInhibitManagerV1.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandIdleInhibitManagerV1.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QWaylandIdleInhibitManagerV1.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandIdleInhibitManagerV1.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandIdleInhibitManagerV1::interface()
    self.assertIsNotNone(QWaylandIdleInhibitManagerV1.interface())

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandIdleInhibitManagerV1::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandIdleInhibitManagerV1 answers."""
    #  QWaylandIdleInhibitManagerV1::QWaylandIdleInhibitManagerV1()
    made = QWaylandIdleInhibitManagerV1()
    #  QWaylandIdleInhibitManagerV1::QWaylandIdleInhibitManagerV1(
    #      QWaylandCompositor *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandIdleInhibitManagerV1(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandIdleInhibitManagerV1(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandIdleInhibitManagerV1::initialize()
    one.initialize()
    other.initialize()

class TestQWaylandIdleInhibitManagerV1OfQt(TestQWaylandIdleInhibitManagerV1):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
