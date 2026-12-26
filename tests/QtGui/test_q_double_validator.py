"""
TestQDoubleValidator asks each function of QDoubleValidator what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QDoubleValidator, QGuiApplication

from tests.charon_test import CharonTest


class TestQDoubleValidator(CharonTest):
  """The functions of QDoubleValidator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDoubleValidator()
    self.other = QDoubleValidator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDoubleValidator::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDoubleValidator.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDoubleValidator.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDoubleValidator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDoubleValidator.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDoubleValidator::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other = self.one, self.other
    #  double QDoubleValidator::bottom() const
    self.assertAnswer(one.bottom(), float('-inf'))
    self.assertAnswer(other.bottom(), float('-inf'))

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other = self.one, self.other
    #  double QDoubleValidator::top() const
    self.assertAnswer(one.top(), float('inf'))
    self.assertAnswer(other.top(), float('inf'))

  def test_decimals(self) -> None:
    """What 'decimals' answers."""
    one, other = self.one, self.other
    #  int QDoubleValidator::decimals() const
    self.assertAnswer(one.decimals(), -1)
    self.assertAnswer(other.decimals(), -1)

  def test_notation(self) -> None:
    """What 'notation' answers."""
    one, other = self.one, self.other
    #  Notation QDoubleValidator::notation() const
    self.assertAnswer(
        one.notation(), QDoubleValidator.Notation.ScientificNotation)
    self.assertAnswer(
        other.notation(), QDoubleValidator.Notation.ScientificNotation)

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::setRange(double bottom, double top, int
    #      decimals)
    one.setRange(1.5, 0.25, 2)
    self.assertAnswer(one.bottom(), 1.5)
    self.assertAnswer(one.top(), 0.25)
    self.assertAnswer(one.decimals(), 2)
    other.setRange(0.25, 3.0, 3)
    self.assertAnswer(other.bottom(), 0.25)
    self.assertAnswer(other.top(), 3.0)
    self.assertAnswer(other.decimals(), 3)
    #  void QDoubleValidator::setRange(double bottom, double top)
    one.setRange(1.5, 0.25)
    other.setRange(0.25, 3.0)

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::setBottom(double a0)
    one.setBottom(1.5)
    self.assertAnswer(one.bottom(), 1.5)
    other.setBottom(0.25)
    self.assertAnswer(other.bottom(), 0.25)

  def test_set_top(self) -> None:
    """What 'setTop' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::setTop(double a0)
    one.setTop(1.5)
    self.assertAnswer(one.top(), 1.5)
    other.setTop(0.25)
    self.assertAnswer(other.top(), 0.25)

  def test_set_decimals(self) -> None:
    """What 'setDecimals' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::setDecimals(int a0)
    one.setDecimals(2)
    self.assertAnswer(one.decimals(), 2)
    other.setDecimals(3)
    self.assertAnswer(other.decimals(), 3)

  def test_set_notation(self) -> None:
    """What 'setNotation' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::setNotation(Notation a0)
    one.setNotation(QDoubleValidator.Notation.ScientificNotation)
    other.setNotation(QDoubleValidator.Notation.ScientificNotation)

  def test_made(self) -> None:
    """What a new QDoubleValidator answers."""
    #  QDoubleValidator::QDoubleValidator(QObject *parent)
    parent = QObject()
    made = QDoubleValidator(parent)
    parent2 = QObject()
    made = QDoubleValidator(parent2)
    made = QDoubleValidator()
    #  QDoubleValidator::QDoubleValidator(double bottom, double top, int
    #      decimals, QObject *parent)
    parent3 = QObject()
    made = QDoubleValidator(1.5, 0.25, 2, parent3)
    self.assertAnswer(made.bottom(), 1.5)
    self.assertAnswer(made.top(), 0.25)
    self.assertAnswer(made.decimals(), 2)
    parent4 = QObject()
    made = QDoubleValidator(0.25, 3.0, 3, parent4)
    self.assertAnswer(made.bottom(), 0.25)
    self.assertAnswer(made.top(), 3.0)
    self.assertAnswer(made.decimals(), 3)
    made = QDoubleValidator(1.5, 0.25, 2)
    self.assertAnswer(made.bottom(), 1.5)
    self.assertAnswer(made.top(), 0.25)
    self.assertAnswer(made.decimals(), 2)

  def test_bottom_changed(self) -> None:
    """What 'bottomChanged' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::bottomChanged(double bottom)
    self.assertEmits(one.bottomChanged, (1.5,), (1.5,))
    self.assertEmits(other.bottomChanged, (0.25,), (0.25,))

  def test_top_changed(self) -> None:
    """What 'topChanged' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::topChanged(double top)
    self.assertEmits(one.topChanged, (1.5,), (1.5,))
    self.assertEmits(other.topChanged, (0.25,), (0.25,))

  def test_decimals_changed(self) -> None:
    """What 'decimalsChanged' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::decimalsChanged(int decimals)
    self.assertEmits(one.decimalsChanged, (2,), (2,))
    self.assertEmits(other.decimalsChanged, (3,), (3,))

  def test_notation_changed(self) -> None:
    """What 'notationChanged' answers."""
    one, other = self.one, self.other
    #  void QDoubleValidator::notationChanged(QDoubleValidator::Notation
    #      notation)
    self.assertEmits(
        one.notationChanged,
        (QDoubleValidator.Notation.ScientificNotation,),
        (QDoubleValidator.Notation.ScientificNotation,))
    self.assertEmits(
        other.notationChanged,
        (QDoubleValidator.Notation.ScientificNotation,),
        (QDoubleValidator.Notation.ScientificNotation,))

class TestQDoubleValidatorOfQt(TestQDoubleValidator):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
