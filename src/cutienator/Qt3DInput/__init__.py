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

  from ._q_abstract_action_input import QAbstractActionInput
  from ._q_abstract_axis_input import QAbstractAxisInput
  from ._q_abstract_physical_device import QAbstractPhysicalDevice
  from ._q_action import QAction
  from ._q_axis import QAxis
  from ._q_axis_setting import QAxisSetting
  from ._q_input_aspect import QInputAspect
  from ._q_action_input import QActionInput
  from ._q_analog_axis_input import QAnalogAxisInput
  from ._q_axis_accumulator import QAxisAccumulator
  from ._q_button_axis_input import QButtonAxisInput
  from ._q_input_chord import QInputChord
  from ._q_input_sequence import QInputSequence
  from ._q_input_settings import QInputSettings
  from ._q_keyboard_device import QKeyboardDevice
  from ._q_mouse_device import QMouseDevice
  from ._q_key_event import QKeyEvent
  from ._q_keyboard_handler import QKeyboardHandler
  from ._q_mouse_event import QMouseEvent
  from ._q_wheel_event import QWheelEvent
  from ._q_mouse_handler import QMouseHandler
  from ._q_logical_device import QLogicalDevice
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'Qt3DInput'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QAbstractActionInput': '_q_abstract_action_input',
      'QAbstractAxisInput': '_q_abstract_axis_input',
      'QAbstractPhysicalDevice': '_q_abstract_physical_device',
      'QAction': '_q_action',
      'QAxis': '_q_axis',
      'QAxisSetting': '_q_axis_setting',
      'QInputAspect': '_q_input_aspect',
      'QActionInput': '_q_action_input',
      'QAnalogAxisInput': '_q_analog_axis_input',
      'QAxisAccumulator': '_q_axis_accumulator',
      'QButtonAxisInput': '_q_button_axis_input',
      'QInputChord': '_q_input_chord',
      'QInputSequence': '_q_input_sequence',
      'QInputSettings': '_q_input_settings',
      'QKeyboardDevice': '_q_keyboard_device',
      'QMouseDevice': '_q_mouse_device',
      'QKeyEvent': '_q_key_event',
      'QKeyboardHandler': '_q_keyboard_handler',
      'QMouseEvent': '_q_mouse_event',
      'QWheelEvent': '_q_wheel_event',
      'QMouseHandler': '_q_mouse_handler',
      'QLogicalDevice': '_q_logical_device',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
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
      ('_q_abstract_action_input',
       'QAbstractActionInput'):
          'Qt3DInput.QAbstractActionInput',
      ('_q_abstract_axis_input',
       'QAbstractAxisInput'):
          'Qt3DInput.QAbstractAxisInput',
      ('_q_abstract_physical_device',
       'QAbstractPhysicalDevice'):
          'Qt3DInput.QAbstractPhysicalDevice',
      ('_q_action', 'QAction'): 'Qt3DInput.QAction',
      ('_q_action_input', 'QActionInput'): 'Qt3DInput.QActionInput',
      ('_q_analog_axis_input',
       'QAnalogAxisInput'):
          'Qt3DInput.QAnalogAxisInput',
      ('_q_axis', 'QAxis'): 'Qt3DInput.QAxis',
      ('_q_axis_accumulator',
       'QAxisAccumulator'):
          'Qt3DInput.QAxisAccumulator',
      ('_q_axis_setting', 'QAxisSetting'): 'Qt3DInput.QAxisSetting',
      ('_q_button_axis_input',
       'QButtonAxisInput'):
          'Qt3DInput.QButtonAxisInput',
      ('_q_input_aspect', 'QInputAspect'): 'Qt3DInput.QInputAspect',
      ('_q_input_chord', 'QInputChord'): 'Qt3DInput.QInputChord',
      ('_q_input_sequence', 'QInputSequence'): 'Qt3DInput.QInputSequence',
      ('_q_input_settings', 'QInputSettings'): 'Qt3DInput.QInputSettings',
      ('_q_key_event', 'QKeyEvent'): 'Qt3DInput.QKeyEvent',
      ('_q_keyboard_device', 'QKeyboardDevice'): 'Qt3DInput.QKeyboardDevice',
      ('_q_keyboard_handler',
       'QKeyboardHandler'):
          'Qt3DInput.QKeyboardHandler',
      ('_q_logical_device', 'QLogicalDevice'): 'Qt3DInput.QLogicalDevice',
      ('_q_mouse_device', 'QMouseDevice'): 'Qt3DInput.QMouseDevice',
      ('_q_mouse_event', 'QMouseEvent'): 'Qt3DInput.QMouseEvent',
      ('_q_mouse_handler', 'QMouseHandler'): 'Qt3DInput.QMouseHandler',
      ('_q_wheel_event', 'QWheelEvent'): 'Qt3DInput.QWheelEvent',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.Qt3DInput import QAbstractActionInput'. Python calls
    this for a name the package does not hold yet. A class is brought in with
    its file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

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
