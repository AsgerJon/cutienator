"""
The 'cutienator.QtDesigner' package provides the cute classes of the
part of Qt named QtDesigner, under the name PySide6 has for it.

  from cutienator.QtDesigner import QDesignerDnDItemInterface

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  The Dom classes of 'ui4_p.h', and QResourceBuilder and QTextBuilder,
#  written into it by hand on 2026-12-21, and 'qt_extension' and 'Q_TYPEID',
#  written into it by hand on 2026-12-26, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QDesignerDnDItemInterface',
    'QDesignerTaskMenuExtension',
    'QDesignerMemberSheetExtension',
    'QDesignerPromotionInterface',
    'QAbstractExtensionFactory',
    'QDesignerDynamicPropertySheetExtension',
    'QDesignerMetaDataBaseInterface',
    'QDesignerPropertySheetExtension',
    'QDesignerSettingsInterface',
    'QAbstractExtensionManager',
    'QExtensionManager',
    'QExtensionFactory',
    'QDesignerWidgetDataBaseItemInterface',
    'QDesignerWidgetDataBaseInterface',
    'QDesignerExtraInfoExtension',
    'QDesignerContainerExtension',
    'QDesignerFormWindowCursorInterface',
    'QDesignerFormWindowToolInterface',
    'QDesignerLayoutDecorationExtension',
    'QDesignerMetaDataBaseItemInterface',
    'QDesignerOptionsPageInterface',
    'QDesignerPropertyEditorInterface',
    'QDesignerResourceBrowserInterface',
    'QDesignerWidgetBoxInterface',
    'QDesignerWidgetFactoryInterface',
    'QDesignerFormWindowInterface',
    'QDesignerActionEditorInterface',
    'QDesignerFormWindowManagerInterface',
    'QDesignerObjectInspectorInterface',
    'QDesignerFormEditorInterface',
    'QDesignerIntegrationInterface',
    'QDesignerFormEditorPluginInterface',
    'QDesignerIntegration',
    'QDesignerLanguageExtension',
    'QDesignerNewFormWidgetInterface',
    'QAbstractFormBuilder',
    'QFormBuilder',
    'QResourceBuilder',
    'QTextBuilder',
    'qt_extension',
    'Q_TYPEID',
    'DomAction',
    'DomActionGroup',
    'DomActionRef',
    'DomBrush',
    'DomButtonGroup',
    'DomButtonGroups',
    'DomChar',
    'DomColor',
    'DomColorGroup',
    'DomColorRole',
    'DomColumn',
    'DomConnection',
    'DomConnectionHint',
    'DomConnectionHints',
    'DomConnections',
    'DomCustomWidget',
    'DomCustomWidgets',
    'DomDate',
    'DomDateTime',
    'DomDesignerData',
    'DomFont',
    'DomGradient',
    'DomGradientStop',
    'DomHeader',
    'DomInclude',
    'DomIncludes',
    'DomItem',
    'DomLayout',
    'DomLayoutDefault',
    'DomLayoutFunction',
    'DomLayoutItem',
    'DomLocale',
    'DomPalette',
    'DomPoint',
    'DomPointF',
    'DomProperty',
    'DomPropertySpecifications',
    'DomPropertyToolTip',
    'DomRect',
    'DomRectF',
    'DomResource',
    'DomResourceIcon',
    'DomResourcePixmap',
    'DomResources',
    'DomRow',
    'DomSize',
    'DomSizeF',
    'DomSizePolicy',
    'DomSlots',
    'DomSpacer',
    'DomString',
    'DomStringList',
    'DomStringPropertySpecification',
    'DomTabStops',
    'DomTime',
    'DomUI',
    'DomUrl',
    'DomWidget',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_designer_dn_d_item_interface import QDesignerDnDItemInterface
  from ._q_designer_task_menu_extension import QDesignerTaskMenuExtension
  from ._q_designer_member_sheet_extension import (
      QDesignerMemberSheetExtension)
  from ._q_designer_promotion_interface import QDesignerPromotionInterface
  from ._q_abstract_extension_factory import QAbstractExtensionFactory
  from ._q_designer_dynamic_property_sheet_extension import (
      QDesignerDynamicPropertySheetExtension)
  from ._q_designer_meta_data_base_interface import (
      QDesignerMetaDataBaseInterface)
  from ._q_designer_property_sheet_extension import (
      QDesignerPropertySheetExtension)
  from ._q_designer_settings_interface import QDesignerSettingsInterface
  from ._q_abstract_extension_manager import QAbstractExtensionManager
  from ._q_extension_manager import QExtensionManager
  from ._q_extension_factory import QExtensionFactory
  from ._q_designer_widget_data_base_item_interface import (
      QDesignerWidgetDataBaseItemInterface)
  from ._q_designer_widget_data_base_interface import (
      QDesignerWidgetDataBaseInterface)
  from ._q_designer_extra_info_extension import QDesignerExtraInfoExtension
  from ._q_designer_container_extension import QDesignerContainerExtension
  from ._q_designer_form_window_cursor_interface import (
      QDesignerFormWindowCursorInterface)
  from ._q_designer_form_window_tool_interface import (
      QDesignerFormWindowToolInterface)
  from ._q_designer_layout_decoration_extension import (
      QDesignerLayoutDecorationExtension)
  from ._q_designer_meta_data_base_item_interface import (
      QDesignerMetaDataBaseItemInterface)
  from ._q_designer_options_page_interface import (
      QDesignerOptionsPageInterface)
  from ._q_designer_property_editor_interface import (
      QDesignerPropertyEditorInterface)
  from ._q_designer_resource_browser_interface import (
      QDesignerResourceBrowserInterface)
  from ._q_designer_widget_box_interface import QDesignerWidgetBoxInterface
  from ._q_designer_widget_factory_interface import (
      QDesignerWidgetFactoryInterface)
  from ._q_designer_form_window_interface import QDesignerFormWindowInterface
  from ._q_designer_action_editor_interface import (
      QDesignerActionEditorInterface)
  from ._q_designer_form_window_manager_interface import (
      QDesignerFormWindowManagerInterface)
  from ._q_designer_object_inspector_interface import (
      QDesignerObjectInspectorInterface)
  from ._q_designer_form_editor_interface import QDesignerFormEditorInterface
  from ._q_designer_integration_interface import (
      QDesignerIntegrationInterface)
  from ._q_designer_form_editor_plugin_interface import (
      QDesignerFormEditorPluginInterface)
  from ._q_designer_integration import QDesignerIntegration
  from ._q_designer_language_extension import QDesignerLanguageExtension
  from ._q_designer_new_form_widget_interface import (
      QDesignerNewFormWidgetInterface)
  from ._q_abstract_form_builder import QAbstractFormBuilder
  from ._q_form_builder import QFormBuilder
  from ._q_resource_builder import QResourceBuilder
  from ._q_text_builder import QTextBuilder
  from ._qt_extension import qt_extension
  from ._q_typeid import Q_TYPEID
  from ._dom_action import DomAction
  from ._dom_action_group import DomActionGroup
  from ._dom_action_ref import DomActionRef
  from ._dom_brush import DomBrush
  from ._dom_button_group import DomButtonGroup
  from ._dom_button_groups import DomButtonGroups
  from ._dom_char import DomChar
  from ._dom_color import DomColor
  from ._dom_color_group import DomColorGroup
  from ._dom_color_role import DomColorRole
  from ._dom_column import DomColumn
  from ._dom_connection import DomConnection
  from ._dom_connection_hint import DomConnectionHint
  from ._dom_connection_hints import DomConnectionHints
  from ._dom_connections import DomConnections
  from ._dom_custom_widget import DomCustomWidget
  from ._dom_custom_widgets import DomCustomWidgets
  from ._dom_date import DomDate
  from ._dom_date_time import DomDateTime
  from ._dom_designer_data import DomDesignerData
  from ._dom_font import DomFont
  from ._dom_gradient import DomGradient
  from ._dom_gradient_stop import DomGradientStop
  from ._dom_header import DomHeader
  from ._dom_include import DomInclude
  from ._dom_includes import DomIncludes
  from ._dom_item import DomItem
  from ._dom_layout import DomLayout
  from ._dom_layout_default import DomLayoutDefault
  from ._dom_layout_function import DomLayoutFunction
  from ._dom_layout_item import DomLayoutItem
  from ._dom_locale import DomLocale
  from ._dom_palette import DomPalette
  from ._dom_point import DomPoint
  from ._dom_point_f import DomPointF
  from ._dom_property import DomProperty
  from ._dom_property_specifications import DomPropertySpecifications
  from ._dom_property_tool_tip import DomPropertyToolTip
  from ._dom_rect import DomRect
  from ._dom_rect_f import DomRectF
  from ._dom_resource import DomResource
  from ._dom_resource_icon import DomResourceIcon
  from ._dom_resource_pixmap import DomResourcePixmap
  from ._dom_resources import DomResources
  from ._dom_row import DomRow
  from ._dom_size import DomSize
  from ._dom_size_f import DomSizeF
  from ._dom_size_policy import DomSizePolicy
  from ._dom_slots import DomSlots
  from ._dom_spacer import DomSpacer
  from ._dom_string import DomString
  from ._dom_string_list import DomStringList
  from ._dom_string_property_specification import (
      DomStringPropertySpecification)
  from ._dom_tab_stops import DomTabStops
  from ._dom_time import DomTime
  from ._dom_u_i import DomUI
  from ._dom_url import DomUrl
  from ._dom_widget import DomWidget
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QDesignerDnDItemInterface': '_q_designer_dn_d_item_interface',
      'QDesignerTaskMenuExtension': '_q_designer_task_menu_extension',
      'QDesignerMemberSheetExtension': '_q_designer_member_sheet_extension',
      'QDesignerPromotionInterface': '_q_designer_promotion_interface',
      'QAbstractExtensionFactory': '_q_abstract_extension_factory',
      'QDesignerDynamicPropertySheetExtension':
          '_q_designer_dynamic_property_sheet_extension',
      'QDesignerMetaDataBaseInterface':
          '_q_designer_meta_data_base_interface',
      'QDesignerPropertySheetExtension':
          '_q_designer_property_sheet_extension',
      'QDesignerSettingsInterface': '_q_designer_settings_interface',
      'QAbstractExtensionManager': '_q_abstract_extension_manager',
      'QExtensionManager': '_q_extension_manager',
      'QExtensionFactory': '_q_extension_factory',
      'QDesignerWidgetDataBaseItemInterface':
          '_q_designer_widget_data_base_item_interface',
      'QDesignerWidgetDataBaseInterface':
          '_q_designer_widget_data_base_interface',
      'QDesignerExtraInfoExtension': '_q_designer_extra_info_extension',
      'QDesignerContainerExtension': '_q_designer_container_extension',
      'QDesignerFormWindowCursorInterface':
          '_q_designer_form_window_cursor_interface',
      'QDesignerFormWindowToolInterface':
          '_q_designer_form_window_tool_interface',
      'QDesignerLayoutDecorationExtension':
          '_q_designer_layout_decoration_extension',
      'QDesignerMetaDataBaseItemInterface':
          '_q_designer_meta_data_base_item_interface',
      'QDesignerOptionsPageInterface': '_q_designer_options_page_interface',
      'QDesignerPropertyEditorInterface':
          '_q_designer_property_editor_interface',
      'QDesignerResourceBrowserInterface':
          '_q_designer_resource_browser_interface',
      'QDesignerWidgetBoxInterface': '_q_designer_widget_box_interface',
      'QDesignerWidgetFactoryInterface':
          '_q_designer_widget_factory_interface',
      'QDesignerFormWindowInterface': '_q_designer_form_window_interface',
      'QDesignerActionEditorInterface':
          '_q_designer_action_editor_interface',
      'QDesignerFormWindowManagerInterface':
          '_q_designer_form_window_manager_interface',
      'QDesignerObjectInspectorInterface':
          '_q_designer_object_inspector_interface',
      'QDesignerFormEditorInterface': '_q_designer_form_editor_interface',
      'QDesignerIntegrationInterface': '_q_designer_integration_interface',
      'QDesignerFormEditorPluginInterface':
          '_q_designer_form_editor_plugin_interface',
      'QDesignerIntegration': '_q_designer_integration',
      'QDesignerLanguageExtension': '_q_designer_language_extension',
      'QDesignerNewFormWidgetInterface':
          '_q_designer_new_form_widget_interface',
      'QAbstractFormBuilder': '_q_abstract_form_builder',
      'QFormBuilder': '_q_form_builder',
      'QResourceBuilder': '_q_resource_builder',
      'QTextBuilder': '_q_text_builder',
      'qt_extension': '_qt_extension',
      'Q_TYPEID': '_q_typeid',
      'DomAction': '_dom_action',
      'DomActionGroup': '_dom_action_group',
      'DomActionRef': '_dom_action_ref',
      'DomBrush': '_dom_brush',
      'DomButtonGroup': '_dom_button_group',
      'DomButtonGroups': '_dom_button_groups',
      'DomChar': '_dom_char',
      'DomColor': '_dom_color',
      'DomColorGroup': '_dom_color_group',
      'DomColorRole': '_dom_color_role',
      'DomColumn': '_dom_column',
      'DomConnection': '_dom_connection',
      'DomConnectionHint': '_dom_connection_hint',
      'DomConnectionHints': '_dom_connection_hints',
      'DomConnections': '_dom_connections',
      'DomCustomWidget': '_dom_custom_widget',
      'DomCustomWidgets': '_dom_custom_widgets',
      'DomDate': '_dom_date',
      'DomDateTime': '_dom_date_time',
      'DomDesignerData': '_dom_designer_data',
      'DomFont': '_dom_font',
      'DomGradient': '_dom_gradient',
      'DomGradientStop': '_dom_gradient_stop',
      'DomHeader': '_dom_header',
      'DomInclude': '_dom_include',
      'DomIncludes': '_dom_includes',
      'DomItem': '_dom_item',
      'DomLayout': '_dom_layout',
      'DomLayoutDefault': '_dom_layout_default',
      'DomLayoutFunction': '_dom_layout_function',
      'DomLayoutItem': '_dom_layout_item',
      'DomLocale': '_dom_locale',
      'DomPalette': '_dom_palette',
      'DomPoint': '_dom_point',
      'DomPointF': '_dom_point_f',
      'DomProperty': '_dom_property',
      'DomPropertySpecifications': '_dom_property_specifications',
      'DomPropertyToolTip': '_dom_property_tool_tip',
      'DomRect': '_dom_rect',
      'DomRectF': '_dom_rect_f',
      'DomResource': '_dom_resource',
      'DomResourceIcon': '_dom_resource_icon',
      'DomResourcePixmap': '_dom_resource_pixmap',
      'DomResources': '_dom_resources',
      'DomRow': '_dom_row',
      'DomSize': '_dom_size',
      'DomSizeF': '_dom_size_f',
      'DomSizePolicy': '_dom_size_policy',
      'DomSlots': '_dom_slots',
      'DomSpacer': '_dom_spacer',
      'DomString': '_dom_string',
      'DomStringList': '_dom_string_list',
      'DomStringPropertySpecification': '_dom_string_property_specification',
      'DomTabStops': '_dom_tab_stops',
      'DomTime': '_dom_time',
      'DomUI': '_dom_u_i',
      'DomUrl': '_dom_url',
      'DomWidget': '_dom_widget',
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
      ('_q_designer_promotion_interface',
       'QDesignerPromotionInterface.PromotedClass'):
          'QDesignerPromotionInterface.PromotedClass',
      ('_q_designer_widget_box_interface',
       'QDesignerWidgetBoxInterface.Category'):
          'QDesignerWidgetBoxInterface.Category',
      ('_q_designer_widget_box_interface',
       'QDesignerWidgetBoxInterface.Widget'):
          'QDesignerWidgetBoxInterface.Widget',
      ('_dom_brush', 'DomBrush.Kind'):
          'DomBrush.Kind',
      ('_dom_layout_item', 'DomLayoutItem.Kind'):
          'DomLayoutItem.Kind',
      ('_dom_property', 'DomProperty.Kind'):
          'DomProperty.Kind',
      ('_q_resource_builder', 'QResourceBuilder.IconStateFlags'):
          'QResourceBuilder.IconStateFlags',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtDesigner import QDesignerDnDItemInterface'. Python
    calls this for a name the package does not hold yet. A class is brought
    in with its file, which brings in the files that class needs and no
    others. A namespace is a package of its own. A member of an enumerating
    class is taken from that class: C++ has it as a name of the package
    itself. What this gives is kept here for the next time.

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
