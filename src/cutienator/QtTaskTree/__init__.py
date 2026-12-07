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
    'QtTaskTree',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from . import QtTaskTree
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QtTaskTree',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt_task_tree__do', 'Do'): 'QtTaskTree.Do',
      ('_qt_task_tree__else', 'Else'): 'QtTaskTree.Else',
      ('_qt_task_tree__else_if', 'ElseIf'): 'QtTaskTree.ElseIf',
      ('_qt_task_tree__else_if_item', 'ElseIfItem'): 'QtTaskTree.ElseIfItem',
      ('_qt_task_tree__else_item', 'ElseItem'): 'QtTaskTree.ElseItem',
      ('_qt_task_tree__executable_item',
       'ExecutableItem'):
          'QtTaskTree.ExecutableItem',
      ('_qt_task_tree__execution_mode',
       'ExecutionMode'):
          'QtTaskTree.ExecutionMode',
      ('_qt_task_tree__for', 'For'): 'QtTaskTree.For',
      ('_qt_task_tree__forever', 'Forever'): 'QtTaskTree.Forever',
      ('_qt_task_tree__forever_iterator',
       'ForeverIterator'):
          'QtTaskTree.ForeverIterator',
      ('_qt_task_tree__group', 'Group'): 'QtTaskTree.Group',
      ('_qt_task_tree__group_item', 'GroupItem'): 'QtTaskTree.GroupItem',
      ('_qt_task_tree__group_item',
       'GroupItem.GroupData'):
          'QtTaskTree.GroupItem.GroupData',
      ('_qt_task_tree__group_item',
       'GroupItem.GroupHandler'):
          'QtTaskTree.GroupItem.GroupHandler',
      ('_qt_task_tree__group_item',
       'GroupItem.TaskHandler'):
          'QtTaskTree.GroupItem.TaskHandler',
      ('_qt_task_tree__if', 'If'): 'QtTaskTree.If',
      ('_qt_task_tree__iterator', 'Iterator'): 'QtTaskTree.Iterator',
      ('_qt_task_tree__iterator',
       'Iterator.LazyList'):
          'QtTaskTree.Iterator.LazyList',
      ('_qt_task_tree__parallel_limit',
       'ParallelLimit'):
          'QtTaskTree.ParallelLimit',
      ('_qt_task_tree__q_barrier', 'QBarrier'): 'QtTaskTree.QBarrier',
      ('_qt_task_tree__q_network_reply_wrapper',
       'QNetworkReplyWrapper'):
          'QtTaskTree.QNetworkReplyWrapper',
      ('_qt_task_tree__q_parallel_task_tree_runner',
       'QParallelTaskTreeRunner'):
          'QtTaskTree.QParallelTaskTreeRunner',
      ('_qt_task_tree__q_process_task_adapter',
       'QProcessTaskAdapter'):
          'QtTaskTree.QProcessTaskAdapter',
      ('_qt_task_tree__q_process_task_deleter',
       'QProcessTaskDeleter'):
          'QtTaskTree.QProcessTaskDeleter',
      ('_qt_task_tree__q_sequential_task_tree_runner',
       'QSequentialTaskTreeRunner'):
          'QtTaskTree.QSequentialTaskTreeRunner',
      ('_qt_task_tree__q_single_task_tree_runner',
       'QSingleTaskTreeRunner'):
          'QtTaskTree.QSingleTaskTreeRunner',
      ('_qt_task_tree__q_started_barrier',
       'QStartedBarrier'):
          'QtTaskTree.QStartedBarrier',
      ('_qt_task_tree__q_sync_task', 'QSyncTask'): 'QtTaskTree.QSyncTask',
      ('_qt_task_tree__q_task_interface',
       'QTaskInterface'):
          'QtTaskTree.QTaskInterface',
      ('_qt_task_tree__q_task_tree', 'QTaskTree'): 'QtTaskTree.QTaskTree',
      ('_qt_task_tree__q_task_tree_task_adapter',
       'QTaskTreeTaskAdapter'):
          'QtTaskTree.QTaskTreeTaskAdapter',
      ('_qt_task_tree__q_tcp_socket_wrapper',
       'QTcpSocketWrapper'):
          'QtTaskTree.QTcpSocketWrapper',
      ('_qt_task_tree__q_thread_function_base',
       'QThreadFunctionBase'):
          'QtTaskTree.QThreadFunctionBase',
      ('_qt_task_tree__q_timeout_task_adapter',
       'QTimeoutTaskAdapter'):
          'QtTaskTree.QTimeoutTaskAdapter',
      ('_qt_task_tree__repeat_iterator',
       'RepeatIterator'):
          'QtTaskTree.RepeatIterator',
      ('_qt_task_tree__storage_base',
       'StorageBase'):
          'QtTaskTree.StorageBase',
      ('_qt_task_tree__then', 'Then'): 'QtTaskTree.Then',
      ('_qt_task_tree__then_item', 'ThenItem'): 'QtTaskTree.ThenItem',
      ('_qt_task_tree__until_iterator',
       'UntilIterator'):
          'QtTaskTree.UntilIterator',
      ('_qt_task_tree__when', 'When'): 'QtTaskTree.When',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtTaskTree import QtTaskTree'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
      globals()[name] = value
      return value
    try:
      fileName = __class_files__[name]
    except KeyError:
      infoSpec = """module '%s' has no attribute '%s'"""
      raise AttributeError(infoSpec % (__name__, name)) from None
    module = importlib.import_module('.%s' % fileName, __name__)
    value = getattr(module, name)
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names every class of the part, brought in or not."""
    return [*__all__]
