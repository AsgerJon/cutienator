"""
TestQWaylandIviApplication asks each function of QWaylandIviApplication what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandIviApplication

from tests.charon_test import CharonTest


class TestQWaylandIviApplication(CharonTest):
  """The functions of QWaylandIviApplication."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandIviApplication()
    self.other = QWaylandIviApplication()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandIviApplication::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QWaylandIviApplication.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWaylandIviApplication.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QWaylandIviApplication.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandIviApplication.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_interface(self) -> None:
    """What 'interface' answers."""
    #  const struct wl_interface *QWaylandIviApplication::interface()
    self.assertIsNotNone(QWaylandIviApplication.interface())

  def test_interface_name(self) -> None:
    """What 'interfaceName' answers."""
    #  QByteArray QWaylandIviApplication::interfaceName()
    self.assertAnswer(
        QWaylandIviApplication.interfaceName(),
        QByteArray(b'ivi_application'))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandIviApplication::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QWaylandIviApplication answers."""
    #  QWaylandIviApplication::QWaylandIviApplication()
    made = QWaylandIviApplication()

  def test_initialize(self) -> None:
    """What 'initialize' answers."""
    one, other = self.one, self.other
    #  void QWaylandIviApplication::initialize()
    one.initialize()
    other.initialize()
