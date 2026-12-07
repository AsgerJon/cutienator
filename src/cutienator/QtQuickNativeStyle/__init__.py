"""
The 'cutienator.QtQuickNativeStyle' package provides the cute classes of
the part of Qt named QtQuickNativeStyle, under the name PySide6 has for
it.

  from cutienator.QtQuickNativeStyle import QQuickFocusFrameDescription, StyleItemGeometry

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
    'QQuickFocusFrameDescription',
    'StyleItemGeometry',
    'QQuickStyleConstants',
    'QQuickStyleMargins',
    'QQuickFocusFrame',
    'QQuickMacFocusFrame',
    'QQuickWindowsFocusFrame',
    'QQuickStyleItem',
    'QQuickStyleItemButton',
    'QQuickStyleItemCheckBox',
    'QQuickStyleItemComboBox',
    'QQuickStyleItemDial',
    'QQuickStyleItemDoubleSpinBox',
    'QQuickStyleItemFrame',
    'QQuickStyleItemGroupBox',
    'QQuickStyleItemProgressBar',
    'QQuickStyleItemRadioButton',
    'QQuickStyleItemScrollBar',
    'QQuickStyleItemScrollViewCorner',
    'QQuickStyleItemSearchField',
    'QQuickStyleItemSlider',
    'QQuickStyleItemSpinBox',
    'QQuickStyleItemTextField',
    'QQuickStyleItemTreeIndicator',
    'QQuickStyleItemCheckDelegate',
    'QQuickStyleItemDelayButton',
    'QQuickStyleItemRadioDelegate',
    'QQC2',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_quick_focus_frame_description import QQuickFocusFrameDescription
  from ._style_item_geometry import StyleItemGeometry
  from ._q_quick_style_constants import QQuickStyleConstants
  from ._q_quick_style_margins import QQuickStyleMargins
  from ._q_quick_focus_frame import QQuickFocusFrame
  from ._q_quick_mac_focus_frame import QQuickMacFocusFrame
  from ._q_quick_windows_focus_frame import QQuickWindowsFocusFrame
  from ._q_quick_style_item import QQuickStyleItem
  from ._q_quick_style_item_button import QQuickStyleItemButton
  from ._q_quick_style_item_check_box import QQuickStyleItemCheckBox
  from ._q_quick_style_item_combo_box import QQuickStyleItemComboBox
  from ._q_quick_style_item_dial import QQuickStyleItemDial
  from ._q_quick_style_item_double_spin_box import QQuickStyleItemDoubleSpinBox
  from ._q_quick_style_item_frame import QQuickStyleItemFrame
  from ._q_quick_style_item_group_box import QQuickStyleItemGroupBox
  from ._q_quick_style_item_progress_bar import QQuickStyleItemProgressBar
  from ._q_quick_style_item_radio_button import QQuickStyleItemRadioButton
  from ._q_quick_style_item_scroll_bar import QQuickStyleItemScrollBar
  from ._q_quick_style_item_scroll_view_corner import QQuickStyleItemScrollViewCorner
  from ._q_quick_style_item_search_field import QQuickStyleItemSearchField
  from ._q_quick_style_item_slider import QQuickStyleItemSlider
  from ._q_quick_style_item_spin_box import QQuickStyleItemSpinBox
  from ._q_quick_style_item_text_field import QQuickStyleItemTextField
  from ._q_quick_style_item_tree_indicator import QQuickStyleItemTreeIndicator
  from ._q_quick_style_item_check_delegate import QQuickStyleItemCheckDelegate
  from ._q_quick_style_item_delay_button import QQuickStyleItemDelayButton
  from ._q_quick_style_item_radio_delegate import QQuickStyleItemRadioDelegate
  from . import QQC2
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QQuickFocusFrameDescription': '_q_quick_focus_frame_description',
      'StyleItemGeometry': '_style_item_geometry',
      'QQuickStyleConstants': '_q_quick_style_constants',
      'QQuickStyleMargins': '_q_quick_style_margins',
      'QQuickFocusFrame': '_q_quick_focus_frame',
      'QQuickMacFocusFrame': '_q_quick_mac_focus_frame',
      'QQuickWindowsFocusFrame': '_q_quick_windows_focus_frame',
      'QQuickStyleItem': '_q_quick_style_item',
      'QQuickStyleItemButton': '_q_quick_style_item_button',
      'QQuickStyleItemCheckBox': '_q_quick_style_item_check_box',
      'QQuickStyleItemComboBox': '_q_quick_style_item_combo_box',
      'QQuickStyleItemDial': '_q_quick_style_item_dial',
      'QQuickStyleItemDoubleSpinBox': '_q_quick_style_item_double_spin_box',
      'QQuickStyleItemFrame': '_q_quick_style_item_frame',
      'QQuickStyleItemGroupBox': '_q_quick_style_item_group_box',
      'QQuickStyleItemProgressBar': '_q_quick_style_item_progress_bar',
      'QQuickStyleItemRadioButton': '_q_quick_style_item_radio_button',
      'QQuickStyleItemScrollBar': '_q_quick_style_item_scroll_bar',
      'QQuickStyleItemScrollViewCorner': '_q_quick_style_item_scroll_view_corner',
      'QQuickStyleItemSearchField': '_q_quick_style_item_search_field',
      'QQuickStyleItemSlider': '_q_quick_style_item_slider',
      'QQuickStyleItemSpinBox': '_q_quick_style_item_spin_box',
      'QQuickStyleItemTextField': '_q_quick_style_item_text_field',
      'QQuickStyleItemTreeIndicator': '_q_quick_style_item_tree_indicator',
      'QQuickStyleItemCheckDelegate': '_q_quick_style_item_check_delegate',
      'QQuickStyleItemDelayButton': '_q_quick_style_item_delay_button',
      'QQuickStyleItemRadioDelegate': '_q_quick_style_item_radio_delegate',
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('QQC2',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_q_c2__q_common_style', 'QCommonStyle'): 'QQC2.QCommonStyle',
      ('_q_q_c2__q_common_style_private',
       'QCommonStylePrivate'):
          'QQC2.QCommonStylePrivate',
      ('_q_q_c2__q_mac_style', 'QMacStyle'): 'QQC2.QMacStyle',
      ('_q_q_c2__q_style', 'QStyle'): 'QQC2.QStyle',
      ('_q_q_c2__q_style_hint_return',
       'QStyleHintReturn'):
          'QQC2.QStyleHintReturn',
      ('_q_q_c2__q_style_hint_return_mask',
       'QStyleHintReturnMask'):
          'QQC2.QStyleHintReturnMask',
      ('_q_q_c2__q_style_hint_return_variant',
       'QStyleHintReturnVariant'):
          'QQC2.QStyleHintReturnVariant',
      ('_q_q_c2__q_style_option', 'QStyleOption'): 'QQC2.QStyleOption',
      ('_q_q_c2__q_style_option_button',
       'QStyleOptionButton'):
          'QQC2.QStyleOptionButton',
      ('_q_q_c2__q_style_option_combo_box',
       'QStyleOptionComboBox'):
          'QQC2.QStyleOptionComboBox',
      ('_q_q_c2__q_style_option_complex',
       'QStyleOptionComplex'):
          'QQC2.QStyleOptionComplex',
      ('_q_q_c2__q_style_option_dock_widget',
       'QStyleOptionDockWidget'):
          'QQC2.QStyleOptionDockWidget',
      ('_q_q_c2__q_style_option_focus_rect',
       'QStyleOptionFocusRect'):
          'QQC2.QStyleOptionFocusRect',
      ('_q_q_c2__q_style_option_frame',
       'QStyleOptionFrame'):
          'QQC2.QStyleOptionFrame',
      ('_q_q_c2__q_style_option_graphics_item',
       'QStyleOptionGraphicsItem'):
          'QQC2.QStyleOptionGraphicsItem',
      ('_q_q_c2__q_style_option_group_box',
       'QStyleOptionGroupBox'):
          'QQC2.QStyleOptionGroupBox',
      ('_q_q_c2__q_style_option_header',
       'QStyleOptionHeader'):
          'QQC2.QStyleOptionHeader',
      ('_q_q_c2__q_style_option_menu_item',
       'QStyleOptionMenuItem'):
          'QQC2.QStyleOptionMenuItem',
      ('_q_q_c2__q_style_option_progress_bar',
       'QStyleOptionProgressBar'):
          'QQC2.QStyleOptionProgressBar',
      ('_q_q_c2__q_style_option_rubber_band',
       'QStyleOptionRubberBand'):
          'QQC2.QStyleOptionRubberBand',
      ('_q_q_c2__q_style_option_search_field',
       'QStyleOptionSearchField'):
          'QQC2.QStyleOptionSearchField',
      ('_q_q_c2__q_style_option_size_grip',
       'QStyleOptionSizeGrip'):
          'QQC2.QStyleOptionSizeGrip',
      ('_q_q_c2__q_style_option_slider',
       'QStyleOptionSlider'):
          'QQC2.QStyleOptionSlider',
      ('_q_q_c2__q_style_option_spin_box',
       'QStyleOptionSpinBox'):
          'QQC2.QStyleOptionSpinBox',
      ('_q_q_c2__q_style_option_tab',
       'QStyleOptionTab'):
          'QQC2.QStyleOptionTab',
      ('_q_q_c2__q_style_option_tab_bar_base',
       'QStyleOptionTabBarBase'):
          'QQC2.QStyleOptionTabBarBase',
      ('_q_q_c2__q_style_option_tab_v4',
       'QStyleOptionTabV4'):
          'QQC2.QStyleOptionTabV4',
      ('_q_q_c2__q_style_option_tab_widget_frame',
       'QStyleOptionTabWidgetFrame'):
          'QQC2.QStyleOptionTabWidgetFrame',
      ('_q_q_c2__q_style_option_title_bar',
       'QStyleOptionTitleBar'):
          'QQC2.QStyleOptionTitleBar',
      ('_q_q_c2__q_style_option_tool_bar',
       'QStyleOptionToolBar'):
          'QQC2.QStyleOptionToolBar',
      ('_q_q_c2__q_style_option_tool_box',
       'QStyleOptionToolBox'):
          'QQC2.QStyleOptionToolBox',
      ('_q_q_c2__q_style_option_tool_button',
       'QStyleOptionToolButton'):
          'QQC2.QStyleOptionToolButton',
      ('_q_q_c2__q_style_option_view_item',
       'QStyleOptionViewItem'):
          'QQC2.QStyleOptionViewItem',
      ('_q_q_c2__q_style_private', 'QStylePrivate'): 'QQC2.QStylePrivate',
      ('_q_q_c2__q_tile_rules', 'QTileRules'): 'QQC2.QTileRules',
      ('_q_q_c2__q_windows_style', 'QWindowsStyle'): 'QQC2.QWindowsStyle',
      ('_q_q_c2__q_windows_style_private',
       'QWindowsStylePrivate'):
          'QQC2.QWindowsStylePrivate',
      ('_q_q_c2__q_windows_x_p_style',
       'QWindowsXPStyle'):
          'QQC2.QWindowsXPStyle',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtQuickNativeStyle import QQuickStyleItemRadioDelegate'. Python calls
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
