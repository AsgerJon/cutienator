"""
TestGroupItem asks each function of GroupItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtTaskTree import GroupItem

from tests.charon_test import CharonTest


class TestGroupItem(CharonTest):
  """The functions of GroupItem."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = GroupItem(GroupItem.Type.Group)
    self.other = GroupItem()

  def test_made(self) -> None:
    """What a new GroupItem answers."""
    #  QtTaskTree::GroupItem::GroupItem(const GroupItem &other)
    made = GroupItem(GroupItem(GroupItem.Type.Group))
    made = GroupItem(GroupItem())
    made = GroupItem(GroupItem(GroupItem.Type.Group))
    made = GroupItem(GroupItem())
    #  QtTaskTree::GroupItem::GroupItem()
    made = GroupItem()
    #  QtTaskTree::GroupItem::GroupItem(Type type)
    made = GroupItem(GroupItem.Type.Group)
    made = GroupItem(GroupItem.Type.TaskHandler)
