"""
TestQUntypedBindable asks each function of QUntypedBindable what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType, QUntypedBindable

from tests.charon_test import CharonTest


class TestQUntypedBindable(CharonTest):
  """The functions of QUntypedBindable."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUntypedBindable()
    self.other = QUntypedBindable()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QUntypedBindable::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_bindable(self) -> None:
    """What 'isBindable' answers."""
    one, other = self.one, self.other
    #  bool QUntypedBindable::isBindable() const
    self.assertAnswer(one.isBindable(), False)
    self.assertAnswer(other.isBindable(), False)

  def test_is_read_only(self) -> None:
    """What 'isReadOnly' answers."""
    one, other = self.one, self.other
    #  bool QUntypedBindable::isReadOnly() const
    self.assertAnswer(one.isReadOnly(), True)
    self.assertAnswer(other.isReadOnly(), True)

  def test_meta_type(self) -> None:
    """What 'metaType' answers."""
    one, other = self.one, self.other
    #  QMetaType QUntypedBindable::metaType() const
    self.assertAnswer(one.metaType(), QMetaType())
    self.assertAnswer(other.metaType(), QMetaType())

  def test_made(self) -> None:
    """What a new QUntypedBindable answers."""
    #  QUntypedBindable::QUntypedBindable()
    made = QUntypedBindable()
