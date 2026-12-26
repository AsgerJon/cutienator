"""
The 'cutienator.QtTaskTree' package provides the cute classes of the
part of Qt named QtTaskTree, under the name PySide6 has for it.

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'Do',
    'Else',
    'ElseIf',
    'ElseIfItem',
    'ElseItem',
    'For',
    'GroupItem',
    'If',
    'Iterator',
    'QParallelTaskTreeRunner',
    'QSequentialTaskTreeRunner',
    'QSingleTaskTreeRunner',
    'QTaskTreeTaskAdapter',
    'QTimeoutTaskAdapter',
    'Storage',
    'StorageBase',
    'Then',
    'ThenItem',
    'When',
    'ExecutionMode',
    'ForeverIterator',
    'RepeatIterator',
    'UntilIterator',
    'ParallelLimit',
    'ExecutableItem',
    'Forever',
    'Group',
    'QSyncTask',
    'QBarrier',
    'QTaskInterface',
    'QTaskTree',
    'QProcessTaskAdapter',
    'QProcessTaskDeleter',
    'QStartedBarrier',
    'QTcpSocketWrapper',
    'QThreadFunctionBase',
    'QNetworkReplyWrapper',
    'continueOnError',
    'continueOnSuccess',
    'errorItem',
    'finishAllAndError',
    'finishAllAndSuccess',
    'nullItem',
    'parallel',
    'parallelIdealThreadCountLimit',
    'sequential',
    'stopOnError',
    'stopOnSuccess',
    'stopOnSuccessOrError',
    'successItem',
    'workflowPolicy',
    'CallDoneFlag',
    'CallDone',
    'DoneResult',
    'DoneWith',
    'SetupResult',
    'WorkflowPolicy',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._do import Do
  from ._else import Else
  from ._else_if import ElseIf
  from ._else_if_item import ElseIfItem
  from ._else_item import ElseItem
  from ._for import For
  from ._group_item import GroupItem
  from ._if import If
  from ._iterator import Iterator
  from ._q_parallel_task_tree_runner import QParallelTaskTreeRunner
  from ._q_sequential_task_tree_runner import QSequentialTaskTreeRunner
  from ._q_single_task_tree_runner import QSingleTaskTreeRunner
  from ._q_task_tree_task_adapter import QTaskTreeTaskAdapter
  from ._q_timeout_task_adapter import QTimeoutTaskAdapter
  from ._storage import Storage
  from ._storage_base import StorageBase
  from ._then import Then
  from ._then_item import ThenItem
  from ._when import When
  from ._execution_mode import ExecutionMode
  from ._forever_iterator import ForeverIterator
  from ._repeat_iterator import RepeatIterator
  from ._until_iterator import UntilIterator
  from ._parallel_limit import ParallelLimit
  from ._executable_item import ExecutableItem
  from ._forever import Forever
  from ._group import Group
  from ._q_sync_task import QSyncTask
  from ._q_barrier import QBarrier
  from ._q_task_interface import QTaskInterface
  from ._q_task_tree import QTaskTree
  from ._q_process_task_adapter import QProcessTaskAdapter
  from ._q_process_task_deleter import QProcessTaskDeleter
  from ._q_started_barrier import QStartedBarrier
  from ._q_tcp_socket_wrapper import QTcpSocketWrapper
  from ._q_thread_function_base import QThreadFunctionBase
  from ._q_network_reply_wrapper import QNetworkReplyWrapper
  from ._constants import continueOnError
  from ._constants import continueOnSuccess
  from ._constants import errorItem
  from ._constants import finishAllAndError
  from ._constants import finishAllAndSuccess
  from ._constants import nullItem
  from ._constants import parallel
  from ._constants import parallelIdealThreadCountLimit
  from ._constants import sequential
  from ._constants import stopOnError
  from ._constants import stopOnSuccess
  from ._constants import stopOnSuccessOrError
  from ._constants import successItem
  from ._constants import workflowPolicy
  from ._call_done_flag import CallDoneFlag
  from ._call_done_flag import CallDone
  from ._done_result import DoneResult
  from ._done_with import DoneWith
  from ._setup_result import SetupResult
  from ._workflow_policy import WorkflowPolicy
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'QtTaskTree'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'Do': '_do',
      'Else': '_else',
      'ElseIf': '_else_if',
      'ElseIfItem': '_else_if_item',
      'ElseItem': '_else_item',
      'For': '_for',
      'GroupItem': '_group_item',
      'If': '_if',
      'Iterator': '_iterator',
      'QParallelTaskTreeRunner': '_q_parallel_task_tree_runner',
      'QSequentialTaskTreeRunner': '_q_sequential_task_tree_runner',
      'QSingleTaskTreeRunner': '_q_single_task_tree_runner',
      'QTaskTreeTaskAdapter': '_q_task_tree_task_adapter',
      'QTimeoutTaskAdapter': '_q_timeout_task_adapter',
      'Storage': '_storage',
      'StorageBase': '_storage_base',
      'Then': '_then',
      'ThenItem': '_then_item',
      'When': '_when',
      'ExecutionMode': '_execution_mode',
      'ForeverIterator': '_forever_iterator',
      'RepeatIterator': '_repeat_iterator',
      'UntilIterator': '_until_iterator',
      'ParallelLimit': '_parallel_limit',
      'ExecutableItem': '_executable_item',
      'Forever': '_forever',
      'Group': '_group',
      'QSyncTask': '_q_sync_task',
      'QBarrier': '_q_barrier',
      'QTaskInterface': '_q_task_interface',
      'QTaskTree': '_q_task_tree',
      'QProcessTaskAdapter': '_q_process_task_adapter',
      'QProcessTaskDeleter': '_q_process_task_deleter',
      'QStartedBarrier': '_q_started_barrier',
      'QTcpSocketWrapper': '_q_tcp_socket_wrapper',
      'QThreadFunctionBase': '_q_thread_function_base',
      'QNetworkReplyWrapper': '_q_network_reply_wrapper',
      'continueOnError': '_constants',
      'continueOnSuccess': '_constants',
      'errorItem': '_constants',
      'finishAllAndError': '_constants',
      'finishAllAndSuccess': '_constants',
      'nullItem': '_constants',
      'parallel': '_constants',
      'parallelIdealThreadCountLimit': '_constants',
      'sequential': '_constants',
      'stopOnError': '_constants',
      'stopOnSuccess': '_constants',
      'stopOnSuccessOrError': '_constants',
      'successItem': '_constants',
      'workflowPolicy': '_constants',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'CallDoneFlag': '_call_done_flag',
      'CallDone': '_call_done_flag',
      'DoneResult': '_done_result',
      'DoneWith': '_done_with',
      'SetupResult': '_setup_result',
      'WorkflowPolicy': '_workflow_policy',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_do', 'Do'): 'QtTaskTree.Do',
      ('_else', 'Else'): 'QtTaskTree.Else',
      ('_else_if', 'ElseIf'): 'QtTaskTree.ElseIf',
      ('_else_if_item', 'ElseIfItem'): 'QtTaskTree.ElseIfItem',
      ('_else_item', 'ElseItem'): 'QtTaskTree.ElseItem',
      ('_executable_item', 'ExecutableItem'): 'QtTaskTree.ExecutableItem',
      ('_execution_mode', 'ExecutionMode'): 'QtTaskTree.ExecutionMode',
      ('_for', 'For'): 'QtTaskTree.For',
      ('_forever', 'Forever'): 'QtTaskTree.Forever',
      ('_forever_iterator', 'ForeverIterator'): 'QtTaskTree.ForeverIterator',
      ('_group', 'Group'): 'QtTaskTree.Group',
      ('_group_item', 'GroupItem'): 'QtTaskTree.GroupItem',
      ('_group_item',
       'GroupItem.GroupData'):
          'QtTaskTree.GroupItem.GroupData',
      ('_group_item',
       'GroupItem.GroupHandler'):
          'QtTaskTree.GroupItem.GroupHandler',
      ('_group_item',
       'GroupItem.TaskHandler'):
          'QtTaskTree.GroupItem.TaskHandler',
      ('_if', 'If'): 'QtTaskTree.If',
      ('_iterator', 'Iterator'): 'QtTaskTree.Iterator',
      ('_parallel_limit', 'ParallelLimit'): 'QtTaskTree.ParallelLimit',
      ('_q_barrier', 'QBarrier'): 'QtTaskTree.QBarrier',
      ('_q_network_reply_wrapper',
       'QNetworkReplyWrapper'):
          'QtTaskTree.QNetworkReplyWrapper',
      ('_q_parallel_task_tree_runner',
       'QParallelTaskTreeRunner'):
          'QtTaskTree.QParallelTaskTreeRunner',
      ('_q_process_task_adapter',
       'QProcessTaskAdapter'):
          'QtTaskTree.QProcessTaskAdapter',
      ('_q_process_task_deleter',
       'QProcessTaskDeleter'):
          'QtTaskTree.QProcessTaskDeleter',
      ('_q_sequential_task_tree_runner',
       'QSequentialTaskTreeRunner'):
          'QtTaskTree.QSequentialTaskTreeRunner',
      ('_q_single_task_tree_runner',
       'QSingleTaskTreeRunner'):
          'QtTaskTree.QSingleTaskTreeRunner',
      ('_q_started_barrier',
       'QStartedBarrier'):
          'QtTaskTree.QStartedBarrier',
      ('_q_sync_task', 'QSyncTask'): 'QtTaskTree.QSyncTask',
      ('_q_task_interface', 'QTaskInterface'): 'QtTaskTree.QTaskInterface',
      ('_q_task_tree', 'QTaskTree'): 'QtTaskTree.QTaskTree',
      ('_q_task_tree_task_adapter',
       'QTaskTreeTaskAdapter'):
          'QtTaskTree.QTaskTreeTaskAdapter',
      ('_q_tcp_socket_wrapper',
       'QTcpSocketWrapper'):
          'QtTaskTree.QTcpSocketWrapper',
      ('_q_thread_function_base',
       'QThreadFunctionBase'):
          'QtTaskTree.QThreadFunctionBase',
      ('_q_timeout_task_adapter',
       'QTimeoutTaskAdapter'):
          'QtTaskTree.QTimeoutTaskAdapter',
      ('_repeat_iterator', 'RepeatIterator'): 'QtTaskTree.RepeatIterator',
      ('_storage', 'Storage'): 'QtTaskTree.Storage',
      ('_storage_base', 'StorageBase'): 'QtTaskTree.StorageBase',
      ('_then', 'Then'): 'QtTaskTree.Then',
      ('_then_item', 'ThenItem'): 'QtTaskTree.ThenItem',
      ('_until_iterator', 'UntilIterator'): 'QtTaskTree.UntilIterator',
      ('_when', 'When'): 'QtTaskTree.When',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtTaskTree import Do'. Python calls this for a name the
    package does not hold yet. A class is brought in with its file, which
    brings in the files that class needs and no others. A namespace is a
    package of its own. A member of an enumerating class is taken from that
    class: C++ has it as a name of the package itself. What this gives is
    kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
