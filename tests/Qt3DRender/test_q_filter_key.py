"""
TestQFilterKey asks each function of QFilterKey what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QFilterKey
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQFilterKey(CharonTest):
  """The functions of QFilterKey."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFilterKey()
    self.other = QFilterKey()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QFilterKey::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QFilterKey.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QFilterKey.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFilterKey.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFilterKey.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QFilterKey::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DRender::QFilterKey::value() const
    self.assertAnswer(one.value(), QVariant())
    self.assertAnswer(other.value(), QVariant())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString Qt3DRender::QFilterKey::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QFilterKey::setValue(const QVariant &value)
    one.setValue(QVariant(5))
    self.assertAnswer(one.value(), QVariant(5))
    other.setValue(QVariant('12'))
    self.assertAnswer(other.value(), QVariant('12'))

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QFilterKey::setName(const QString &customType)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QFilterKey answers."""
    #  Qt3DRender::QFilterKey::QFilterKey(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QFilterKey(parent)
    parent2 = QNode()
    made = QFilterKey(parent2)
    made = QFilterKey()

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QFilterKey::nameChanged(const QString &name)
    self.assertEmits(one.nameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.nameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QFilterKey::valueChanged(const QVariant &value)
    self.assertEmits(one.valueChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.valueChanged, (QVariant('12'),), (QVariant('12'),))
