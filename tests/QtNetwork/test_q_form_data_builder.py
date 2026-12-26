"""
TestQFormDataBuilder asks each function of QFormDataBuilder what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QFormDataBuilder, QFormDataPartBuilder

from tests.charon_test import CharonTest


class TestQFormDataBuilder(CharonTest):
  """The functions of QFormDataBuilder."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFormDataBuilder()
    self.other = QFormDataBuilder()

  def test_made(self) -> None:
    """What a new QFormDataBuilder answers."""
    #  QFormDataBuilder::QFormDataBuilder()
    made = QFormDataBuilder()

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QFormDataBuilder::swap(QFormDataBuilder &other)
    one.swap(other)
    other.swap(one)

  def test_part(self) -> None:
    """What 'part' answers."""
    one, other = self.one, self.other
    #  QFormDataPartBuilder QFormDataBuilder::part(QAnyStringView name)
    given = one.part('Hello World')
    self.assertIs(type(given), QFormDataPartBuilder)
    given = other.part('abcdefgh')
    self.assertIs(type(given), QFormDataPartBuilder)

  def test_build_multi_part(self) -> None:
    """What 'buildMultiPart' answers."""
    one, other = self.one, self.other
    #  std::unique_ptr<QHttpMultiPart>
    #      QFormDataBuilder::buildMultiPart(Options options)
    one.buildMultiPart(QFormDataBuilder.Options.OmitRfc8187EncodedFilename)
    other.buildMultiPart(QFormDataBuilder.Options.StrictRfc7578)
    one.buildMultiPart()
