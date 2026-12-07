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
      ('_qt3_d_input__input__abstract_action_input',
       'AbstractActionInput'):
          'Qt3DInput.Input.AbstractActionInput',
      ('_qt3_d_input__input__abstract_axis_input',
       'AbstractAxisInput'):
          'Qt3DInput.Input.AbstractAxisInput',
      ('_qt3_d_input__input__action', 'Action'): 'Qt3DInput.Input.Action',
      ('_qt3_d_input__input__action_input',
       'ActionInput'):
          'Qt3DInput.Input.ActionInput',
      ('_qt3_d_input__input__action_input_manager',
       'ActionInputManager'):
          'Qt3DInput.Input.ActionInputManager',
      ('_qt3_d_input__input__action_manager',
       'ActionManager'):
          'Qt3DInput.Input.ActionManager',
      ('_qt3_d_input__input__analog_axis_input',
       'AnalogAxisInput'):
          'Qt3DInput.Input.AnalogAxisInput',
      ('_qt3_d_input__input__analog_axis_input_manager',
       'AnalogAxisInputManager'):
          'Qt3DInput.Input.AnalogAxisInputManager',
      ('_qt3_d_input__input__assign_keyboard_focus_job',
       'AssignKeyboardFocusJob'):
          'Qt3DInput.Input.AssignKeyboardFocusJob',
      ('_qt3_d_input__input__axis', 'Axis'): 'Qt3DInput.Input.Axis',
      ('_qt3_d_input__input__axis_accumulator',
       'AxisAccumulator'):
          'Qt3DInput.Input.AxisAccumulator',
      ('_qt3_d_input__input__axis_accumulator_job',
       'AxisAccumulatorJob'):
          'Qt3DInput.Input.AxisAccumulatorJob',
      ('_qt3_d_input__input__axis_accumulator_manager',
       'AxisAccumulatorManager'):
          'Qt3DInput.Input.AxisAccumulatorManager',
      ('_qt3_d_input__input__axis_id_filter',
       'AxisIdFilter'):
          'Qt3DInput.Input.AxisIdFilter',
      ('_qt3_d_input__input__axis_id_setting',
       'AxisIdSetting'):
          'Qt3DInput.Input.AxisIdSetting',
      ('_qt3_d_input__input__axis_manager',
       'AxisManager'):
          'Qt3DInput.Input.AxisManager',
      ('_qt3_d_input__input__axis_setting',
       'AxisSetting'):
          'Qt3DInput.Input.AxisSetting',
      ('_qt3_d_input__input__axis_setting_manager',
       'AxisSettingManager'):
          'Qt3DInput.Input.AxisSettingManager',
      ('_qt3_d_input__input__backend_node',
       'BackendNode'):
          'Qt3DInput.Input.BackendNode',
      ('_qt3_d_input__input__button_axis_input',
       'ButtonAxisInput'):
          'Qt3DInput.Input.ButtonAxisInput',
      ('_qt3_d_input__input__button_axis_input_manager',
       'ButtonAxisInputManager'):
          'Qt3DInput.Input.ButtonAxisInputManager',
      ('_qt3_d_input__input__generic_device_backend_functor',
       'GenericDeviceBackendFunctor'):
          'Qt3DInput.Input.GenericDeviceBackendFunctor',
      ('_qt3_d_input__input__generic_device_backend_node',
       'GenericDeviceBackendNode'):
          'Qt3DInput.Input.GenericDeviceBackendNode',
      ('_qt3_d_input__input__generic_device_backend_node_manager',
       'GenericDeviceBackendNodeManager'):
          'Qt3DInput.Input.GenericDeviceBackendNodeManager',
      ('_qt3_d_input__input__input_chord',
       'InputChord'):
          'Qt3DInput.Input.InputChord',
      ('_qt3_d_input__input__input_chord_manager',
       'InputChordManager'):
          'Qt3DInput.Input.InputChordManager',
      ('_qt3_d_input__input__input_handler',
       'InputHandler'):
          'Qt3DInput.Input.InputHandler',
      ('_qt3_d_input__input__input_sequence',
       'InputSequence'):
          'Qt3DInput.Input.InputSequence',
      ('_qt3_d_input__input__input_sequence_manager',
       'InputSequenceManager'):
          'Qt3DInput.Input.InputSequenceManager',
      ('_qt3_d_input__input__input_settings',
       'InputSettings'):
          'Qt3DInput.Input.InputSettings',
      ('_qt3_d_input__input__input_settings_functor',
       'InputSettingsFunctor'):
          'Qt3DInput.Input.InputSettingsFunctor',
      ('_qt3_d_input__input__keyboard_device',
       'KeyboardDevice'):
          'Qt3DInput.Input.KeyboardDevice',
      ('_qt3_d_input__input__keyboard_device',
       'KeyboardDevice.KeyStates'):
          'Qt3DInput.Input.KeyboardDevice.KeyStates',
      ('_qt3_d_input__input__keyboard_device',
       'KeyboardDevice.KeyStates.Buttons'):
          'Qt3DInput.Input.KeyboardDevice.KeyStates.Buttons',
      ('_qt3_d_input__input__keyboard_device_functor',
       'KeyboardDeviceFunctor'):
          'Qt3DInput.Input.KeyboardDeviceFunctor',
      ('_qt3_d_input__input__keyboard_device_manager',
       'KeyboardDeviceManager'):
          'Qt3DInput.Input.KeyboardDeviceManager',
      ('_qt3_d_input__input__keyboard_handler',
       'KeyboardHandler'):
          'Qt3DInput.Input.KeyboardHandler',
      ('_qt3_d_input__input__keyboard_handler_functor',
       'KeyboardHandlerFunctor'):
          'Qt3DInput.Input.KeyboardHandlerFunctor',
      ('_qt3_d_input__input__keyboard_input_manager',
       'KeyboardInputManager'):
          'Qt3DInput.Input.KeyboardInputManager',
      ('_qt3_d_input__input__keyboard_mouse_generic_device_integration',
       'KeyboardMouseGenericDeviceIntegration'):
          'Qt3DInput.Input.KeyboardMouseGenericDeviceIntegration',
      ('_qt3_d_input__input__load_proxy_device_job',
       'LoadProxyDeviceJob'):
          'Qt3DInput.Input.LoadProxyDeviceJob',
      ('_qt3_d_input__input__logical_device',
       'LogicalDevice'):
          'Qt3DInput.Input.LogicalDevice',
      ('_qt3_d_input__input__logical_device_manager',
       'LogicalDeviceManager'):
          'Qt3DInput.Input.LogicalDeviceManager',
      ('_qt3_d_input__input__logical_device_node_functor',
       'LogicalDeviceNodeFunctor'):
          'Qt3DInput.Input.LogicalDeviceNodeFunctor',
      ('_qt3_d_input__input__mouse_device',
       'MouseDevice'):
          'Qt3DInput.Input.MouseDevice',
      ('_qt3_d_input__input__mouse_device',
       'MouseDevice.MouseState'):
          'Qt3DInput.Input.MouseDevice.MouseState',
      ('_qt3_d_input__input__mouse_device_functor',
       'MouseDeviceFunctor'):
          'Qt3DInput.Input.MouseDeviceFunctor',
      ('_qt3_d_input__input__mouse_device_manager',
       'MouseDeviceManager'):
          'Qt3DInput.Input.MouseDeviceManager',
      ('_qt3_d_input__input__mouse_handler',
       'MouseHandler'):
          'Qt3DInput.Input.MouseHandler',
      ('_qt3_d_input__input__mouse_handler_functor',
       'MouseHandlerFunctor'):
          'Qt3DInput.Input.MouseHandlerFunctor',
      ('_qt3_d_input__input__mouse_input_manager',
       'MouseInputManager'):
          'Qt3DInput.Input.MouseInputManager',
      ('_qt3_d_input__input__moving_average',
       'MovingAverage'):
          'Qt3DInput.Input.MovingAverage',
      ('_qt3_d_input__input__physical_device_proxy',
       'PhysicalDeviceProxy'):
          'Qt3DInput.Input.PhysicalDeviceProxy',
      ('_qt3_d_input__input__physical_device_proxy_manager',
       'PhysicalDeviceProxyManager'):
          'Qt3DInput.Input.PhysicalDeviceProxyManager',
      ('_qt3_d_input__input__physical_device_proxy_node_functor',
       'PhysicalDeviceProxyNodeFunctor'):
          'Qt3DInput.Input.PhysicalDeviceProxyNodeFunctor',
      ('_qt3_d_input__input__update_axis_action_job',
       'UpdateAxisActionJob'):
          'Qt3DInput.Input.UpdateAxisActionJob',
      ('_qt3_d_input__q_abstract_action_input',
       'QAbstractActionInput'):
          'Qt3DInput.QAbstractActionInput',
      ('_qt3_d_input__q_abstract_action_input_private',
       'QAbstractActionInputPrivate'):
          'Qt3DInput.QAbstractActionInputPrivate',
      ('_qt3_d_input__q_abstract_axis_input',
       'QAbstractAxisInput'):
          'Qt3DInput.QAbstractAxisInput',
      ('_qt3_d_input__q_abstract_axis_input_data',
       'QAbstractAxisInputData'):
          'Qt3DInput.QAbstractAxisInputData',
      ('_qt3_d_input__q_abstract_axis_input_private',
       'QAbstractAxisInputPrivate'):
          'Qt3DInput.QAbstractAxisInputPrivate',
      ('_qt3_d_input__q_abstract_physical_device',
       'QAbstractPhysicalDevice'):
          'Qt3DInput.QAbstractPhysicalDevice',
      ('_qt3_d_input__q_abstract_physical_device_backend_node',
       'QAbstractPhysicalDeviceBackendNode'):
          'Qt3DInput.QAbstractPhysicalDeviceBackendNode',
      ('_qt3_d_input__q_abstract_physical_device_backend_node_private',
       'QAbstractPhysicalDeviceBackendNodePrivate'):
          'Qt3DInput.QAbstractPhysicalDeviceBackendNodePrivate',
      ('_qt3_d_input__q_abstract_physical_device_private',
       'QAbstractPhysicalDevicePrivate'):
          'Qt3DInput.QAbstractPhysicalDevicePrivate',
      ('_qt3_d_input__q_abstract_physical_device_proxy',
       'QAbstractPhysicalDeviceProxy'):
          'Qt3DInput.QAbstractPhysicalDeviceProxy',
      ('_qt3_d_input__q_abstract_physical_device_proxy_data',
       'QAbstractPhysicalDeviceProxyData'):
          'Qt3DInput.QAbstractPhysicalDeviceProxyData',
      ('_qt3_d_input__q_abstract_physical_device_proxy_private',
       'QAbstractPhysicalDeviceProxyPrivate'):
          'Qt3DInput.QAbstractPhysicalDeviceProxyPrivate',
      ('_qt3_d_input__q_action', 'QAction'): 'Qt3DInput.QAction',
      ('_qt3_d_input__q_action_data',
       'QActionData'):
          'Qt3DInput.QActionData',
      ('_qt3_d_input__q_action_input',
       'QActionInput'):
          'Qt3DInput.QActionInput',
      ('_qt3_d_input__q_action_input_data',
       'QActionInputData'):
          'Qt3DInput.QActionInputData',
      ('_qt3_d_input__q_action_input_private',
       'QActionInputPrivate'):
          'Qt3DInput.QActionInputPrivate',
      ('_qt3_d_input__q_action_private',
       'QActionPrivate'):
          'Qt3DInput.QActionPrivate',
      ('_qt3_d_input__q_analog_axis_input',
       'QAnalogAxisInput'):
          'Qt3DInput.QAnalogAxisInput',
      ('_qt3_d_input__q_analog_axis_input_data',
       'QAnalogAxisInputData'):
          'Qt3DInput.QAnalogAxisInputData',
      ('_qt3_d_input__q_analog_axis_input_private',
       'QAnalogAxisInputPrivate'):
          'Qt3DInput.QAnalogAxisInputPrivate',
      ('_qt3_d_input__q_axis', 'QAxis'): 'Qt3DInput.QAxis',
      ('_qt3_d_input__q_axis_accumulator',
       'QAxisAccumulator'):
          'Qt3DInput.QAxisAccumulator',
      ('_qt3_d_input__q_axis_accumulator_data',
       'QAxisAccumulatorData'):
          'Qt3DInput.QAxisAccumulatorData',
      ('_qt3_d_input__q_axis_accumulator_private',
       'QAxisAccumulatorPrivate'):
          'Qt3DInput.QAxisAccumulatorPrivate',
      ('_qt3_d_input__q_axis_data', 'QAxisData'): 'Qt3DInput.QAxisData',
      ('_qt3_d_input__q_axis_private',
       'QAxisPrivate'):
          'Qt3DInput.QAxisPrivate',
      ('_qt3_d_input__q_axis_setting',
       'QAxisSetting'):
          'Qt3DInput.QAxisSetting',
      ('_qt3_d_input__q_axis_setting_data',
       'QAxisSettingData'):
          'Qt3DInput.QAxisSettingData',
      ('_qt3_d_input__q_axis_setting_private',
       'QAxisSettingPrivate'):
          'Qt3DInput.QAxisSettingPrivate',
      ('_qt3_d_input__q_button_axis_input',
       'QButtonAxisInput'):
          'Qt3DInput.QButtonAxisInput',
      ('_qt3_d_input__q_button_axis_input_data',
       'QButtonAxisInputData'):
          'Qt3DInput.QButtonAxisInputData',
      ('_qt3_d_input__q_button_axis_input_private',
       'QButtonAxisInputPrivate'):
          'Qt3DInput.QButtonAxisInputPrivate',
      ('_qt3_d_input__q_gamepad_input',
       'QGamepadInput'):
          'Qt3DInput.QGamepadInput',
      ('_qt3_d_input__q_generic_input_device',
       'QGenericInputDevice'):
          'Qt3DInput.QGenericInputDevice',
      ('_qt3_d_input__q_input_aspect',
       'QInputAspect'):
          'Qt3DInput.QInputAspect',
      ('_qt3_d_input__q_input_aspect_private',
       'QInputAspectPrivate'):
          'Qt3DInput.QInputAspectPrivate',
      ('_qt3_d_input__q_input_chord',
       'QInputChord'):
          'Qt3DInput.QInputChord',
      ('_qt3_d_input__q_input_chord_data',
       'QInputChordData'):
          'Qt3DInput.QInputChordData',
      ('_qt3_d_input__q_input_chord_private',
       'QInputChordPrivate'):
          'Qt3DInput.QInputChordPrivate',
      ('_qt3_d_input__q_input_device_integration',
       'QInputDeviceIntegration'):
          'Qt3DInput.QInputDeviceIntegration',
      ('_qt3_d_input__q_input_device_integration_factory',
       'QInputDeviceIntegrationFactory'):
          'Qt3DInput.QInputDeviceIntegrationFactory',
      ('_qt3_d_input__q_input_device_integration_private',
       'QInputDeviceIntegrationPrivate'):
          'Qt3DInput.QInputDeviceIntegrationPrivate',
      ('_qt3_d_input__q_input_device_plugin',
       'QInputDevicePlugin'):
          'Qt3DInput.QInputDevicePlugin',
      ('_qt3_d_input__q_input_sequence',
       'QInputSequence'):
          'Qt3DInput.QInputSequence',
      ('_qt3_d_input__q_input_sequence_data',
       'QInputSequenceData'):
          'Qt3DInput.QInputSequenceData',
      ('_qt3_d_input__q_input_sequence_private',
       'QInputSequencePrivate'):
          'Qt3DInput.QInputSequencePrivate',
      ('_qt3_d_input__q_input_settings',
       'QInputSettings'):
          'Qt3DInput.QInputSettings',
      ('_qt3_d_input__q_input_settings_data',
       'QInputSettingsData'):
          'Qt3DInput.QInputSettingsData',
      ('_qt3_d_input__q_input_settings_private',
       'QInputSettingsPrivate'):
          'Qt3DInput.QInputSettingsPrivate',
      ('_qt3_d_input__q_key_event', 'QKeyEvent'): 'Qt3DInput.QKeyEvent',
      ('_qt3_d_input__q_keyboard_device',
       'QKeyboardDevice'):
          'Qt3DInput.QKeyboardDevice',
      ('_qt3_d_input__q_keyboard_device_private',
       'QKeyboardDevicePrivate'):
          'Qt3DInput.QKeyboardDevicePrivate',
      ('_qt3_d_input__q_keyboard_handler',
       'QKeyboardHandler'):
          'Qt3DInput.QKeyboardHandler',
      ('_qt3_d_input__q_keyboard_handler_data',
       'QKeyboardHandlerData'):
          'Qt3DInput.QKeyboardHandlerData',
      ('_qt3_d_input__q_keyboard_handler_private',
       'QKeyboardHandlerPrivate'):
          'Qt3DInput.QKeyboardHandlerPrivate',
      ('_qt3_d_input__q_logical_device',
       'QLogicalDevice'):
          'Qt3DInput.QLogicalDevice',
      ('_qt3_d_input__q_logical_device_data',
       'QLogicalDeviceData'):
          'Qt3DInput.QLogicalDeviceData',
      ('_qt3_d_input__q_logical_device_private',
       'QLogicalDevicePrivate'):
          'Qt3DInput.QLogicalDevicePrivate',
      ('_qt3_d_input__q_mouse_device',
       'QMouseDevice'):
          'Qt3DInput.QMouseDevice',
      ('_qt3_d_input__q_mouse_device_data',
       'QMouseDeviceData'):
          'Qt3DInput.QMouseDeviceData',
      ('_qt3_d_input__q_mouse_device_private',
       'QMouseDevicePrivate'):
          'Qt3DInput.QMouseDevicePrivate',
      ('_qt3_d_input__q_mouse_event',
       'QMouseEvent'):
          'Qt3DInput.QMouseEvent',
      ('_qt3_d_input__q_mouse_handler',
       'QMouseHandler'):
          'Qt3DInput.QMouseHandler',
      ('_qt3_d_input__q_mouse_handler_data',
       'QMouseHandlerData'):
          'Qt3DInput.QMouseHandlerData',
      ('_qt3_d_input__q_mouse_handler_private',
       'QMouseHandlerPrivate'):
          'Qt3DInput.QMouseHandlerPrivate',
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
