"""
The 'cutienator.Qt3DLogic' package provides the cute classes of the part
of Qt named Qt3DLogic, under the name PySide6 has for it.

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
    'Qt3DLogic',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from . import Qt3DLogic
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('Qt3DLogic',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt3_d_logic__logic__callback_job',
       'CallbackJob'):
          'Qt3DLogic.Logic.CallbackJob',
      ('_qt3_d_logic__logic__executor',
       'Executor'):
          'Qt3DLogic.Logic.Executor',
      ('_qt3_d_logic__logic__handler', 'Handler'): 'Qt3DLogic.Logic.Handler',
      ('_qt3_d_logic__logic__handler_functor',
       'HandlerFunctor'):
          'Qt3DLogic.Logic.HandlerFunctor',
      ('_qt3_d_logic__logic__handler_manager',
       'HandlerManager'):
          'Qt3DLogic.Logic.HandlerManager',
      ('_qt3_d_logic__logic__manager', 'Manager'): 'Qt3DLogic.Logic.Manager',
      ('_qt3_d_logic__q_frame_action',
       'QFrameAction'):
          'Qt3DLogic.QFrameAction',
      ('_qt3_d_logic__q_frame_action_private',
       'QFrameActionPrivate'):
          'Qt3DLogic.QFrameActionPrivate',
      ('_qt3_d_logic__q_logic_aspect',
       'QLogicAspect'):
          'Qt3DLogic.QLogicAspect',
      ('_qt3_d_logic__q_logic_aspect_private',
       'QLogicAspectPrivate'):
          'Qt3DLogic.QLogicAspectPrivate',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.Qt3DLogic import Qt3DLogic'. Python calls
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
