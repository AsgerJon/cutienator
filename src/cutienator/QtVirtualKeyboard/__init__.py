"""
The 'cutienator.QtVirtualKeyboard' package provides the cute classes of
the part of Qt named QtVirtualKeyboard, under the name PySide6 has for
it.

  from cutienator.QtVirtualKeyboard import QVirtualKeyboardAbstractInputMethodPrivate, QVirtualKeyboardDictionary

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
    'QVirtualKeyboardAbstractInputMethodPrivate',
    'QVirtualKeyboardDictionary',
    'QVirtualKeyboardDictionaryManager',
    'QVirtualKeyboardObserver',
    'QVirtualKeyboardTrace',
    'QVirtualKeyboardInputContext',
    'QVirtualKeyboardAbstractInputMethod',
    'QVirtualKeyboardInputEngine',
    'QVirtualKeyboardSelectionListModel',
    'QVirtualKeyboardInputContextPrivate',
    'QVirtualKeyboardScopedState',
    'QVirtualKeyboardFeatures',
    'QtVirtualKeyboard',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_virtual_keyboard_abstract_input_method_private import QVirtualKeyboardAbstractInputMethodPrivate
  from ._q_virtual_keyboard_dictionary import QVirtualKeyboardDictionary
  from ._q_virtual_keyboard_dictionary_manager import QVirtualKeyboardDictionaryManager
  from ._q_virtual_keyboard_observer import QVirtualKeyboardObserver
  from ._q_virtual_keyboard_trace import QVirtualKeyboardTrace
  from ._q_virtual_keyboard_input_context import QVirtualKeyboardInputContext
  from ._q_virtual_keyboard_abstract_input_method import QVirtualKeyboardAbstractInputMethod
  from ._q_virtual_keyboard_input_engine import QVirtualKeyboardInputEngine
  from ._q_virtual_keyboard_selection_list_model import QVirtualKeyboardSelectionListModel
  from ._q_virtual_keyboard_input_context_private import QVirtualKeyboardInputContextPrivate
  from ._q_virtual_keyboard_scoped_state import QVirtualKeyboardScopedState
  from . import QVirtualKeyboardFeatures
  from . import QtVirtualKeyboard
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QVirtualKeyboardAbstractInputMethodPrivate': '_q_virtual_keyboard_abstract_input_method_private',
      'QVirtualKeyboardDictionary': '_q_virtual_keyboard_dictionary',
      'QVirtualKeyboardDictionaryManager': '_q_virtual_keyboard_dictionary_manager',
      'QVirtualKeyboardObserver': '_q_virtual_keyboard_observer',
      'QVirtualKeyboardTrace': '_q_virtual_keyboard_trace',
      'QVirtualKeyboardInputContext': '_q_virtual_keyboard_input_context',
      'QVirtualKeyboardAbstractInputMethod': '_q_virtual_keyboard_abstract_input_method',
      'QVirtualKeyboardInputEngine': '_q_virtual_keyboard_input_engine',
      'QVirtualKeyboardSelectionListModel': '_q_virtual_keyboard_selection_list_model',
      'QVirtualKeyboardInputContextPrivate': '_q_virtual_keyboard_input_context_private',
      'QVirtualKeyboardScopedState': '_q_virtual_keyboard_scoped_state',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QVirtualKeyboardFeatures', 'QtVirtualKeyboard',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt_virtual_keyboard__abstract_input_panel',
       'AbstractInputPanel'):
          'QtVirtualKeyboard.AbstractInputPanel',
      ('_qt_virtual_keyboard__app_input_panel',
       'AppInputPanel'):
          'QtVirtualKeyboard.AppInputPanel',
      ('_qt_virtual_keyboard__app_input_panel_private',
       'AppInputPanelPrivate'):
          'QtVirtualKeyboard.AppInputPanelPrivate',
      ('_qt_virtual_keyboard__desktop_input_panel',
       'DesktopInputPanel'):
          'QtVirtualKeyboard.DesktopInputPanel',
      ('_qt_virtual_keyboard__desktop_input_selection_control',
       'DesktopInputSelectionControl'):
          'QtVirtualKeyboard.DesktopInputSelectionControl',
      ('_qt_virtual_keyboard__enter_key_action',
       'EnterKeyAction'):
          'QtVirtualKeyboard.EnterKeyAction',
      ('_qt_virtual_keyboard__enter_key_action_attached_type',
       'EnterKeyActionAttachedType'):
          'QtVirtualKeyboard.EnterKeyActionAttachedType',
      ('_qt_virtual_keyboard__fallback_input_method',
       'FallbackInputMethod'):
          'QtVirtualKeyboard.FallbackInputMethod',
      ('_qt_virtual_keyboard__gesture_recognizer',
       'GestureRecognizer'):
          'QtVirtualKeyboard.GestureRecognizer',
      ('_qt_virtual_keyboard__handwriting_gesture_recognizer',
       'HandwritingGestureRecognizer'):
          'QtVirtualKeyboard.HandwritingGestureRecognizer',
      ('_qt_virtual_keyboard__input_method',
       'InputMethod'):
          'QtVirtualKeyboard.InputMethod',
      ('_qt_virtual_keyboard__input_method_private',
       'InputMethodPrivate'):
          'QtVirtualKeyboard.InputMethodPrivate',
      ('_qt_virtual_keyboard__input_selection_handle',
       'InputSelectionHandle'):
          'QtVirtualKeyboard.InputSelectionHandle',
      ('_qt_virtual_keyboard__input_view',
       'InputView'):
          'QtVirtualKeyboard.InputView',
      ('_qt_virtual_keyboard__plain_input_method',
       'PlainInputMethod'):
          'QtVirtualKeyboard.PlainInputMethod',
      ('_qt_virtual_keyboard__platform_input_context',
       'PlatformInputContext'):
          'QtVirtualKeyboard.PlatformInputContext',
      ('_qt_virtual_keyboard__recursive_method_guard',
       'RecursiveMethodGuard'):
          'QtVirtualKeyboard.RecursiveMethodGuard',
      ('_qt_virtual_keyboard__settings',
       'Settings'):
          'QtVirtualKeyboard.Settings',
      ('_qt_virtual_keyboard__shadow_input_context',
       'ShadowInputContext'):
          'QtVirtualKeyboard.ShadowInputContext',
      ('_qt_virtual_keyboard__shift_handler',
       'ShiftHandler'):
          'QtVirtualKeyboard.ShiftHandler',
      ('_qt_virtual_keyboard__unipen_trace',
       'UnipenTrace'):
          'QtVirtualKeyboard.UnipenTrace',
      ('_qt_virtual_keyboard__virtual_keyboard',
       'VirtualKeyboard'):
          'QtVirtualKeyboard.VirtualKeyboard',
      ('_qt_virtual_keyboard__virtual_keyboard_attached_type',
       'VirtualKeyboardAttachedType'):
          'QtVirtualKeyboard.VirtualKeyboardAttachedType',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtVirtualKeyboard import QVirtualKeyboardScopedState'. Python calls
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
