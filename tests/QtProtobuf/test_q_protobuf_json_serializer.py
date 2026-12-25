"""
TestQProtobufJsonSerializer asks each function of QProtobufJsonSerializer
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtProtobuf import QAbstractProtobufSerializer
from cutienator.QtProtobuf import QProtobufJsonSerializer

from tests.charon_test import CharonTest


class TestQProtobufJsonSerializer(CharonTest):
  """The functions of QProtobufJsonSerializer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProtobufJsonSerializer()
    self.other = QProtobufJsonSerializer()

  def test_last_error(self) -> None:
    """What 'lastError' answers."""
    one, other = self.one, self.other
    #  Error QProtobufJsonSerializer::lastError() const
    self.assertAnswer(
        one.lastError(), QAbstractProtobufSerializer.Error.NULL)
    self.assertAnswer(
        other.lastError(), QAbstractProtobufSerializer.Error.NULL)

  def test_last_error_string(self) -> None:
    """What 'lastErrorString' answers."""
    one, other = self.one, self.other
    #  QString QProtobufJsonSerializer::lastErrorString() const
    self.assertAnswer(one.lastErrorString(), '')
    self.assertAnswer(other.lastErrorString(), '')

  def test_made(self) -> None:
    """What a new QProtobufJsonSerializer answers."""
    #  QProtobufJsonSerializer::QProtobufJsonSerializer()
    made = QProtobufJsonSerializer()
