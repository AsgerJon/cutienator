"""
The namespace 'Qt3DInput::Input::Quick' of Qt, a package of 'cutienator.Qt3DQuickInput':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.Qt3DQuickInput import Qt3DInput
  Qt3DInput.Input.Quick.Quick3DAction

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
    'Quick3DAction',
    'Quick3DAxis',
    'Quick3DInputChord',
    'Quick3DInputSequence',
    'Quick3DLogicalDevice',
    'Quick3DPhysicalDevice',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ...._qt3_d_input__input__quick__quick3_d_action import Quick3DAction
  from ...._qt3_d_input__input__quick__quick3_d_axis import Quick3DAxis
  from ...._qt3_d_input__input__quick__quick3_d_input_chord import Quick3DInputChord
  from ...._qt3_d_input__input__quick__quick3_d_input_sequence import Quick3DInputSequence
  from ...._qt3_d_input__input__quick__quick3_d_logical_device import Quick3DLogicalDevice
  from ...._qt3_d_input__input__quick__quick3_d_physical_device import Quick3DPhysicalDevice
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'Quick3DAction': '_qt3_d_input__input__quick__quick3_d_action',
      'Quick3DAxis': '_qt3_d_input__input__quick__quick3_d_axis',
      'Quick3DInputChord': '_qt3_d_input__input__quick__quick3_d_input_chord',
      'Quick3DInputSequence': '_qt3_d_input__input__quick__quick3_d_input_sequence',
      'Quick3DLogicalDevice': '_qt3_d_input__input__quick__quick3_d_logical_device',
      'Quick3DPhysicalDevice': '_qt3_d_input__input__quick__quick3_d_physical_device',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'Qt3DInput.Input.Quick.Quick3DAction'. Python calls this
    for a name the package does not hold yet, and what it gives is kept here
    for the next time.

    Raises
    ------

    AttributeError
      The namespace has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      module = importlib.import_module('....%s' % __class_files__[name], __name__)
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
