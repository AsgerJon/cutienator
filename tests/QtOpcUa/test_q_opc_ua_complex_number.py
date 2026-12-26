"""
TestQOpcUaComplexNumber asks each function of QOpcUaComplexNumber what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaComplexNumber

from tests.charon_test import CharonTest


class TestQOpcUaComplexNumber(CharonTest):
  """The functions of QOpcUaComplexNumber."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaComplexNumber(1.5, 0.25)
    self.other = QOpcUaComplexNumber()

  def test_real(self) -> None:
    """What 'real' answers."""
    one, other = self.one, self.other
    #  float QOpcUaComplexNumber::real() const
    self.assertAnswer(one.real(), 1.5)
    self.assertAnswer(other.real(), 0.0)

  def test_imaginary(self) -> None:
    """What 'imaginary' answers."""
    one, other = self.one, self.other
    #  float QOpcUaComplexNumber::imaginary() const
    self.assertAnswer(one.imaginary(), 0.25)
    self.assertAnswer(other.imaginary(), 0.0)

  def test_set_real(self) -> None:
    """What 'setReal' answers."""
    one, other = self.one, self.other
    #  void QOpcUaComplexNumber::setReal(float real)
    one.setReal(1.5)
    other.setReal(0.25)
    self.assertAnswer(other.real(), 0.25)

  def test_set_imaginary(self) -> None:
    """What 'setImaginary' answers."""
    one, other = self.one, self.other
    #  void QOpcUaComplexNumber::setImaginary(float imaginary)
    one.setImaginary(1.5)
    self.assertAnswer(one.imaginary(), 1.5)
    other.setImaginary(0.25)
    self.assertAnswer(other.imaginary(), 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaComplexNumber::operator==(const QOpcUaComplexNumber &rhs)
    #      const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaComplexNumber(1.5, 0.25), False)

  def test_made(self) -> None:
    """What a new QOpcUaComplexNumber answers."""
    one, other = self.one, self.other
    #  QOpcUaComplexNumber::QOpcUaComplexNumber()
    made = QOpcUaComplexNumber()
    self.assertAnswer(made.real(), 0.0)
    self.assertAnswer(made.imaginary(), 0.0)
    #  QOpcUaComplexNumber::QOpcUaComplexNumber(const QOpcUaComplexNumber
    #      &a0)
    made = QOpcUaComplexNumber(other)
    self.assertAnswer(made.real(), 0.0)
    self.assertAnswer(made.imaginary(), 0.0)
    made = QOpcUaComplexNumber(one)
    #  QOpcUaComplexNumber::QOpcUaComplexNumber(float real, float imaginary)
    made = QOpcUaComplexNumber(1.5, 0.25)
    made = QOpcUaComplexNumber(0.25, 3.0)
    self.assertAnswer(made.real(), 0.25)
    self.assertAnswer(made.imaginary(), 3.0)
