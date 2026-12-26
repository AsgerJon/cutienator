"""
TestQStaticByteArrayMatcherBase asks each function of
QStaticByteArrayMatcherBase what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStaticByteArrayMatcherBase

from tests.charon_test import CharonTest


class TestQStaticByteArrayMatcherBase(CharonTest):
  """The functions of QStaticByteArrayMatcherBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStaticByteArrayMatcherBase('Hello World', 2)
    self.other = QStaticByteArrayMatcherBase('abcdefgh', 3)

  def test_index_of_in(self) -> None:
    """What 'indexOfIn' answers."""
    one, other = self.one, self.other
    #  qsizetype QStaticByteArrayMatcherBase::indexOfIn(const char *needle,
    #      size_t nlen, const char *haystack, qsizetype hlen, qsizetype from)
    #      const
    self.assertAnswer(one.indexOfIn('Hello World', 2, 'abcdefgh', 2, 3), -1)
    self.assertAnswer(other.indexOfIn('abcdefgh', 3, 'x=1; y=2', 3, 5), -1)

  def test_made(self) -> None:
    """What a new QStaticByteArrayMatcherBase answers."""
    one, other = self.one, self.other
    #  QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const char
    #      *pattern, size_t n)
    made = QStaticByteArrayMatcherBase('Hello World', 2)
    made = QStaticByteArrayMatcherBase('abcdefgh', 3)
    #  QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const
    #      QStaticByteArrayMatcherBase &other)
    made = QStaticByteArrayMatcherBase(other)
    made = QStaticByteArrayMatcherBase(one)
