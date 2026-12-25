"""
TestQAdoptSharedDataTag asks each function of QAdoptSharedDataTag what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAdoptSharedDataTag

from tests.charon_test import CharonTest


class TestQAdoptSharedDataTag(CharonTest):
  """The functions of QAdoptSharedDataTag."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAdoptSharedDataTag()
    self.other = QAdoptSharedDataTag()

  def test_made(self) -> None:
    """What a new QAdoptSharedDataTag answers."""
    one, other = self.one, self.other
    #  QAdoptSharedDataTag::QAdoptSharedDataTag()
    made = QAdoptSharedDataTag()
    #  QAdoptSharedDataTag::QAdoptSharedDataTag(const QAdoptSharedDataTag
    #      &other)
    made = QAdoptSharedDataTag(other)
    made = QAdoptSharedDataTag(one)
