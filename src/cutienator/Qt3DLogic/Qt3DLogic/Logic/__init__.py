"""
The namespace 'Qt3DLogic::Logic' of Qt, a package of 'cutienator.Qt3DLogic':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.Qt3DLogic import Qt3DLogic
  Qt3DLogic.Logic.HandlerManager

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'HandlerManager',
    'HandlerFunctor',
    'Manager',
    'Executor',
    'CallbackJob',
    'Handler',
    'JobTypes',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ..._qt3_d_logic__logic__handler_manager import HandlerManager
  from ..._qt3_d_logic__logic__handler_functor import HandlerFunctor
  from ..._qt3_d_logic__logic__manager import Manager
  from ..._qt3_d_logic__logic__executor import Executor
  from ..._qt3_d_logic__logic__callback_job import CallbackJob
  from ..._qt3_d_logic__logic__handler import Handler
  from . import JobTypes
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'HandlerManager': '_qt3_d_logic__logic__handler_manager',
      'HandlerFunctor': '_qt3_d_logic__logic__handler_functor',
      'Manager': '_qt3_d_logic__logic__manager',
      'Executor': '_qt3_d_logic__logic__executor',
      'CallbackJob': '_qt3_d_logic__logic__callback_job',
      'Handler': '_qt3_d_logic__logic__handler',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ('JobTypes',)
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'Qt3DLogic.Logic.HandlerManager'. Python calls this for
    a name the package does not hold yet, and what it gives is kept here for
    the next time.

    Raises
    ------

    AttributeError
      The namespace has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      module = importlib.import_module('...%s' % __class_files__[name], __name__)
      value = getattr(module, name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name))
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the namespace, brought in or not."""
    return [*__all__]
