"""
TestQMatrix4x3 asks each function of QMatrix4x3 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QMatrix4x3

from tests.charon_test import CharonTest


class TestQMatrix4x3(CharonTest):
  """The functions of QMatrix4x3."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMatrix4x3()
    self.other = QMatrix4x3()

  def test_is_identity(self) -> None:
    """What 'isIdentity' answers."""
    one, other = self.one, self.other
    #  bool QGenericMatrix<4, 3, float>::isIdentity() const
    self.assertAnswer(one.isIdentity(), True)
    self.assertAnswer(other.isIdentity(), True)

  def test_set_to_identity(self) -> None:
    """What 'setToIdentity' answers."""
    one, other = self.one, self.other
    #  void QGenericMatrix<4, 3, float>::setToIdentity()
    one.setToIdentity()
    other.setToIdentity()

  def test_fill(self) -> None:
    """What 'fill' answers."""
    one, other = self.one, self.other
    #  void QGenericMatrix<4, 3, float>::fill(float value)
    one.fill(1.5)
    self.assertAnswer(one.isIdentity(), False)
    other.fill(0.25)
    self.assertAnswer(other.isIdentity(), False)

  def test_call(self) -> None:
    """What 'operator()' answers."""
    one = self.one
    #  const float &QGenericMatrix<4, 3, float>::operator()(int row, int
    #      column) const
    self.assertAnswer(one(2, 3), 0.0)

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QGenericMatrix<4, 3, float> &QGenericMatrix<4, 3, float>::operator*=(
    #      float factor)
    one *= 1.5
    self.assertAnswer(one.isIdentity(), False)
    other *= 0.25
    self.assertAnswer(other.isIdentity(), False)

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QGenericMatrix<4, 3, float> &QGenericMatrix<4, 3, float>::operator/=(
    #      float divisor)
    one /= 1.5
    self.assertAnswer(one.isIdentity(), False)
    other /= 0.25
    self.assertAnswer(other.isIdentity(), False)

  def test_made(self) -> None:
    """What a new QMatrix4x3 answers."""
    #  QGenericMatrix<4, 3, float>::QGenericMatrix()
    made = QMatrix4x3()
