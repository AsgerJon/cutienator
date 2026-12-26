"""
TestQRegularExpressionValidator asks each function of
QRegularExpressionValidator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QRegularExpression
from cutienator.QtGui import QGuiApplication, QRegularExpressionValidator

from tests.charon_test import CharonTest


class TestQRegularExpressionValidator(CharonTest):
  """The functions of QRegularExpressionValidator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRegularExpressionValidator()
    self.other = QRegularExpressionValidator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QRegularExpressionValidator::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QRegularExpressionValidator.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QRegularExpressionValidator.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QRegularExpressionValidator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRegularExpressionValidator.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QRegularExpressionValidator::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_regular_expression(self) -> None:
    """What 'regularExpression' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QRegularExpressionValidator::regularExpression()
    #      const
    self.assertAnswer(
        one.regularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.regularExpression(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_set_regular_expression(self) -> None:
    """What 'setRegularExpression' answers."""
    one, other = self.one, self.other
    #  void QRegularExpressionValidator::setRegularExpression(const
    #      QRegularExpression &re)
    one.setRegularExpression(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setRegularExpression(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.regularExpression(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_made(self) -> None:
    """What a new QRegularExpressionValidator answers."""
    #  QRegularExpressionValidator::QRegularExpressionValidator(QObject
    #      *parent)
    parent = QObject()
    made = QRegularExpressionValidator(parent)
    parent2 = QObject()
    made = QRegularExpressionValidator(parent2)
    made = QRegularExpressionValidator()
    #  QRegularExpressionValidator::QRegularExpressionValidator(const
    #      QRegularExpression &re, QObject *parent)
    parent3 = QObject()
    made = QRegularExpressionValidator(QRegularExpression('l+(o)'), parent3)
    self.assertAnswer(
        made.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    parent4 = QObject()
    made = QRegularExpressionValidator(QRegularExpression('[a-e]+'), parent4)
    self.assertAnswer(
        made.regularExpression(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))
    made = QRegularExpressionValidator(QRegularExpression('l+(o)'))
    self.assertAnswer(
        made.regularExpression(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))

  def test_regular_expression_changed(self) -> None:
    """What 'regularExpressionChanged' answers."""
    one, other = self.one, self.other
    #  void QRegularExpressionValidator::regularExpressionChanged(const
    #      QRegularExpression &re)
    self.assertEmits(
        one.regularExpressionChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.regularExpressionChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

class TestQRegularExpressionValidatorOfQt(TestQRegularExpressionValidator):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
