"""
TestQWaylandQuickXdgOutputV1 asks each function of QWaylandQuickXdgOutputV1
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandQuickXdgOutputV1

from tests.charon_test import CharonTest


class TestQWaylandQuickXdgOutputV1(CharonTest):
  """The functions of QWaylandQuickXdgOutputV1."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandQuickXdgOutputV1()
    self.other = QWaylandQuickXdgOutputV1()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandQuickXdgOutputV1::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWaylandQuickXdgOutputV1.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandQuickXdgOutputV1.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandQuickXdgOutputV1.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandQuickXdgOutputV1.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandQuickXdgOutputV1::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandQuickXdgOutputV1 answers."""
    #  QWaylandQuickXdgOutputV1::QWaylandQuickXdgOutputV1()
    made = QWaylandQuickXdgOutputV1()

  def test_class_begin(self) -> None:
    """What 'classBegin' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickXdgOutputV1::classBegin()
    one.classBegin()
    other.classBegin()

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QWaylandQuickXdgOutputV1::componentComplete()
    one.componentComplete()
    other.componentComplete()

class TestQWaylandQuickXdgOutputV1OfQt(TestQWaylandQuickXdgOutputV1):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
