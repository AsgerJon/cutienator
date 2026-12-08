"""
The namespace 'Qt3DInput' of Qt, a package of 'cutienator.Qt3DInput':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.Qt3DInput import Qt3DInput
  Qt3DInput.QAbstractActionInput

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
    'QAbstractActionInput',
    'QAbstractAxisInput',
    'QAbstractPhysicalDevice',
    'QAction',
    'QAxis',
    'QAxisSetting',
    'QInputAspect',
    'QActionInput',
    'QAnalogAxisInput',
    'QAxisAccumulator',
    'QButtonAxisInput',
    'QInputChord',
    'QInputSequence',
    'QInputSettings',
    'QKeyboardDevice',
    'QMouseDevice',
    'QKeyEvent',
    'QKeyboardHandler',
    'QMouseEvent',
    'QWheelEvent',
    'QMouseHandler',
    'QLogicalDevice',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._qt3_d_input__q_abstract_action_input import QAbstractActionInput
  from .._qt3_d_input__q_abstract_axis_input import QAbstractAxisInput
  from .._qt3_d_input__q_abstract_physical_device import QAbstractPhysicalDevice
  from .._qt3_d_input__q_action import QAction
  from .._qt3_d_input__q_axis import QAxis
  from .._qt3_d_input__q_axis_setting import QAxisSetting
  from .._qt3_d_input__q_input_aspect import QInputAspect
  from .._qt3_d_input__q_action_input import QActionInput
  from .._qt3_d_input__q_analog_axis_input import QAnalogAxisInput
  from .._qt3_d_input__q_axis_accumulator import QAxisAccumulator
  from .._qt3_d_input__q_button_axis_input import QButtonAxisInput
  from .._qt3_d_input__q_input_chord import QInputChord
  from .._qt3_d_input__q_input_sequence import QInputSequence
  from .._qt3_d_input__q_input_settings import QInputSettings
  from .._qt3_d_input__q_keyboard_device import QKeyboardDevice
  from .._qt3_d_input__q_mouse_device import QMouseDevice
  from .._qt3_d_input__q_key_event import QKeyEvent
  from .._qt3_d_input__q_keyboard_handler import QKeyboardHandler
  from .._qt3_d_input__q_mouse_event import QMouseEvent
  from .._qt3_d_input__q_wheel_event import QWheelEvent
  from .._qt3_d_input__q_mouse_handler import QMouseHandler
  from .._qt3_d_input__q_logical_device import QLogicalDevice
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'QAbstractActionInput': '_qt3_d_input__q_abstract_action_input',
      'QAbstractAxisInput': '_qt3_d_input__q_abstract_axis_input',
      'QAbstractPhysicalDevice': '_qt3_d_input__q_abstract_physical_device',
      'QAction': '_qt3_d_input__q_action',
      'QAxis': '_qt3_d_input__q_axis',
      'QAxisSetting': '_qt3_d_input__q_axis_setting',
      'QInputAspect': '_qt3_d_input__q_input_aspect',
      'QActionInput': '_qt3_d_input__q_action_input',
      'QAnalogAxisInput': '_qt3_d_input__q_analog_axis_input',
      'QAxisAccumulator': '_qt3_d_input__q_axis_accumulator',
      'QButtonAxisInput': '_qt3_d_input__q_button_axis_input',
      'QInputChord': '_qt3_d_input__q_input_chord',
      'QInputSequence': '_qt3_d_input__q_input_sequence',
      'QInputSettings': '_qt3_d_input__q_input_settings',
      'QKeyboardDevice': '_qt3_d_input__q_keyboard_device',
      'QMouseDevice': '_qt3_d_input__q_mouse_device',
      'QKeyEvent': '_qt3_d_input__q_key_event',
      'QKeyboardHandler': '_qt3_d_input__q_keyboard_handler',
      'QMouseEvent': '_qt3_d_input__q_mouse_event',
      'QWheelEvent': '_qt3_d_input__q_wheel_event',
      'QMouseHandler': '_qt3_d_input__q_mouse_handler',
      'QLogicalDevice': '_qt3_d_input__q_logical_device',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'Qt3DInput.QAbstractActionInput'. Python calls this for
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
      module = importlib.import_module('..%s' % __class_files__[name], __name__)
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
