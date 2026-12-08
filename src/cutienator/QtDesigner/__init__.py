"""
The 'cutienator.QtDesigner' package provides the cute classes of the
part of Qt named QtDesigner, under the name PySide6 has for it.

  from cutienator.QtDesigner import QDesignerDnDItemInterface, QDesignerMetaMethodInterface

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
    'QDesignerComponents',
    'QDesignerFormEditorPluginInterface',
    'QDesignerIntegration',
    'QDesignerLanguageExtension',
    'QDesignerNewFormWidgetInterface',
    'QAbstractFormBuilder',
    'QFormBuilder',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_designer_dn_d_item_interface import QDesignerDnDItemInterface
  from ._q_designer_task_menu_extension import QDesignerTaskMenuExtension
  from ._q_designer_member_sheet_extension import QDesignerMemberSheetExtension
  from ._q_designer_promotion_interface import QDesignerPromotionInterface
  from ._q_abstract_extension_factory import QAbstractExtensionFactory
  from ._q_designer_dynamic_property_sheet_extension import QDesignerDynamicPropertySheetExtension
  from ._q_designer_meta_data_base_interface import QDesignerMetaDataBaseInterface
  from ._q_designer_property_sheet_extension import QDesignerPropertySheetExtension
  from ._q_designer_settings_interface import QDesignerSettingsInterface
  from ._q_abstract_extension_manager import QAbstractExtensionManager
  from ._q_extension_manager import QExtensionManager
  from ._q_extension_factory import QExtensionFactory
  from ._q_designer_widget_data_base_item_interface import QDesignerWidgetDataBaseItemInterface
  from ._q_designer_widget_data_base_interface import QDesignerWidgetDataBaseInterface
  from ._q_designer_extra_info_extension import QDesignerExtraInfoExtension
  from ._q_designer_container_extension import QDesignerContainerExtension
  from ._q_designer_form_window_cursor_interface import QDesignerFormWindowCursorInterface
  from ._q_designer_form_window_tool_interface import QDesignerFormWindowToolInterface
  from ._q_designer_layout_decoration_extension import QDesignerLayoutDecorationExtension
  from ._q_designer_meta_data_base_item_interface import QDesignerMetaDataBaseItemInterface
  from ._q_designer_options_page_interface import QDesignerOptionsPageInterface
  from ._q_designer_property_editor_interface import QDesignerPropertyEditorInterface
  from ._q_designer_resource_browser_interface import QDesignerResourceBrowserInterface
  from ._q_designer_widget_box_interface import QDesignerWidgetBoxInterface
  from ._q_designer_widget_factory_interface import QDesignerWidgetFactoryInterface
  from ._q_designer_form_window_interface import QDesignerFormWindowInterface
  from ._q_designer_action_editor_interface import QDesignerActionEditorInterface
  from ._q_designer_form_window_manager_interface import QDesignerFormWindowManagerInterface
  from ._q_designer_object_inspector_interface import QDesignerObjectInspectorInterface
  from ._q_designer_form_editor_interface import QDesignerFormEditorInterface
  from ._q_designer_integration_interface import QDesignerIntegrationInterface
  from ._q_designer_components import QDesignerComponents
  from ._q_designer_form_editor_plugin_interface import QDesignerFormEditorPluginInterface
  from ._q_designer_integration import QDesignerIntegration
  from ._q_designer_language_extension import QDesignerLanguageExtension
  from ._q_designer_new_form_widget_interface import QDesignerNewFormWidgetInterface
  from ._q_abstract_form_builder import QAbstractFormBuilder
  from ._q_form_builder import QFormBuilder
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
      'QDesignerDnDItemInterface': '_q_designer_dn_d_item_interface',
      'QDesignerTaskMenuExtension': '_q_designer_task_menu_extension',
      'QDesignerMemberSheetExtension': '_q_designer_member_sheet_extension',
      'QDesignerPromotionInterface': '_q_designer_promotion_interface',
      'QAbstractExtensionFactory': '_q_abstract_extension_factory',
      'QDesignerDynamicPropertySheetExtension': '_q_designer_dynamic_property_sheet_extension',
      'QDesignerMetaDataBaseInterface': '_q_designer_meta_data_base_interface',
      'QDesignerPropertySheetExtension': '_q_designer_property_sheet_extension',
      'QDesignerSettingsInterface': '_q_designer_settings_interface',
      'QAbstractExtensionManager': '_q_abstract_extension_manager',
      'QExtensionManager': '_q_extension_manager',
      'QExtensionFactory': '_q_extension_factory',
      'QDesignerWidgetDataBaseItemInterface': '_q_designer_widget_data_base_item_interface',
      'QDesignerWidgetDataBaseInterface': '_q_designer_widget_data_base_interface',
      'QDesignerExtraInfoExtension': '_q_designer_extra_info_extension',
      'QDesignerContainerExtension': '_q_designer_container_extension',
      'QDesignerFormWindowCursorInterface': '_q_designer_form_window_cursor_interface',
      'QDesignerFormWindowToolInterface': '_q_designer_form_window_tool_interface',
      'QDesignerLayoutDecorationExtension': '_q_designer_layout_decoration_extension',
      'QDesignerMetaDataBaseItemInterface': '_q_designer_meta_data_base_item_interface',
      'QDesignerOptionsPageInterface': '_q_designer_options_page_interface',
      'QDesignerPropertyEditorInterface': '_q_designer_property_editor_interface',
      'QDesignerResourceBrowserInterface': '_q_designer_resource_browser_interface',
      'QDesignerWidgetBoxInterface': '_q_designer_widget_box_interface',
      'QDesignerWidgetFactoryInterface': '_q_designer_widget_factory_interface',
      'QDesignerFormWindowInterface': '_q_designer_form_window_interface',
      'QDesignerActionEditorInterface': '_q_designer_action_editor_interface',
      'QDesignerFormWindowManagerInterface': '_q_designer_form_window_manager_interface',
      'QDesignerObjectInspectorInterface': '_q_designer_object_inspector_interface',
      'QDesignerFormEditorInterface': '_q_designer_form_editor_interface',
      'QDesignerIntegrationInterface': '_q_designer_integration_interface',
      'QDesignerComponents': '_q_designer_components',
      'QDesignerFormEditorPluginInterface': '_q_designer_form_editor_plugin_interface',
      'QDesignerIntegration': '_q_designer_integration',
      'QDesignerLanguageExtension': '_q_designer_language_extension',
      'QDesignerNewFormWidgetInterface': '_q_designer_new_form_widget_interface',
      'QAbstractFormBuilder': '_q_abstract_form_builder',
      'QFormBuilder': '_q_form_builder',
  }
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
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
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.QtDesigner import QFormBuilder'. Python calls
    this for a name the package does not hold yet. The file of the
    class is brought in, which brings in the files that class needs
    and no others, and the class is kept here for the next time.

    Raises
    ------

    AttributeError
      The part has no class of that name.
    """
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
