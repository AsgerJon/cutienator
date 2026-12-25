"""
TestQSubtreeEnabler asks each function of QSubtreeEnabler what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QSubtreeEnabler
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSubtreeEnabler(CharonTest):
  """The functions of QSubtreeEnabler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSubtreeEnabler()
    self.other = QSubtreeEnabler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QSubtreeEnabler::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QSubtreeEnabler.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSubtreeEnabler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSubtreeEnabler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSubtreeEnabler.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QSubtreeEnabler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_enablement(self) -> None:
    """What 'enablement' answers."""
    one, other = self.one, self.other
    #  Enablement Qt3DRender::QSubtreeEnabler::enablement() const
    self.assertAnswer(
        one.enablement(), QSubtreeEnabler.Enablement.Persistent)
    self.assertAnswer(
        other.enablement(), QSubtreeEnabler.Enablement.Persistent)

  def test_set_enablement(self) -> None:
    """What 'setEnablement' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSubtreeEnabler::setEnablement(Enablement enablement)
    one.setEnablement(QSubtreeEnabler.Enablement.SingleShot)
    self.assertAnswer(
        one.enablement(), QSubtreeEnabler.Enablement.SingleShot)
    other.setEnablement(QSubtreeEnabler.Enablement.SingleShot)
    self.assertAnswer(
        other.enablement(), QSubtreeEnabler.Enablement.SingleShot)

  def test_made(self) -> None:
    """What a new QSubtreeEnabler answers."""
    #  Qt3DRender::QSubtreeEnabler::QSubtreeEnabler(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSubtreeEnabler(parent)
    parent2 = QNode()
    made = QSubtreeEnabler(parent2)
    made = QSubtreeEnabler()

  def test_request_update(self) -> None:
    """What 'requestUpdate' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSubtreeEnabler::requestUpdate()
    one.requestUpdate()
    other.requestUpdate()

  def test_enablement_changed(self) -> None:
    """What 'enablementChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSubtreeEnabler::enablementChanged(Qt3DRender::QSubtr
    #      eeEnabler::Enablement enablement)
    self.assertEmits(
        one.enablementChanged,
        (QSubtreeEnabler.Enablement.SingleShot,),
        (QSubtreeEnabler.Enablement.SingleShot,))
    self.assertEmits(
        other.enablementChanged,
        (QSubtreeEnabler.Enablement.SingleShot,),
        (QSubtreeEnabler.Enablement.SingleShot,))
