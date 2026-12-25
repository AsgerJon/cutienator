"""
TestQWaylandQuickShellIntegration asks each function of
QWaylandQuickShellIntegration what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandQuickShellIntegration

from tests.charon_test import CharonTest


class TestQWaylandQuickShellIntegration(CharonTest):
  """The functions of QWaylandQuickShellIntegration."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandQuickShellIntegration()
    self.other = QWaylandQuickShellIntegration()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandQuickShellIntegration::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QWaylandQuickShellIntegration.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandQuickShellIntegration.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QWaylandQuickShellIntegration.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandQuickShellIntegration.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandQuickShellIntegration::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandQuickShellIntegration answers."""
    #  QWaylandQuickShellIntegration::QWaylandQuickShellIntegration(QObject
    #      *parent)
    parent = QObject()
    made = QWaylandQuickShellIntegration(parent)
    parent2 = QObject()
    made = QWaylandQuickShellIntegration(parent2)
    made = QWaylandQuickShellIntegration()
