"""
TestLedgerP53TakenItems tests the ledger's P53, written by hand on
2026-12-14: an item Qt takes out of a QTreeWidget, a QTreeWidgetItem or a
QListWidget and hands to the caller ('takeChild', 'takeChildren',
'removeChild', 'takeTopLevelItem', 'takeItem') is Python's again and is
removed when its cute object goes, where it was left to nobody; handed to
Qt again, alone or in its list, it is left to Qt again.

Each check runs in a process of its own, with a QApplication of its own:
a crash ends that process, and the test fails with what it printed. Where
the target file of QtWidgets here is not there, the test is skipped,
naming what Rituals said.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict

#  What 'Rituals' says when a ritual is not there on this machine.
NOT_BUILT = (
    'is not offered by',
    'which is not installed here',
    'was not built here',
    "between Qt's own '#if' lines",
)
#  The line the process of its own prints, before what Rituals said,
#  when a ritual it calls is not there.
NOT_BUILT_MARK = 'NOT BUILT HERE YET: '

#  The head of every script: the application, a count of the removals
#  of items Python runs, and the catch of a ritual that is not there
#  around the body, which is indented under 'try:'.
_HEAD = """
import gc
import sys
from cutienator.occult import Rituals
from cutienator.QtWidgets import QApplication, QListWidget, QListWidgetItem
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem
NOT_BUILT = %r
app = QApplication(sys.argv[:1])
removed = []
real = Rituals.callFrom


def counting(partName, name, *args):
  if name in ('ritual_ZN15QTreeWidgetItemD1Ev',
              'ritual_ZN15QListWidgetItemD1Ev'):
    removed.append(args[0])
  return real(partName, name, *args)


Rituals.callFrom = counting
try:
%s
except NotImplementedError as exception:
  if not any(words in str(exception) for words in NOT_BUILT):
    raise
  print(%r + str(exception), flush=True)
  sys.exit(0)
print('done', flush=True)
"""

#  A child taken out is Python's, and is removed once when dropped; the
#  parent goes on with the children left.
_TAKE_CHILD = """
  tree = QTreeWidget()
  top = QTreeWidgetItem(tree, ['top'])
  child = QTreeWidgetItem(top, ['child'])
  stays = QTreeWidgetItem(top, ['stays'])
  assert not child.uglySide.isOwned(), 'the parent holds the child'
  taken = top.takeChild(0)
  assert taken is child
  assert taken.uglySide.isOwned(), 'a child taken out is Python\\'s'
  assert top.takeChild(7) is None
  address = child.uglySide.getAddress()
  del taken, child
  gc.collect()
  assert removed == [address], removed
  assert top.childCount() == 1, top.childCount()
  assert top.child(0).text(0) == 'stays'
"""

#  A child taken out and put into another item is Qt's again.
_PUT_BACK = """
  tree = QTreeWidget()
  top = QTreeWidgetItem(tree, ['top'])
  other = QTreeWidgetItem(tree, ['other'])
  child = QTreeWidgetItem(top, ['child'])
  taken = top.takeChild(0)
  other.addChild(taken)
  assert not taken.uglySide.isOwned(), 'the new parent holds the child'
  del taken, child
  gc.collect()
  assert removed == [], removed
  assert other.childCount() == 1, other.childCount()
  assert other.child(0).text(0) == 'child'
"""

#  The children taken out together are Python's, live as long as their
#  list, and are removed with it.
_TAKE_CHILDREN = """
  tree = QTreeWidget()
  top = QTreeWidgetItem(tree, ['top'])
  first = QTreeWidgetItem(top, ['first'])
  QTreeWidgetItem(top, ['second'])
  gc.collect()
  taken = top.takeChildren()
  assert len(taken) == 2, len(taken)
  assert taken[0] is first
  assert all(item.uglySide.isOwned() for item in taken)
  assert [item.text(0) for item in taken] == ['first', 'second']
  del first
  gc.collect()
  assert removed == [], removed
  assert taken[1].text(0) == 'second'
  del taken
  gc.collect()
  assert len(removed) == 2, removed
  assert top.childCount() == 0, top.childCount()
"""

#  The children taken out and handed on in their list are Qt's again.
_MOVE_CHILDREN = """
  tree = QTreeWidget()
  top = QTreeWidgetItem(tree, ['top'])
  other = QTreeWidgetItem(tree, ['other'])
  QTreeWidgetItem(top, ['first'])
  QTreeWidgetItem(top, ['second'])
  other.addChildren(top.takeChildren())
  gc.collect()
  assert removed == [], removed
  assert other.childCount() == 2, other.childCount()
  top.insertChildren(0, other.takeChildren())
  gc.collect()
  assert top.childCount() == 2, top.childCount()
  tree.addTopLevelItems(top.takeChildren())
  gc.collect()
  assert tree.topLevelItemCount() == 4, tree.topLevelItemCount()
  moved = tree.topLevelItem(3).takeChildren()
  tree.insertTopLevelItems(0, moved)
  del moved
  gc.collect()
  assert removed == [], removed
  assert tree.topLevelItem(3).text(0) == 'second'
