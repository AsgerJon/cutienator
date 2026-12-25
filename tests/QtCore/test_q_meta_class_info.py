"""
TestQMetaClassInfo asks each function of QMetaClassInfo what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaClassInfo

from tests.charon_test import CharonTest


class TestQMetaClassInfo(CharonTest):
  """The functions of QMetaClassInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaClassInfo()
    self.other = QMetaClassInfo()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  const char *QMetaClassInfo::name() const
    one.name()
    other.name()

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  const char *QMetaClassInfo::value() const
    one.value()
    other.value()

  def test_enclosing_meta_object(self) -> None:
    """What 'enclosingMetaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QMetaClassInfo::enclosingMetaObject() const
    self.assertIsNone(one.enclosingMetaObject())
    self.assertIsNone(other.enclosingMetaObject())

  def test_made(self) -> None:
    """What a new QMetaClassInfo answers."""
    one, other = self.one, self.other
    #  QMetaClassInfo::QMetaClassInfo()
    made = QMetaClassInfo()
    #  QMetaClassInfo::QMetaClassInfo(const QMetaClassInfo &other)
    made = QMetaClassInfo(other)
    made = QMetaClassInfo(one)
