"""
TestQProtobufMessageDeleter asks each function of QProtobufMessageDeleter
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtProtobuf import QProtobufMessageDeleter

from tests.charon_test import CharonTest


class TestQProtobufMessageDeleter(CharonTest):
  """The functions of QProtobufMessageDeleter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProtobufMessageDeleter()
    self.other = QProtobufMessageDeleter()

  def test_made(self) -> None:
    """What a new QProtobufMessageDeleter answers."""
    one, other = self.one, self.other
    #  QProtobufMessageDeleter::QProtobufMessageDeleter()
    made = QProtobufMessageDeleter()
    #  QProtobufMessageDeleter::QProtobufMessageDeleter(const
    #      QProtobufMessageDeleter &other)
    made = QProtobufMessageDeleter(other)
    made = QProtobufMessageDeleter(one)