"""

#  'removeChild' gives a child back to Python; a child of another item
#  stays that item's.
_REMOVE_CHILD = """
  tree = QTreeWidget()
  top = QTreeWidgetItem(tree, ['top'])
  other = QTreeWidgetItem(tree, ['other'])
  child = QTreeWidgetItem(top, ['child'])
  stranger = QTreeWidgetItem(other, ['stranger'])
  top.removeChild(stranger)
  assert not stranger.uglySide.isOwned(), 'its own parent holds it'
  top.removeChild(None)
  top.removeChild(child)
  assert child.uglySide.isOwned(), 'a child removed is Python\\'s'
  address = child.uglySide.getAddress()
  del child
  gc.collect()
  assert removed == [address], removed
  assert other.childCount() == 1, other.childCount()
"""

#  A top-level item taken out of the tree is Python's, with its
#  children, which Qt removes with it.
_TAKE_TOP = """
  tree = QTreeWidget()
  top = QTreeWidgetItem(tree, ['top'])
  QTreeWidgetItem(top, ['child'])
  taken = tree.takeTopLevelItem(0)
  assert taken is top
  assert taken.uglySide.isOwned()
  assert tree.takeTopLevelItem(0) is None
  address = top.uglySide.getAddress()
  del taken, top
  gc.collect()
  assert removed == [address], removed
  assert tree.topLevelItemCount() == 0
"""

#  An item taken out of a list is Python's; put into another list, it
#  is that list's.
_TAKE_ITEM = """
  view = QListWidget()
  other = QListWidget()
  item = QListWidgetItem('x', view)
  kept = QListWidgetItem('kept', view)
  taken = view.takeItem(0)
  assert taken is item
  assert taken.uglySide.isOwned(), 'an item taken out is Python\\'s'
  assert view.takeItem(7) is None
  moved = view.takeItem(0)
  other.addItem(moved)
  assert not moved.uglySide.isOwned(), 'the other list holds it'
  address = item.uglySide.getAddress()
  del taken, item, moved, kept
  gc.collect()
  assert removed == [address], removed
  assert view.count() == 0 and other.count() == 1
  assert other.item(0).text() == 'kept'
"""


class TestLedgerP53TakenItems(BaseTest):
  """An item Qt hands back to the caller is Python's again."""

  @staticmethod
  def _env() -> Dict[str, str]:
    """The environment of a process of its own: the package found as in
    this one, and the platform without a screen."""
    import cutienator
    found = os.path.dirname(os.path.dirname(os.path.abspath(
        cutienator.__file__)))
    paths = [found] + [
        os.path.abspath(each)
        for each in os.environ.get('PYTHONPATH', '').split(os.pathsep)
        if each]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths))
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    return env

  def _run(self, body: str) -> None:
    """Runs the body in a process of its own, which must end well."""
    script = _HEAD % (NOT_BUILT, body.strip('\n'), NOT_BUILT_MARK)
    done = subprocess.run(
        [sys.executable, '-B', '-c', script], env=self._env(),
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True, timeout=600)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    for line in done.stdout.splitlines():
      if line.startswith(NOT_BUILT_MARK):
        self.skipTest(line[len(NOT_BUILT_MARK):])
    self.assertIn('done', done.stdout)

  def test_a_child_taken_out_is_python_s(self) -> None:
    """'takeChild' gives an item Python removes, once."""
    self._run(_TAKE_CHILD)

  def test_a_child_put_back_is_qt_s(self) -> None:
    """A child taken out and added to another item is left to Qt."""
    self._run(_PUT_BACK)

  def test_the_children_taken_out_are_python_s(self) -> None:
    """'takeChildren' gives items that live with their list."""
    self._run(_TAKE_CHILDREN)

  def test_the_children_handed_on_are_qt_s(self) -> None:
    """The list 'takeChildren' gave, handed to 'addChildren',
    'insertChildren', 'addTopLevelItems' or 'insertTopLevelItems', leaves
    its items to Qt."""
    self._run(_MOVE_CHILDREN)

  def test_a_child_removed_is_python_s(self) -> None:
    """'removeChild' gives its child back, and no other item."""
    self._run(_REMOVE_CHILD)

  def test_a_top_level_item_taken_out_is_python_s(self) -> None:
    """'takeTopLevelItem' gives an item Python removes, once."""
    self._run(_TAKE_TOP)

  def test_a_list_item_taken_out_is_python_s(self) -> None:
    """'takeItem' gives an item Python removes; added to another list,
    it is that list's."""
    self._run(_TAKE_ITEM)


if __name__ == '__main__':
  from unittest import main
  main()
