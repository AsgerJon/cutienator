"""
The 'cutienator.Qt3DInput' package provides the cute classes of the part
of Qt named Qt3DInput, under the name PySide6 has for it.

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
    'Qt3DInput',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from . import Qt3DInput
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('Qt3DInput',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt3_d_input__q_abstract_action_input',
       'QAbstractActionInput'):
          'Qt3DInput.QAbstractActionInput',
      ('_qt3_d_input__q_abstract_axis_input',
       'QAbstractAxisInput'):
          'Qt3DInput.QAbstractAxisInput',
      ('_qt3_d_input__q_abstract_physical_device',
       'QAbstractPhysicalDevice'):
          'Qt3DInput.QAbstractPhysicalDevice',
      ('_qt3_d_input__q_action', 'QAction'): 'Qt3DInput.QAction',
      ('_qt3_d_input__q_action_input',
       'QActionInput'):
          'Qt3DInput.QActionInput',
      ('_qt3_d_input__q_analog_axis_input',
       'QAnalogAxisInput'):
          'Qt3DInput.QAnalogAxisInput',
      ('_qt3_d_input__q_axis', 'QAxis'): 'Qt3DInput.QAxis',
      ('_qt3_d_input__q_axis_accumulator',
       'QAxisAccumulator'):
          'Qt3DInput.QAxisAccumulator',
      ('_qt3_d_input__q_axis_setting',
       'QAxisSetting'):
          'Qt3DInput.QAxisSetting',
      ('_qt3_d_input__q_button_axis_input',
       'QButtonAxisInput'):
          'Qt3DInput.QButtonAxisInput',
      ('_qt3_d_input__q_input_aspect',
       'QInputAspect'):
          'Qt3DInput.QInputAspect',
      ('_qt3_d_input__q_input_chord',
       'QInputChord'):
          'Qt3DInput.QInputChord',
      ('_qt3_d_input__q_input_sequence',
       'QInputSequence'):
          'Qt3DInput.QInputSequence',
      ('_qt3_d_input__q_input_settings',
       'QInputSettings'):
          'Qt3DInput.QInputSettings',
      ('_qt3_d_input__q_key_event', 'QKeyEvent'): 'Qt3DInput.QKeyEvent',
      ('_qt3_d_input__q_keyboard_device',
       'QKeyboardDevice'):
          'Qt3DInput.QKeyboardDevice',
      ('_qt3_d_input__q_keyboard_handler',
       'QKeyboardHandler'):
          'Qt3DInput.QKeyboardHandler',
      ('_qt3_d_input__q_logical_device',
       'QLogicalDevice'):
          'Qt3DInput.QLogicalDevice',
      ('_qt3_d_input__q_mouse_device',
       'QMouseDevice'):
          'Qt3DInput.QMouseDevice',
      ('_qt3_d_input__q_mouse_event',
       'QMouseEvent'):
          'Qt3DInput.QMouseEvent',
      ('_qt3_d_input__q_mouse_handler',
       'QMouseHandler'):
          'Qt3DInput.QMouseHandler',
      ('_qt3_d_input__q_wheel_event',
       'QWheelEvent'):
          'Qt3DInput.QWheelEvent',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.Qt3DInput import Qt3DInput'. Python calls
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
