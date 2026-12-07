"""
The 'cutienator.QtConcurrent' package provides the cute classes of the
part of Qt named QtConcurrent, under the name PySide6 has for it.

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
    'QtConcurrent',
    'QtPrivate',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from . import QtConcurrent
  from . import QtPrivate
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QtConcurrent', 'QtPrivate',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt_concurrent__block_size_manager',
       'BlockSizeManager'):
          'QtConcurrent.BlockSizeManager',
      ('_qt_concurrent__median', 'Median'): 'QtConcurrent.Median',
      ('_qt_concurrent__task_start_parameters',
       'TaskStartParameters'):
          'QtConcurrent.TaskStartParameters',
      ('_qt_concurrent__thread_engine_barrier',
       'ThreadEngineBarrier'):
          'QtConcurrent.ThreadEngineBarrier',
      ('_qt_concurrent__thread_engine_base',
       'ThreadEngineBase'):
          'QtConcurrent.ThreadEngineBase',
      ('_qt_private__push_back_wrapper',
       'PushBackWrapper'):
          'QtPrivate.PushBackWrapper',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtConcurrent import QtPrivate'. Python calls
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
