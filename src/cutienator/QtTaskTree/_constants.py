"""
The constants of Qt's namespace QtTaskTree and its function
'workflowPolicy': short names for what a group begins with, as in
'Group([parallel, stopOnError, first, second])'
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-26 (the ledger's P172), whole, and kept by
#  hand; see bin/dev_tooling/by_hand.txt. Qt declares them in
#  QtTaskTree/qtasktree.h.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..occult import Rituals
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _constant(cls: type, which: int) -> Any:
  """
  Gives an object that stands for a copy of one of the constants, which is
  made at its first use: a machine whose Qt has no QtTaskTree has the name
  all the same.

  Parameters
  ----------

  cls : type
    The cute class Qt declares it of.

  which : int
    Its place among the constants, as the ritual counts them.
  """
  one = cls.__new__(cls)
  one._noteCreation(cls, lambda: Rituals.callFrom(
      'QtTaskTree', 'ritual_cute_task_tree_constant', which))
  return one


def workflowPolicy(policy: QtTaskTree.WorkflowPolicy) -> Any:
  """
  Calls Qt's 'GroupItem QtTaskTree::workflowPolicy(WorkflowPolicy policy)':
  the item that says when a group is through, and with what.

  Parameters
  ----------

  policy : QtTaskTree.WorkflowPolicy
    As 'WorkflowPolicy.StopOnError', which a group has that says nothing.

  Returns
  -------

  QtTaskTree.GroupItem
    A new one, which Python owns.

  Raises
  ------

  TypeException
    'policy' is no member of 'WorkflowPolicy'.
  """
  if not isinstance(policy, QtTaskTree.WorkflowPolicy):
    raise TypeException('policy', policy, QtTaskTree.WorkflowPolicy)
  return QtTaskTree.GroupItem._cuteOwning(Rituals.callFrom(
      'QtTaskTree', 'ritual_cute_task_tree_policy', policy.value))


#  One after the other, as 'ParallelLimit(1)'.
sequential = _constant(QtTaskTree.ExecutionMode, 0)
#  All at once, as 'ParallelLimit(0)'.
parallel = _constant(QtTaskTree.ExecutionMode, 1)
#  As many at once as the machine has processors, less one.
parallelIdealThreadCountLimit = _constant(QtTaskTree.ExecutionMode, 2)
#  What 'workflowPolicy' gives for the member of the same name.
stopOnError = _constant(QtTaskTree.GroupItem, 3)
continueOnError = _constant(QtTaskTree.GroupItem, 4)
stopOnSuccess = _constant(QtTaskTree.GroupItem, 5)
continueOnSuccess = _constant(QtTaskTree.GroupItem, 6)
stopOnSuccessOrError = _constant(QtTaskTree.GroupItem, 7)
finishAllAndSuccess = _constant(QtTaskTree.GroupItem, 8)
finishAllAndError = _constant(QtTaskTree.GroupItem, 9)
#  Nothing at all.
nullItem = _constant(QtTaskTree.GroupItem, 10)
#  Does nothing, and that well.
successItem = _constant(QtTaskTree.ExecutableItem, 11)
#  Does nothing, and fails.
errorItem = _constant(QtTaskTree.ExecutableItem, 12)
