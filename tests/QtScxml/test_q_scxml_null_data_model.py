"""
TestQScxmlNullDataModel asks each function of QScxmlNullDataModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QObject, QVariant
from cutienator.QtScxml import QScxmlEvent, QScxmlNullDataModel

from tests.charon_test import CharonTest


class TestQScxmlNullDataModel(CharonTest):
  """The functions of QScxmlNullDataModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScxmlNullDataModel()
    self.other = QScxmlNullDataModel()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScxmlNullDataModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScxmlNullDataModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QScxmlNullDataModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScxmlNullDataModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScxmlNullDataModel.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QScxmlNullDataModel::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_scxml_property(self) -> None:
    """What 'scxmlProperty' answers."""
    one, other = self.one, self.other
    #  QVariant QScxmlNullDataModel::scxmlProperty(const QString &name) const
    self.assertAnswer(one.scxmlProperty('Hello World'), QVariant())
    self.assertAnswer(other.scxmlProperty('abcdefgh'), QVariant())

  def test_has_scxml_property(self) -> None:
    """What 'hasScxmlProperty' answers."""
    one, other = self.one, self.other
    #  bool QScxmlNullDataModel::hasScxmlProperty(const QString &name) const
    self.assertAnswer(one.hasScxmlProperty('Hello World'), False)
    self.assertAnswer(other.hasScxmlProperty('abcdefgh'), False)
    self.assertAnswer(one.hasScxmlProperty('x=1; y=2'), False)
    self.assertAnswer(other.hasScxmlProperty('Hello World'), False)

  def test_set_scxml_event(self) -> None:
    """What 'setScxmlEvent' answers."""
    one, other = self.one, self.other
    #  void QScxmlNullDataModel::setScxmlEvent(const QScxmlEvent &event)
    one.setScxmlEvent(QScxmlEvent())
    other.setScxmlEvent(QScxmlEvent())

  def test_set_scxml_property(self) -> None:
    """What 'setScxmlProperty' answers."""
    one, other = self.one, self.other
    #  bool QScxmlNullDataModel::setScxmlProperty(const QString &name, const
    #      QVariant &value, const QString &context)
    self.assertAnswer(
        one.setScxmlProperty('Hello World', QVariant(5), 'abcdefgh'), False)
    self.assertAnswer(
        other.setScxmlProperty('abcdefgh', QVariant('12'), 'x=1; y=2'),
        False)
    self.assertAnswer(
        one.setScxmlProperty('x=1; y=2', QVariant(2.5), 'Hello World'),
        False)
    self.assertAnswer(
        other.setScxmlProperty('Hello World', QVariant(5), 'abcdefgh'),
        False)

  def test_made(self) -> None:
    """What a new QScxmlNullDataModel answers."""
    #  QScxmlNullDataModel::QScxmlNullDataModel(QObject *parent)
    parent = QObject()
    made = QScxmlNullDataModel(parent)
    parent2 = QObject()
    made = QScxmlNullDataModel(parent2)
    made = QScxmlNullDataModel()

  def test_setup(self) -> None:
    """What 'setup' answers."""
    one, other = self.one, self.other
    #  bool QScxmlNullDataModel::setup(const QVariantMap &initialDataValues)
    self.assertAnswer(
        one.setup(
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})),
        True)
    self.assertAnswer(
        other.setup(
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})),
        True)
    self.assertAnswer(
        one.setup(
            QMap[str, QVariant](
                {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')})),
        True)
    self.assertAnswer(
        other.setup(
            QMap[str, QVariant](
                {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)})),
        True)

class TestQScxmlNullDataModelOfQt(TestQScxmlNullDataModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
