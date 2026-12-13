"""
TestWidgetItemsOwnedByParent20261212 tests the constructors of
QTreeWidgetItem and QListWidgetItem written by hand on 2026-12-12: an item
made with a tree, a parent item or a list that is not None is left to Qt,
which removes it with the tree or by 'clear', so dropping the cute item
afterwards removes nothing a second time; an item made without one stays
Python's. And 'copy.copy' of a QTreeWidgetItem is refused, naming
'clone()'.

Each check runs in a process of its own, with a QApplication of its own:
a crash ends that process, and the test fails with what it printed. Where
the target file of QtWidgets here is not built yet, the test is skipped,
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

#  What 'Rituals' says when a ritual is not built here yet.
NOT_BUILT = (
    'is not offered by',
    'which is not installed here',
    'was not built here',
    "between Qt's own '#if' lines",
)
#  The line the process of its own prints, before what Rituals said,
#  when a ritual it calls is not built here yet.
NOT_BUILT_MARK = 'NOT BUILT HERE YET: '

#  The head of every script: the application, and the catch of a ritual
#  not built here yet around the body, which is indented under 'try:'.
_HEAD = """
import copy
import gc
import sys
from cutienator.QtWidgets import QApplication, QListWidget, QListWidgetItem
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem
NOT_BUILT = %r
app = QApplication(sys.argv[:1])
try:
%s
except NotImplementedError as exception:
  if not any(words in str(exception) for words in NOT_BUILT):
    raise
  print(%r + str(exception), flush=True)
  sys.exit(0)
print('done', flush=True)
"""

#  A tree item made with the tree, kept, then the tree cleared, then the
#  item dropped.
_TREE = """
  tree = QTreeWidget()
  item = QTreeWidgetItem(tree, ['x'])
  assert not item.uglySide.isOwned(), 'the tree holds the item'
  assert tree.topLevelItemCount() == 1, tree.topLevelItemCount()
  tree.clear()
  del item
  gc.collect()
  other = QTreeWidgetItem(tree)
  assert not other.uglySide.isOwned()
  del tree
  gc.collect()
  del other
  gc.collect()
"""

#  A tree item made with a parent item, the parent in the tree, kept,
#  then the tree cleared, then the item dropped. A child made with a
#  preceding item as well.
_CHILD = """
  tree = QTreeWidget()
  top = QTreeWidgetItem(tree, ['top'])
  child = QTreeWidgetItem(top, ['child'])
  after = QTreeWidgetItem(top, child)
  assert not child.uglySide.isOwned(), 'the parent holds the child'
  assert not after.uglySide.isOwned(), 'the parent holds the child'
  assert top.childCount() == 2, top.childCount()
  tree.clear()
  del child, after, top
  gc.collect()
"""

#  Items made with None, or with nothing, stay Python's, and Python
#  removes them; a preceding item with no tree inserts nothing.
_OWN = """
  alone = QTreeWidgetItem(['alone'])
  assert alone.uglySide.isOwned()
  none = QTreeWidgetItem(None, ['none'])
  assert none.uglySide.isOwned()
  noTree = QTreeWidgetItem(None, alone)
  assert noTree.uglySide.isOwned()
  noParent = QTreeWidgetItem(None, None)
  assert noParent.uglySide.isOwned()
  plain = QListWidgetItem('plain')
  assert plain.uglySide.isOwned()
  del alone, none, noTree, noParent, plain
  gc.collect()
"""

#  A list item made with the list, kept, then the list cleared, then the
#  item dropped.
_LIST = """
  view = QListWidget()
  item = QListWidgetItem('x', view)
  bare = QListWidgetItem(view)
  assert not item.uglySide.isOwned(), 'the list holds the item'
  assert not bare.uglySide.isOwned(), 'the list holds the item'
  assert view.count() == 2, view.count()
  view.clear()
  del item, bare
  gc.collect()
"""

#  Copies of a tree item are refused, naming 'clone()'; a clone is made.
_COPY = """
  item = QTreeWidgetItem(['x'])
  for copier in (copy.copy, copy.deepcopy):
    try:
      copier(item)
    except TypeError as exception:
      assert "'clone()'" in str(exception), str(exception)
    else:
      raise AssertionError('%s was not refused' % copier.__name__)
  made = item.clone()
  assert made.text(0) == 'x', made.text(0)
"""


class TestWidgetItemsOwnedByParent20261212(BaseTest):
  """QTreeWidgetItem and QListWidgetItem made with a holder are Qt's."""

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

  def test_tree_item_left_to_the_tree(self) -> None:
    """An item made with its tree, kept, outlives 'clear' safely."""
    self._run(_TREE)

  def test_child_left_to_the_parent(self) -> None:
    """A child made with its parent item, kept, outlives 'clear'
    safely."""
    self._run(_CHILD)

  def test_items_without_holder_stay_python_s(self) -> None:
    """An item made with None or with nothing is Python's."""
    self._run(_OWN)

  def test_list_item_left_to_the_list(self) -> None:
    """An item made with its list, kept, outlives 'clear' safely."""
    self._run(_LIST)

  def test_tree_item_copy_names_clone(self) -> None:
    """'copy.copy' and 'copy.deepcopy' of a QTreeWidgetItem are refused
    with TypeError naming 'clone()'."""
    self._run(_COPY)
