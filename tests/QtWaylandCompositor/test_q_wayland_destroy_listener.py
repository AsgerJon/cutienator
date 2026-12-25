"""
TestQWaylandDestroyListener asks each function of QWaylandDestroyListener
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandDestroyListener

from tests.charon_test import CharonTest


class TestQWaylandDestroyListener(CharonTest):
  """The functions of QWaylandDestroyListener."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandDestroyListener()
    self.other = QWaylandDestroyListener()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandDestroyListener::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWaylandDestroyListener.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandDestroyListener.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandDestroyListener.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandDestroyListener.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandDestroyListener::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandDestroyListener answers."""
    #  QWaylandDestroyListener::QWaylandDestroyListener(QObject *parent)
    parent = QObject()
    made = QWaylandDestroyListener(parent)
    parent2 = QObject()
    made = QWaylandDestroyListener(parent2)
    made = QWaylandDestroyListener()

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QWaylandDestroyListener::reset()
    one.reset()
    other.reset()
