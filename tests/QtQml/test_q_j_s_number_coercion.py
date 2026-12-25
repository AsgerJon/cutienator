"""
TestQJSNumberCoercion asks each function of QJSNumberCoercion what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QJSNumberCoercion

from tests.charon_test import CharonTest


class TestQJSNumberCoercion(CharonTest):
  """The functions of QJSNumberCoercion."""

  __needed_application__ = QCoreApplication


  def test_is_integer(self) -> None:
    """What 'isInteger' answers."""
    #  bool QJSNumberCoercion::isInteger(double d)
    self.assertAnswer(QJSNumberCoercion.isInteger(1.5), False)
    self.assertAnswer(QJSNumberCoercion.isInteger(0.25), False)
    self.assertAnswer(QJSNumberCoercion.isInteger(3.0), True)
    self.assertAnswer(QJSNumberCoercion.isInteger(-2.5), False)

  def test_is_array_index(self) -> None:
    """What 'isArrayIndex' answers."""
    #  bool QJSNumberCoercion::isArrayIndex(double d)
    self.assertAnswer(QJSNumberCoercion.isArrayIndex(1.5), False)
    self.assertAnswer(QJSNumberCoercion.isArrayIndex(0.25), False)
    self.assertAnswer(QJSNumberCoercion.isArrayIndex(3.0), True)
    self.assertAnswer(QJSNumberCoercion.isArrayIndex(-2.5), False)
    #  bool QJSNumberCoercion::isArrayIndex(qint64 i)
    self.assertAnswer(QJSNumberCoercion.isArrayIndex(2), True)
    self.assertAnswer(QJSNumberCoercion.isArrayIndex(3), True)
    self.assertAnswer(QJSNumberCoercion.isArrayIndex(5), True)
    self.assertAnswer(QJSNumberCoercion.isArrayIndex(7), True)

  def test_to_integer(self) -> None:
    """What 'toInteger' answers."""
    #  int QJSNumberCoercion::toInteger(double d)
    self.assertAnswer(QJSNumberCoercion.toInteger(1.5), 1)
    self.assertAnswer(QJSNumberCoercion.toInteger(0.25), 0)

  def test_equals(self) -> None:
    """What 'equals' answers."""
    #  bool QJSNumberCoercion::equals(double lhs, double rhs)
    self.assertAnswer(QJSNumberCoercion.equals(1.5, 0.25), False)
    self.assertAnswer(QJSNumberCoercion.equals(0.25, 3.0), False)
    self.assertAnswer(QJSNumberCoercion.equals(3.0, -2.5), False)
    self.assertAnswer(QJSNumberCoercion.equals(-2.5, 1.5), False)

  def test_round_towards0(self) -> None:
    """What 'roundTowards0' answers."""
    #  double QJSNumberCoercion::roundTowards0(double d)
    self.assertAnswer(QJSNumberCoercion.roundTowards0(1.5), 1.0)
    self.assertAnswer(QJSNumberCoercion.roundTowards0(0.25), 0.0)
