"""
TestQOpcUaDoubleComplexNumber asks each function of QOpcUaDoubleComplexNumber
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaDoubleComplexNumber

from tests.charon_test import CharonTest


class TestQOpcUaDoubleComplexNumber(CharonTest):
  """The functions of QOpcUaDoubleComplexNumber."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaDoubleComplexNumber(1.5, 0.25)
    self.other = QOpcUaDoubleComplexNumber()

  def test_real(self) -> None:
    """What 'real' answers."""
    one, other = self.one, self.other
    #  double QOpcUaDoubleComplexNumber::real() const
    self.assertAnswer(one.real(), 1.5)
    self.assertAnswer(other.real(), 0.0)

  def test_imaginary(self) -> None:
    """What 'imaginary' answers."""
    one, other = self.one, self.other
    #  double QOpcUaDoubleComplexNumber::imaginary() const
    self.assertAnswer(one.imaginary(), 0.25)
    self.assertAnswer(other.imaginary(), 0.0)

  def test_set_real(self) -> None:
    """What 'setReal' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDoubleComplexNumber::setReal(double real)
    one.setReal(1.5)
    other.setReal(0.25)
    self.assertAnswer(other.real(), 0.25)

  def test_set_imaginary(self) -> None:
    """What 'setImaginary' answers."""
    one, other = self.one, self.other
    #  void QOpcUaDoubleComplexNumber::setImaginary(double imaginary)
    one.setImaginary(1.5)
    self.assertAnswer(one.imaginary(), 1.5)
    other.setImaginary(0.25)
    self.assertAnswer(other.imaginary(), 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaDoubleComplexNumber::operator==(const
    #      QOpcUaDoubleComplexNumber &rhs) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaDoubleComplexNumber(1.5, 0.25), False)

  def test_made(self) -> None:
    """What a new QOpcUaDoubleComplexNumber answers."""
    one, other = self.one, self.other
    #  QOpcUaDoubleComplexNumber::QOpcUaDoubleComplexNumber()
    made = QOpcUaDoubleComplexNumber()
    self.assertAnswer(made.real(), 0.0)
    self.assertAnswer(made.imaginary(), 0.0)
    #  QOpcUaDoubleComplexNumber::QOpcUaDoubleComplexNumber(const
    #      QOpcUaDoubleComplexNumber &a0)
    made = QOpcUaDoubleComplexNumber(other)
    self.assertAnswer(made.real(), 0.0)
    self.assertAnswer(made.imaginary(), 0.0)
    made = QOpcUaDoubleComplexNumber(one)
    #  QOpcUaDoubleComplexNumber::QOpcUaDoubleComplexNumber(double real,
    #      double imaginary)
    made = QOpcUaDoubleComplexNumber(1.5, 0.25)
    made = QOpcUaDoubleComplexNumber(0.25, 3.0)
    self.assertAnswer(made.real(), 0.25)
    self.assertAnswer(made.imaginary(), 3.0)
