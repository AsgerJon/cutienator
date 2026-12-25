"""
TestQProtobufSerializer asks each function of QProtobufSerializer what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtProtobuf import QAbstractProtobufSerializer
from cutienator.QtProtobuf import QProtobufSerializer

from tests.charon_test import CharonTest


class TestQProtobufSerializer(CharonTest):
  """The functions of QProtobufSerializer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProtobufSerializer()
    self.other = QProtobufSerializer()

  def test_last_error(self) -> None:
    """What 'lastError' answers."""
    one, other = self.one, self.other
    #  Error QProtobufSerializer::lastError() const
    self.assertAnswer(
        one.lastError(), QAbstractProtobufSerializer.Error.UnknownType)
    self.assertAnswer(
        other.lastError(), QAbstractProtobufSerializer.Error.UnknownType)

  def test_last_error_string(self) -> None:
    """What 'lastErrorString' answers."""
    one, other = self.one, self.other
    #  QString QProtobufSerializer::lastErrorString() const
    self.assertAnswer(one.lastErrorString(), '')
    self.assertAnswer(other.lastErrorString(), '')

  def test_made(self) -> None:
    """What a new QProtobufSerializer answers."""
    #  QProtobufSerializer::QProtobufSerializer()
    made = QProtobufSerializer()

  def test_should_preserve_unknown_fields(self) -> None:
    """What 'shouldPreserveUnknownFields' answers."""
    one, other = self.one, self.other
    #  void QProtobufSerializer::shouldPreserveUnknownFields(bool
    #      preserveUnknownFields)
    one.shouldPreserveUnknownFields(True)
    other.shouldPreserveUnknownFields(False)
