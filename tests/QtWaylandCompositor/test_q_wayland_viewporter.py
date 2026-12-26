"""
TestQWaylandViewporter asks each function of QWaylandViewporter what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor
from cutienator.QtWaylandCompositor import QWaylandViewporter

from tests.charon_test import CharonTest


class TestQWaylandViewporter(CharonTest):
  """The functions of QWaylandViewporter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandViewporter()
    self.other = QWaylandViewporter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandViewporter::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandViewporter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandViewporter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandViewporter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandViewporter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandViewporter::interface()
    self.assertIsNotNone(QWaylandViewporter.interface())

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandViewporter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandViewporter answers."""
    #  QWaylandViewporter::QWaylandViewporter()
    made = QWaylandViewporter()
    #  QWaylandViewporter::QWaylandViewporter(QWaylandCompositor *compositor)
    compositor3 = QWaylandCompositor()
    made = QWaylandViewporter(compositor3)
    compositor4 = QWaylandCompositor()
    made = QWaylandViewporter(compositor4)

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandViewporter::initialize()
    one.initialize()
    other.initialize()

class TestQWaylandViewporterOfQt(TestQWaylandViewporter):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
