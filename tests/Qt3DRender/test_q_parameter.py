"""
TestQParameter asks each function of QParameter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAbstractTexture, QParameter
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQParameter(CharonTest):
  """The functions of QParameter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QParameter()
    self.other = QParameter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QParameter::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QParameter.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QParameter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QParameter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QParameter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QParameter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString Qt3DRender::QParameter::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DRender::QParameter::value() const
    self.assertAnswer(one.value(), QVariant())
    self.assertAnswer(other.value(), QVariant())

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QParameter::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QParameter::setValue(const QVariant &dv)
    one.setValue(QVariant(5))
    self.assertAnswer(one.value(), QVariant(5))
    other.setValue(QVariant('12'))
    self.assertAnswer(other.value(), QVariant('12'))

  def test_made(self) -> None:
    """What a new QParameter answers."""
    #  Qt3DRender::QParameter::QParameter(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QParameter(parent)
    parent2 = QNode()
    made = QParameter(parent2)
    made = QParameter()
    #  Qt3DRender::QParameter::QParameter(const QString &name, const QVariant
    #      &value, Qt3DCore::QNode *parent)
    parent3 = QNode()
    made = QParameter('Hello World', QVariant(5), parent3)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.value(), QVariant(5))
    parent4 = QNode()
    made = QParameter('abcdefgh', QVariant('12'), parent4)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.value(), QVariant('12'))
    made = QParameter('Hello World', QVariant(5))
    self.assertAnswer(made.name(), 'Hello World')
    self.assertAnswer(made.value(), QVariant(5))
    #  Qt3DRender::QParameter::QParameter(const QString &name,
    #      QAbstractTexture *texture, Qt3DCore::QNode *parent)
    texture3 = QAbstractTexture()
    parent5 = QNode()
    made = QParameter('Hello World', texture3, parent5)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertEqual(len(made.childNodes()), 1)
    self.assertEqual(len(made.children()), 1)
    texture4 = QAbstractTexture()
    parent6 = QNode()
    made = QParameter('abcdefgh', texture4, parent6)
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertEqual(len(made.childNodes()), 1)
    self.assertEqual(len(made.children()), 1)
    texture5 = QAbstractTexture()
    made = QParameter('Hello World', texture5)
    self.assertAnswer(made.name(), 'Hello World')
    self.assertEqual(len(made.childNodes()), 1)
    self.assertEqual(len(made.children()), 1)

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QParameter::valueChanged(const QVariant &value)
    self.assertEmits(one.valueChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.valueChanged, (QVariant('12'),), (QVariant('12'),))

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QParameter::nameChanged(const QString &name)
    self.assertEmits(one.nameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.nameChanged, ('abcdefgh',), ('abcdefgh',))
