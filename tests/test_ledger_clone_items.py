"""
TestLedgerCloneItems tests 'clone' of QTreeWidgetItem, QListWidgetItem,
QTableWidgetItem and QStandardItem, written by hand on 2026-12-14: Qt
leaves the copy to the caller, so it is Python's own, and is removed
once when its cute object goes; handed to Qt, as to a widget or a model,
it is left to Qt. Before that day a copy belonged to nobody and was
never removed.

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
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtWidgets import QApplication, QListWidget, QListWidgetItem
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem
NOT_BUILT = %r
app = QApplication(sys.argv[:1])
removed = []
real = Rituals.callFrom


def counting(partName, name, *args):
  if name in ('ritual_ZN15QTreeWidgetItemD1Ev',
              'ritual_ZN15QListWidgetItemD1Ev',
              'ritual_ZN16QTableWidgetItemD1Ev',
              'ritual_ZN13QStandardItemD1Ev'):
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

#  A copy of each of the four is Python's, is another item than the one
#  copied, and is removed once when dropped; the item copied stays.
_OWNED = """
  for cls in (QTreeWidgetItem, QListWidgetItem, QTableWidgetItem,
              QStandardItem):
    item = cls()
    copy = item.clone()
    assert type(copy) is cls, type(copy)
    assert copy is not item
    assert copy.uglySide.isOwned(), 'a copy is Python\\'s: %s' % cls
    assert item.uglySide.isOwned()
    address = copy.uglySide.getAddress()
    assert address != item.uglySide.getAddress()
    del copy
    gc.collect()
    assert removed == [address], (cls, removed)
    del removed[:]
    kept = item.uglySide.getAddress()
    del item
    gc.collect()
    assert removed == [kept], (cls, removed)
    del removed[:]
"""

#  A copy handed to Qt is Qt's, and Python removes none of them; the
#  items copied are kept to the end, so that no removal is theirs.
_HANDED = """
  tree, listed, table = QTreeWidget(), QListWidget(), QTableWidget(1, 1)
  model = QStandardItemModel()
  copied = [QTreeWidgetItem(['tree']), QListWidgetItem('list'),
            QTableWidgetItem('table'), QStandardItem('model')]
  first = copied[0].clone()
  tree.addTopLevelItem(first)
  second = copied[1].clone()
  listed.addItem(second)
  third = copied[2].clone()
  table.setItem(0, 0, third)
  fourth = copied[3].clone()
  model.appendRow(fourth)
  for copy in (first, second, third, fourth):
    assert not copy.uglySide.isOwned(), 'handed to Qt: %s' % type(copy)
  del first, second, third, fourth, copy
  gc.collect()
  assert removed == [], removed
  assert tree.topLevelItem(0).text(0) == 'tree'
  assert listed.item(0).text() == 'list'
  assert table.item(0, 0).text() == 'table'
  assert model.item(0).text() == 'model'
"""

#  The copy of an item of a tree has copies of its children, which the
#  copy holds: Python removes the copy alone, once, and Qt the children
#  with it; the item copied keeps its own.
_DEEP = """
  top = QTreeWidgetItem(['top'])
  child = QTreeWidgetItem(top, ['child'])
  copy = top.clone()
  assert copy.childCount() == 1, copy.childCount()
  inside = copy.child(0)
  assert inside is not child
  assert inside.text(0) == 'child'
  assert not inside.uglySide.isOwned(), 'the copy holds its child'
  address = copy.uglySide.getAddress()
  del inside, copy
  gc.collect()
  assert removed == [address], removed
  assert top.childCount() == 1 and top.child(0) is child
"""

#  The copy of an item a widget holds is Python's all the same.
_OF_A_HELD_ITEM = """
  tree = QTreeWidget()
  held = QTreeWidgetItem(tree, ['held'])
  assert not held.uglySide.isOwned()
  copy = held.clone()
  assert copy.uglySide.isOwned()
  assert copy.treeWidget() is None
  assert copy.text(0) == 'held'
  address = copy.uglySide.getAddress()
  del copy
  gc.collect()
  assert removed == [address], removed
  assert tree.topLevelItemCount() == 1
"""

#  Qt calls 'clone' of a class of a program, here for the cell of a
#  table that has no item yet: the item given back is left to Qt, also
#  where the function gives what Qt's own 'clone' made.
_QT_CALLS_CLONE = """
  calls = []

  class Mine(QTableWidgetItem):
    def clone(self):
      calls.append('mine')
      return Mine()

  class Plain(QTableWidgetItem):
    def clone(self):
      calls.append('plain')
      made = super().clone()
      assert made.uglySide.isOwned()
      return made

  for prototype, word in ((Mine(), 'mine'), (Plain(), 'plain')):
    table = QTableWidget(2, 2)
    table.setItemPrototype(prototype)
    model = table.model()
    assert model.setData(model.index(1, 1), 'x')
    assert calls == [word], calls
    del calls[:]
    got = table.item(1, 1)
    assert got.text() == 'x'
    assert not got.uglySide.isOwned(), 'the table holds the item'
    del got, table, model
    gc.collect()
  assert removed == [], removed
"""


class TestLedgerCloneItems(BaseTest):
  """A copy 'clone' gives is Python's own until it is handed to Qt."""

  def _run(self, body: str) -> None:
    """Runs a script in a process of its own, and fails with what it
    printed where it did not end well; skips where a ritual it calls is
    not there on this machine."""
    here = os.path.dirname(os.path.abspath(__file__))
    environment = dict(os.environ)  # type: Dict[str, str]
    paths = [os.path.join(os.path.dirname(here), 'src')]
    if environment.get('PYTHONPATH'):
      paths.append(environment['PYTHONPATH'])
    environment['PYTHONPATH'] = os.pathsep.join(paths)
    environment.setdefault('QT_QPA_PLATFORM', 'offscreen')
    script = _HEAD % (NOT_BUILT, body, NOT_BUILT_MARK)
    done = subprocess.run(
        [sys.executable, '-B', '-c', script], env=environment,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)
    said = done.stdout.decode('utf-8', 'replace')
    for line in said.splitlines():
      if line.startswith(NOT_BUILT_MARK):
        self.skipTest('the target file here has no ritual for it: %s' % (
            line[len(NOT_BUILT_MARK):][:160],))
    self.assertEqual(done.returncode, 0, said[-2000:])
    self.assertIn('done', said)

  def test_a_copy_is_removed_once(self) -> None:
    """A copy of each of the four classes is Python's own."""
    self._run(_OWNED)

  def test_a_copy_handed_to_qt_is_left_to_qt(self) -> None:
    """A widget or a model handed a copy holds it."""
    self._run(_HANDED)

  def test_the_copy_of_a_tree_item_holds_its_children(self) -> None:
    """Python removes the copy alone, and Qt its children with it."""
    self._run(_DEEP)

  def test_the_copy_of_an_item_a_widget_holds(self) -> None:
    """The copy belongs to no widget, and is Python's."""
    self._run(_OF_A_HELD_ITEM)

  def test_qt_calls_clone_of_a_program(self) -> None:
    """What a program's 'clone' gives Qt is left to Qt."""
    self._run(_QT_CALLS_CLONE)
