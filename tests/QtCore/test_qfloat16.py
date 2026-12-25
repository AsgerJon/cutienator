"""
Testqfloat16 asks each function of qfloat16 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import qfloat16

from tests.charon_test import CharonTest


class Testqfloat16(CharonTest):
  """The functions of qfloat16."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = qfloat16(1.5)
    self.other = qfloat16(0.25)
    self.empty = qfloat16()

  def test_limit_epsilon(self) -> None:
    """What '_limit_epsilon' answers."""
    #  qfloat16 qfloat16::_limit_epsilon()
    self.assertAnswer(qfloat16._limit_epsilon(), qfloat16(0.0009765625))

  def test_limit_min(self) -> None:
    """What '_limit_min' answers."""
    #  qfloat16 qfloat16::_limit_min()
    self.assertAnswer(qfloat16._limit_min(), qfloat16(6.103515625e-05))

  def test_limit_denorm_min(self) -> None:
    """What '_limit_denorm_min' answers."""
    #  qfloat16 qfloat16::_limit_denorm_min()
    self.assertAnswer(
        qfloat16._limit_denorm_min(), qfloat16(5.960464477539063e-08))

  def test_limit_max(self) -> None:
    """What '_limit_max' answers."""
    #  qfloat16 qfloat16::_limit_max()
    self.assertAnswer(qfloat16._limit_max(), qfloat16(65504.0))

  def test_limit_lowest(self) -> None:
    """What '_limit_lowest' answers."""
    #  qfloat16 qfloat16::_limit_lowest()
    self.assertAnswer(qfloat16._limit_lowest(), qfloat16(-65504.0))

  def test_limit_infinity(self) -> None:
    """What '_limit_infinity' answers."""
    #  qfloat16 qfloat16::_limit_infinity()
    self.assertAnswer(qfloat16._limit_infinity(), qfloat16(float('inf')))

  def test_limit_quiet_na_n(self) -> None:
    """What '_limit_quiet_NaN' answers."""
    #  qfloat16 qfloat16::_limit_quiet_NaN()
    self.assertAnswer(qfloat16._limit_quiet_NaN(), qfloat16(float('nan')))

  def test_limit_signaling_na_n(self) -> None:
    """What '_limit_signaling_NaN' answers."""
    #  qfloat16 qfloat16::_limit_signaling_NaN()
    self.assertAnswer(
        qfloat16._limit_signaling_NaN(), qfloat16(float('nan')))

  def test_is_inf(self) -> None:
    """What 'isInf' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool qfloat16::isInf() const
    self.assertAnswer(one.isInf(), False)
    self.assertAnswer(other.isInf(), False)
    self.assertAnswer(empty.isInf(), False)

  def test_is_na_n(self) -> None:
    """What 'isNaN' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool qfloat16::isNaN() const
    self.assertAnswer(one.isNaN(), False)
    self.assertAnswer(other.isNaN(), False)
    self.assertAnswer(empty.isNaN(), False)

  def test_is_finite(self) -> None:
    """What 'isFinite' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool qfloat16::isFinite() const
    self.assertAnswer(one.isFinite(), True)
    self.assertAnswer(other.isFinite(), True)
    self.assertAnswer(empty.isFinite(), True)

  def test_fp_classify(self) -> None:
    """What 'fpClassify' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int qfloat16::fpClassify() const
    self.assertAnswer(one.fpClassify(), 4)
    self.assertAnswer(other.fpClassify(), 4)
    self.assertAnswer(empty.fpClassify(), 2)

  def test_copy_sign(self) -> None:
    """What 'copySign' answers."""
    one, other = self.one, self.other
    #  qfloat16 qfloat16::copySign(qfloat16 sign) const
    self.assertAnswer(one.copySign(other), qfloat16(1.5))
    self.assertAnswer(other.copySign(one), qfloat16(0.25))

  def test_is_normal(self) -> None:
    """What 'isNormal' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool qfloat16::isNormal() const
    self.assertAnswer(one.isNormal(), True)
    self.assertAnswer(other.isNormal(), True)
    self.assertAnswer(empty.isNormal(), False)

  def test_float(self) -> None:
    """What 'operator float' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  float qfloat16::operator float() const
    self.assertAnswer(float(one), 1.5)
    self.assertAnswer(float(other), 0.25)
    self.assertAnswer(float(empty), 0.0)

  def test_pos(self) -> None:
    """What 'operator+' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qfloat16 operator+(qfloat16 a)
    self.assertAnswer(+one, qfloat16(1.5))
    self.assertAnswer(+other, qfloat16(0.25))
    self.assertAnswer(+empty, qfloat16(0.0))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qfloat16 operator-(qfloat16 a)
    self.assertAnswer(-one, qfloat16(-1.5))
    self.assertAnswer(-other, qfloat16(-0.25))
    self.assertAnswer(-empty, qfloat16(-0.0))

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  qfloat16 operator+(qfloat16 a, qfloat16 b)
    self.assertAnswer(one + other, qfloat16(1.75))
    self.assertAnswer(other + one, qfloat16(1.75))
    #  double operator+(qfloat16 lhs, double rhs)
    self.assertAnswer(one + 1.5, 3.0)
    self.assertAnswer(other + 0.25, 0.5)
    self.assertAnswer(one + 1.5, 3.0)
    self.assertAnswer(other + 0.25, 0.5)

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  qfloat16 operator-(qfloat16 a, qfloat16 b)
    self.assertAnswer(one - other, qfloat16(1.25))
    self.assertAnswer(other - one, qfloat16(-1.25))
    #  double operator-(qfloat16 lhs, double rhs)
    self.assertAnswer(one - 1.5, 0.0)
    self.assertAnswer(other - 0.25, 0.0)
    self.assertAnswer(one - 1.5, 0.0)
    self.assertAnswer(other - 0.25, 0.0)

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  qfloat16 operator*(qfloat16 a, qfloat16 b)
    self.assertAnswer(one * other, qfloat16(0.375))
    self.assertAnswer(other * one, qfloat16(0.375))
    #  double operator*(qfloat16 lhs, double rhs)
    self.assertAnswer(one * 1.5, 2.25)
    self.assertAnswer(other * 0.25, 0.0625)
    self.assertAnswer(one * 1.5, 2.25)
    self.assertAnswer(other * 0.25, 0.0625)

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  qfloat16 operator/(qfloat16 a, qfloat16 b)
    self.assertAnswer(one / other, qfloat16(6.0))
    self.assertAnswer(other / one, qfloat16(0.1666259765625))
    #  double operator/(qfloat16 lhs, double rhs)
    self.assertAnswer(one / 1.5, 1.0)
    self.assertAnswer(other / 0.25, 1.0)
    self.assertAnswer(one / 1.5, 1.0)
    self.assertAnswer(other / 0.25, 1.0)

  def test_radd(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  double operator+(double lhs, qfloat16 rhs)
    self.assertAnswer(1.5 + one, 3.0)
    self.assertAnswer(0.25 + other, 0.5)
    self.assertAnswer(1.5 + one, 3.0)
    self.assertAnswer(0.25 + other, 0.5)

  def test_rsub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  double operator-(double lhs, qfloat16 rhs)
    self.assertAnswer(1.5 - one, 0.0)
    self.assertAnswer(0.25 - other, 0.0)
    self.assertAnswer(1.5 - one, 0.0)
    self.assertAnswer(0.25 - other, 0.0)

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  double operator*(double lhs, qfloat16 rhs)
    self.assertAnswer(1.5 * one, 2.25)
    self.assertAnswer(0.25 * other, 0.0625)
    self.assertAnswer(1.5 * one, 2.25)
    self.assertAnswer(0.25 * other, 0.0625)

  def test_rtruediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  double operator/(double lhs, qfloat16 rhs)
    self.assertAnswer(1.5 / one, 1.0)
    self.assertAnswer(0.25 / other, 1.0)
    self.assertAnswer(1.5 / one, 1.0)
    self.assertAnswer(0.25 / other, 1.0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const qfloat16 &lhs, const qfloat16 &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == qfloat16(0.25), True)
    #  bool operator==(const qfloat16 &lhs, const double &rhs)
    self.assertAnswer(one == 1.5, True)
    self.assertAnswer(other == 0.25, True)
    self.assertAnswer(one == 3.0, False)
    self.assertAnswer(other == -2.5, False)
    self.assertAnswer(one == 1.5, True)
    self.assertAnswer(other == 0.25, True)
    self.assertAnswer(one == 3.0, False)
    self.assertAnswer(other == -2.5, False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const qfloat16 &lhs, const qfloat16 &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != qfloat16(0.25), False)
    #  bool operator!=(const qfloat16 &lhs, const double &rhs)
    self.assertAnswer(one != 1.5, False)
    self.assertAnswer(other != 0.25, False)
    self.assertAnswer(one != 3.0, True)
    self.assertAnswer(other != -2.5, True)
    self.assertAnswer(one != 1.5, False)
    self.assertAnswer(other != 0.25, False)
    self.assertAnswer(one != 3.0, True)
    self.assertAnswer(other != -2.5, True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const qfloat16 &lhs, const qfloat16 &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, True)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < qfloat16(0.25), False)
    #  bool operator<(const qfloat16 &lhs, const double &rhs)
    self.assertAnswer(one < 1.5, False)
    self.assertAnswer(other < 0.25, False)
    self.assertAnswer(one < 3.0, True)
    self.assertAnswer(other < -2.5, False)
    self.assertAnswer(one < 1.5, False)
    self.assertAnswer(other < 0.25, False)
    self.assertAnswer(one < 3.0, True)
    self.assertAnswer(other < -2.5, False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const qfloat16 &lhs, const qfloat16 &rhs)
    self.assertAnswer(one > other, True)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > qfloat16(0.25), False)
    #  bool operator>(const qfloat16 &lhs, const double &rhs)
    self.assertAnswer(one > 1.5, False)
    self.assertAnswer(other > 0.25, False)
    self.assertAnswer(one > 3.0, False)
    self.assertAnswer(other > -2.5, True)
    self.assertAnswer(one > 1.5, False)
    self.assertAnswer(other > 0.25, False)
    self.assertAnswer(one > 3.0, False)
    self.assertAnswer(other > -2.5, True)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const qfloat16 &lhs, const qfloat16 &rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= qfloat16(0.25), True)
    #  bool operator<=(const qfloat16 &lhs, const double &rhs)
    self.assertAnswer(one <= 1.5, True)
    self.assertAnswer(other <= 0.25, True)
    self.assertAnswer(one <= 3.0, True)
    self.assertAnswer(other <= -2.5, False)
    self.assertAnswer(one <= 1.5, True)
    self.assertAnswer(other <= 0.25, True)
    self.assertAnswer(one <= 3.0, True)
    self.assertAnswer(other <= -2.5, False)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const qfloat16 &lhs, const qfloat16 &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= qfloat16(0.25), True)
    #  bool operator>=(const qfloat16 &lhs, const double &rhs)
    self.assertAnswer(one >= 1.5, True)
    self.assertAnswer(other >= 0.25, True)
    self.assertAnswer(one >= 3.0, False)
    self.assertAnswer(other >= -2.5, True)
    self.assertAnswer(one >= 1.5, True)
    self.assertAnswer(other >= 0.25, True)
    self.assertAnswer(one >= 3.0, False)
    self.assertAnswer(other >= -2.5, True)

  def test_made(self) -> None:
    """What a new qfloat16 answers."""
    #  qfloat16::qfloat16()
    self.assertAnswer(qfloat16(), qfloat16(0.0))
    #  qfloat16::qfloat16(float f)
    self.assertAnswer(qfloat16(1.5), qfloat16(1.5))
    self.assertAnswer(qfloat16(0.25), qfloat16(0.25))
    #  qfloat16::qfloat16(const qfloat16 &other)
    self.assertAnswer(qfloat16(qfloat16(0.25)), qfloat16(0.25))
    self.assertAnswer(qfloat16(qfloat16(3.0)), qfloat16(3.0))
