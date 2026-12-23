"""
The 'cutienator.QtGui' package provides the cute classes of the part of
Qt named QtGui, under the name PySide6 has for it.

  from cutienator.QtGui import QMatrix3x3, QAbstractUndoItem

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.

Qt's functions that belong to no class, as 'qRgb' and
'qPixelFormatRgba', are written by hand on 2026-12-16, each in a file of
its own, and brought in as a class is.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QMatrix3x3',
    'QMatrix2x2',
    'QMatrix2x3',
    'QMatrix2x4',
    'QMatrix3x2',
    'QMatrix3x4',
    'QMatrix4x2',
    'QMatrix4x3',
    'QAbstractUndoItem',
    'QAccessibleHyperlinkInterface',
    'QAccessibleImageInterface',
    'QAccessibleTableCellInterface',
    'QBrushData',
    'QPaintEngineState',
    'QRgba64',
    'QTextBlockUserData',
    'QTextFrameLayoutData',
    'QTextItem',
    'QTextLength',
    'QTextOption',
    'QVulkanExtension',
    'QVulkanLayer',
    'QVulkanWindowRenderer',
    'QBrushDataPointerDeleter',
    'QAccessibleViewportInterface',
    'QAccessibleActionInterface',
    'QAccessibleEditableTextInterface',
    'QColor',
    'QGenericPluginFactory',
    'QPageRanges',
    'QPageSize',
    'QPolygon',
    'QUndoCommand',
    'QColorTransform',
    'QPageLayout',
    'QPolygonF',
    'QAccessibilityHints',
    'QAccessibleBridgePlugin',
    'QAccessiblePlugin',
    'QAccessibleValueInterface',
    'QApplicationStateChangeEvent',
    'QCloseEvent',
    'QColorSpace',
    'QDesktopServices',
    'QDragLeaveEvent',
    'QDropEvent',
    'QFocusEvent',
    'QFontVariableAxis',
    'QGenericPlugin',
    'QGradient',
    'QHelpEvent',
    'QHideEvent',
    'QIconDragEvent',
    'QIconEnginePlugin',
    'QImageIOPlugin',
    'QInputDevice',
    'QInputMethodEvent',
    'QInputMethodQueryEvent',
    'QKeySequence',
    'QMoveEvent',
    'QOpenGLContextGroup',
    'QPixelFormat',
    'QPlatformSurfaceEvent',
    'QPlatformSurface',
    'QPlatformScreen',
    'QPlatformCursor',
    'QPlatformWindow',
    'QPlatformOffscreenSurface',
    'QPlatformNativeInterface',
    'QPlatformBackingStore',
    'QPlatformTextureList',
    'QPlatformVulkanInstance',
    'QPlatformMenuItem',
    'QPlatformMenu',
    'QPlatformMenuBar',
    'QPlatformBackingStoreRhiConfig',
    'QPlatformGraphicsBuffer',
    'QPlatformPixmap',
    'QRhiResource',
    'QRhiTexture',
    'QRhiResourceUpdateBatch',
    'QRhi',
    'QRhiRenderTarget',
    'QRhiDepthStencilClearValue',
    'QRhiCommandBuffer',
    'QRhiBuffer',
    'QRhiViewport',
    'QRhiScissor',
    'QShader',
    'QShaderVersion',
    'QShaderCode',
    'QShaderKey',
    'QShaderDescription',
    'QRhiShaderStage',
    'QRhiVertexInputBinding',
    'QRhiVertexInputAttribute',
    'QRhiVertexInputLayout',
    'QRhiSampler',
    'QRhiShaderResourceBinding',
    'QRhiShaderResourceBindings',
    'QRhiRenderPassDescriptor',
    'QRhiGraphicsPipeline',
    'QRhiTextureSubresourceUploadDescription',
    'QRhiTextureUploadEntry',
    'QRhiTextureUploadDescription',
    'QRhiTextureCopyDescription',
    'QRhiReadbackDescription',
    'QRhiReadbackResult',
    'QRhiRenderBuffer',
    'QRhiShadingRateMap',
    'QRhiColorAttachment',
    'QRhiTextureRenderTargetDescription',
    'QRhiTextureRenderTarget',
    'QRhiSwapChainHdrInfo',
    'QRhiSwapChainProxyData',
    'QRhiSwapChainRenderTarget',
    'QRhiSwapChain',
    'QRhiComputePipeline',
    'QRhiDriverInfo',
    'QRhiStats',
    'QRhiInitParams',
    'QRhiNullInitParams',
    'QRhiGles2InitParams',
    'QRhiNativeHandles',
    'QRhiNullNativeHandles',
    'QRhiGles2NativeHandles',
    'QRhiVulkanInitParams',
    'QRhiVulkanNativeHandles',
    'QRhiVulkanCommandBufferNativeHandles',
    'QRhiVulkanRenderPassNativeHandles',
    'QRhiVulkanQueueSubmitParams',
    'QRhiD3D11InitParams',
    'QRhiD3D11NativeHandles',
    'QRhiD3D12InitParams',
    'QRhiD3D12NativeHandles',
    'QRhiD3D12CommandBufferNativeHandles',
    'QRhiMetalInitParams',
    'QRhiMetalNativeHandles',
    'QRhiMetalCommandBufferNativeHandles',
    'QRhiAdapter',
    'QPointingDeviceUniqueId',
    'QResizeEvent',
    'QScrollEvent',
    'QScrollPrepareEvent',
    'QShowEvent',
    'QStatusTipEvent',
    'QStyleHints',
    'QSurface',
    'QToolBarChangeEvent',
    'QUndoStack',
    'QUtiMimeConverter',
    'QValidator',
    'QWhatsThisClickedEvent',
    'QWindowStateChangeEvent',
    'QWindowsMimeConverter',
    'QTransform',
    'QFont',
    'QRegion',
    'QFontInfo',
    'QFontDatabase',
    'QImageIOHandler',
    'QImageReader',
    'QPaintDevice',
    'QImage',
    'QBrush',
    'QImageWriter',
    'QPainterPath',
    'QPen',
    'QRawFont',
    'QGlyphRun',
    'QStaticText',
    'QPicture',
    'QPixmap',
    'QBitmap',
    'QPainter',
    'QConicalGradient',
    'QDoubleValidator',
    'QDragMoveEvent',
    'QInputEvent',
    'QIntValidator',
    'QLinearGradient',
    'QPdfOutputIntent',
    'QRadialGradient',
    'QRegularExpressionValidator',
    'QShortcut',
    'QSurfaceFormat',
    'QUndoGroup',
    'QClipboard',
    'QContextMenuEvent',
    'QDrag',
    'QDragEnterEvent',
    'QExposeEvent',
    'QFileOpenEvent',
    'QFontMetrics',
    'QInputMethod',
    'QKeyEvent',
    'QVector4D',
    'QVector3D',
    'QQuaternion',
    'QMatrix4x4',
    'QVector2D',
    'QMovie',
    'QPagedPaintDevice',
    'QPaintEvent',
    'QPainterPathStroker',
    'QPainterStateGuard',
    'QPalette',
    'QPixmapCache',
    'QShortcutEvent',
    'QTextFormat',
    'QEventPoint',
    'QPointerEvent',
    'QPointingDevice',
    'QTouchEvent',
    'QFontMetricsF',
    'QPdfWriter',
    'QTextBlockFormat',
    'QTextCharFormat',
    'QTextFrameFormat',
    'QTextListFormat',
    'QSinglePointEvent',
    'QTextImageFormat',
    'QTextTableCellFormat',
    'QTextTableFormat',
    'QAbstractFileIconProvider',
    'QTextDocument',
    'QTextBlock',
    'QTextInlineObject',
    'QTextLayout',
    'QTextEngine',
    'QTextObject',
    'QTextFrame',
    'QAbstractTextDocumentLayout',
    'QTextCursor',
    'QTextTable',
    'QTextDocumentFragment',
    'QEnterEvent',
    'QHoverEvent',
    'QMouseEvent',
    'QNativeGestureEvent',
    'QPaintEngine',
    'QTabletEvent',
    'QWheelEvent',
    'QAccessibleInterface',
    'QAccessible',
    'QAccessibleEvent',
    'QScreen',
    'QCursor',
    'QWindow',
    'QIcon',
    'QIconEngine',
    'QVulkanFunctions',
    'QVulkanDeviceFunctions',
    'QVulkanInstance',
    'QFileSystemModel',
    'QSyntaxHighlighter',
    'QTextDocumentWriter',
    'QTextFragment',
    'QTextLine',
    'QTextObjectInterface',
    'QTextTableCell',
    'QAccessibleAnnouncementEvent',
    'QAccessibleAttributesInterface',
    'QAccessibleBridge',
    'QAccessibleObject',
    'QAccessibleSelectionInterface',
    'QAccessibleStateChangeEvent',
    'QAccessibleTableModelChangeEvent',
    'QAccessibleTextCursorEvent',
    'QAccessibleTextInterface',
    'QAccessibleValueChangeEvent',
    'QAction',
    'QActionGroup',
    'QBackingStore',
    'QChildWindowEvent',
    'QOffscreenSurface',
    'QOpenGLContext',
    'QScreenOrientationChangeEvent',
    'QStandardItem',
    'QStandardItemModel',
    'QTextBlockGroup',
    'QVulkanWindow',
    'QAccessibleApplication',
    'QAccessibleTableInterface',
    'QAccessibleTextInsertEvent',
    'QAccessibleTextRemoveEvent',
    'QAccessibleTextSelectionEvent',
    'QAccessibleTextUpdateEvent',
    'QActionEvent',
    'QOpenGLFunctionsPrivate',
    'QPaintDeviceWindow',
    'QTextList',
    'QOpenGLExtraFunctionsPrivate',
    'QOpenGLFunctions',
    'QRasterWindow',
    'QOpenGLExtraFunctions',
    'QGuiApplication',
    'QSessionManager',
    'QWindowList',
    'qRgb',
    'qRgba',
    'qRed',
    'qGreen',
    'qBlue',
    'qAlpha',
    'qGray',
    'qIsGray',
    'qPremultiply',
    'qUnpremultiply',
    'qRgba64',
    'qPixelFormatRgba',
    'qPixelFormatGrayscale',
    'qPixelFormatAlpha',
    'qPixelFormatCmyk',
    'qPixelFormatHsl',
    'qPixelFormatHsv',
    'qPixelFormatYuv',
    'qFuzzyCompare',
    'qAccessibleRoleString',
    'qAccessibleEventString',
    'qAccessibleLocalizedActionDescription',
    'qt_set_sequence_auto_mnemonic',
    'QColorConstants',
    'QNativeInterface',
    'QTest',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_matrix3x3 import QMatrix3x3
  from ._q_matrix2x2 import QMatrix2x2
  from ._q_matrix2x3 import QMatrix2x3
  from ._q_matrix2x4 import QMatrix2x4
  from ._q_matrix3x2 import QMatrix3x2
  from ._q_matrix3x4 import QMatrix3x4
  from ._q_matrix4x2 import QMatrix4x2
  from ._q_matrix4x3 import QMatrix4x3
  from ._q_abstract_undo_item import QAbstractUndoItem
  from ._q_accessible_hyperlink_interface import (
      QAccessibleHyperlinkInterface)
  from ._q_accessible_image_interface import QAccessibleImageInterface
  from ._q_accessible_table_cell_interface import (
      QAccessibleTableCellInterface)
  from ._q_brush_data import QBrushData
  from ._q_paint_engine_state import QPaintEngineState
  from ._q_rgba64 import QRgba64
  from ._q_text_block_user_data import QTextBlockUserData
  from ._q_text_frame_layout_data import QTextFrameLayoutData
  from ._q_text_item import QTextItem
  from ._q_text_length import QTextLength
  from ._q_text_option import QTextOption
  from ._q_vulkan_extension import QVulkanExtension
  from ._q_vulkan_layer import QVulkanLayer
  from ._q_vulkan_window_renderer import QVulkanWindowRenderer
  from ._q_brush_data_pointer_deleter import QBrushDataPointerDeleter
  from ._q_accessible_viewport_interface import QAccessibleViewportInterface
  from ._q_accessible_action_interface import QAccessibleActionInterface
  from ._q_accessible_editable_text_interface import (
      QAccessibleEditableTextInterface)
  from ._q_color import QColor
  from ._q_generic_plugin_factory import QGenericPluginFactory
  from ._q_page_ranges import QPageRanges
  from ._q_page_size import QPageSize
  from ._q_polygon import QPolygon
  from ._q_undo_command import QUndoCommand
  from ._q_color_transform import QColorTransform
  from ._q_page_layout import QPageLayout
  from ._q_polygon_f import QPolygonF
  from ._q_accessibility_hints import QAccessibilityHints
  from ._q_accessible_bridge_plugin import QAccessibleBridgePlugin
  from ._q_accessible_plugin import QAccessiblePlugin
  from ._q_accessible_value_interface import QAccessibleValueInterface
  from ._q_application_state_change_event import QApplicationStateChangeEvent
  from ._q_close_event import QCloseEvent
  from ._q_color_space import QColorSpace
  from ._q_desktop_services import QDesktopServices
  from ._q_drag_leave_event import QDragLeaveEvent
  from ._q_drop_event import QDropEvent
  from ._q_focus_event import QFocusEvent
  from ._q_font_variable_axis import QFontVariableAxis
  from ._q_generic_plugin import QGenericPlugin
  from ._q_gradient import QGradient
  from ._q_help_event import QHelpEvent
  from ._q_hide_event import QHideEvent
  from ._q_icon_drag_event import QIconDragEvent
  from ._q_icon_engine_plugin import QIconEnginePlugin
  from ._q_image_i_o_plugin import QImageIOPlugin
  from ._q_input_device import QInputDevice
  from ._q_input_method_event import QInputMethodEvent
  from ._q_input_method_query_event import QInputMethodQueryEvent
  from ._q_key_sequence import QKeySequence
  from ._q_move_event import QMoveEvent
  from ._q_open_g_l_context_group import QOpenGLContextGroup
  from ._q_pixel_format import QPixelFormat
  from ._q_platform_surface_event import QPlatformSurfaceEvent
  from ._q_platform_surface import QPlatformSurface
  from ._q_platform_screen import QPlatformScreen
  from ._q_platform_cursor import QPlatformCursor
  from ._q_platform_window import QPlatformWindow
  from ._q_platform_offscreen_surface import QPlatformOffscreenSurface
  from ._q_platform_native_interface import QPlatformNativeInterface
  from ._q_platform_backing_store import QPlatformBackingStore
  from ._q_platform_texture_list import QPlatformTextureList
  from ._q_platform_vulkan_instance import QPlatformVulkanInstance
  from ._q_platform_menu_item import QPlatformMenuItem
  from ._q_platform_menu import QPlatformMenu
  from ._q_platform_menu_bar import QPlatformMenuBar
  from ._q_platform_backing_store_rhi_config import (
    QPlatformBackingStoreRhiConfig,
  )
  from ._q_platform_graphics_buffer import QPlatformGraphicsBuffer
  from ._q_platform_pixmap import QPlatformPixmap
  from ._q_rhi_resource import QRhiResource
  from ._q_rhi_texture import QRhiTexture
  from ._q_rhi_resource_update_batch import QRhiResourceUpdateBatch
  from ._q_rhi import QRhi
  from ._q_rhi_render_target import QRhiRenderTarget
  from ._q_rhi_depth_stencil_clear_value import QRhiDepthStencilClearValue
  from ._q_rhi_command_buffer import QRhiCommandBuffer
  from ._q_rhi_buffer import QRhiBuffer
  from ._q_rhi_viewport import QRhiViewport
  from ._q_rhi_scissor import QRhiScissor
  from ._q_shader import QShader
  from ._q_shader_version import QShaderVersion
  from ._q_shader_code import QShaderCode
  from ._q_shader_key import QShaderKey
  from ._q_shader_description import QShaderDescription
  from ._q_rhi_shader_stage import QRhiShaderStage
  from ._q_rhi_vertex_input_binding import QRhiVertexInputBinding
  from ._q_rhi_vertex_input_attribute import QRhiVertexInputAttribute
  from ._q_rhi_vertex_input_layout import QRhiVertexInputLayout
  from ._q_rhi_sampler import QRhiSampler
  from ._q_rhi_shader_resource_binding import QRhiShaderResourceBinding
  from ._q_rhi_shader_resource_bindings import QRhiShaderResourceBindings
  from ._q_rhi_render_pass_descriptor import QRhiRenderPassDescriptor
  from ._q_rhi_graphics_pipeline import QRhiGraphicsPipeline
  from ._q_rhi_texture_subresource_upload_description import (
      QRhiTextureSubresourceUploadDescription)
  from ._q_rhi_texture_upload_entry import QRhiTextureUploadEntry
  from ._q_rhi_texture_upload_description import (
      QRhiTextureUploadDescription)
  from ._q_rhi_texture_copy_description import QRhiTextureCopyDescription
  from ._q_rhi_readback_description import QRhiReadbackDescription
  from ._q_rhi_readback_result import QRhiReadbackResult
  from ._q_rhi_render_buffer import QRhiRenderBuffer
  from ._q_rhi_shading_rate_map import QRhiShadingRateMap
  from ._q_rhi_color_attachment import QRhiColorAttachment
  from ._q_rhi_texture_render_target_description import (
      QRhiTextureRenderTargetDescription)
  from ._q_rhi_texture_render_target import QRhiTextureRenderTarget
  from ._q_rhi_swap_chain_hdr_info import QRhiSwapChainHdrInfo
  from ._q_rhi_swap_chain_proxy_data import QRhiSwapChainProxyData
  from ._q_rhi_swap_chain_render_target import QRhiSwapChainRenderTarget
  from ._q_rhi_swap_chain import QRhiSwapChain
  from ._q_rhi_compute_pipeline import QRhiComputePipeline
  from ._q_rhi_driver_info import QRhiDriverInfo
  from ._q_rhi_stats import QRhiStats
  from ._q_rhi_init_params import QRhiInitParams
  from ._q_rhi_null_init_params import QRhiNullInitParams
  from ._q_rhi_gles2_init_params import QRhiGles2InitParams
  from ._q_rhi_native_handles import QRhiNativeHandles
  from ._q_rhi_null_native_handles import QRhiNullNativeHandles
  from ._q_rhi_gles2_native_handles import QRhiGles2NativeHandles
  from ._q_rhi_vulkan_init_params import QRhiVulkanInitParams
  from ._q_rhi_vulkan_native_handles import QRhiVulkanNativeHandles
  from ._q_rhi_vulkan_command_buffer_native_handles import (
      QRhiVulkanCommandBufferNativeHandles)
  from ._q_rhi_vulkan_render_pass_native_handles import (
      QRhiVulkanRenderPassNativeHandles)
  from ._q_rhi_vulkan_queue_submit_params import QRhiVulkanQueueSubmitParams
  from ._q_rhi_d3_d11_init_params import QRhiD3D11InitParams
  from ._q_rhi_d3_d11_native_handles import QRhiD3D11NativeHandles
  from ._q_rhi_d3_d12_init_params import QRhiD3D12InitParams
  from ._q_rhi_d3_d12_native_handles import QRhiD3D12NativeHandles
  from ._q_rhi_d3_d12_command_buffer_native_handles import (
      QRhiD3D12CommandBufferNativeHandles)
  from ._q_rhi_metal_init_params import QRhiMetalInitParams
  from ._q_rhi_metal_native_handles import QRhiMetalNativeHandles
  from ._q_rhi_metal_command_buffer_native_handles import (
      QRhiMetalCommandBufferNativeHandles)
  from ._q_rhi_adapter import QRhiAdapter
  from ._q_pointing_device_unique_id import QPointingDeviceUniqueId
  from ._q_resize_event import QResizeEvent
  from ._q_scroll_event import QScrollEvent
  from ._q_scroll_prepare_event import QScrollPrepareEvent
  from ._q_show_event import QShowEvent
  from ._q_status_tip_event import QStatusTipEvent
  from ._q_style_hints import QStyleHints
  from ._q_surface import QSurface
  from ._q_tool_bar_change_event import QToolBarChangeEvent
  from ._q_undo_stack import QUndoStack
  from ._q_uti_mime_converter import QUtiMimeConverter
  from ._q_validator import QValidator
  from ._q_whats_this_clicked_event import QWhatsThisClickedEvent
  from ._q_window_state_change_event import QWindowStateChangeEvent
  from ._q_windows_mime_converter import QWindowsMimeConverter
  from ._q_transform import QTransform
  from ._q_font import QFont
  from ._q_region import QRegion
  from ._q_font_info import QFontInfo
  from ._q_font_database import QFontDatabase
  from ._q_image_i_o_handler import QImageIOHandler
  from ._q_image_reader import QImageReader
  from ._q_paint_device import QPaintDevice
  from ._q_image import QImage
  from ._q_brush import QBrush
  from ._q_image_writer import QImageWriter
  from ._q_painter_path import QPainterPath
  from ._q_pen import QPen
  from ._q_raw_font import QRawFont
  from ._q_glyph_run import QGlyphRun
  from ._q_static_text import QStaticText
  from ._q_picture import QPicture
  from ._q_pixmap import QPixmap
  from ._q_bitmap import QBitmap
  from ._q_painter import QPainter
  from ._q_conical_gradient import QConicalGradient
  from ._q_double_validator import QDoubleValidator
  from ._q_drag_move_event import QDragMoveEvent
  from ._q_input_event import QInputEvent
  from ._q_int_validator import QIntValidator
  from ._q_linear_gradient import QLinearGradient
  from ._q_pdf_output_intent import QPdfOutputIntent
  from ._q_radial_gradient import QRadialGradient
  from ._q_regular_expression_validator import QRegularExpressionValidator
  from ._q_shortcut import QShortcut
  from ._q_surface_format import QSurfaceFormat
  from ._q_undo_group import QUndoGroup
  from ._q_clipboard import QClipboard
  from ._q_context_menu_event import QContextMenuEvent
  from ._q_drag import QDrag
  from ._q_drag_enter_event import QDragEnterEvent
  from ._q_expose_event import QExposeEvent
  from ._q_file_open_event import QFileOpenEvent
  from ._q_font_metrics import QFontMetrics
  from ._q_input_method import QInputMethod
  from ._q_key_event import QKeyEvent
  from ._q_vector4_d import QVector4D
  from ._q_vector3_d import QVector3D
  from ._q_quaternion import QQuaternion
  from ._q_matrix4x4 import QMatrix4x4
  from ._q_vector2_d import QVector2D
  from ._q_movie import QMovie
  from ._q_paged_paint_device import QPagedPaintDevice
  from ._q_paint_event import QPaintEvent
  from ._q_painter_path_stroker import QPainterPathStroker
  from ._q_painter_state_guard import QPainterStateGuard
  from ._q_palette import QPalette
  from ._q_pixmap_cache import QPixmapCache
  from ._q_shortcut_event import QShortcutEvent
  from ._q_text_format import QTextFormat
  from ._q_event_point import QEventPoint
  from ._q_pointer_event import QPointerEvent
  from ._q_pointing_device import QPointingDevice
  from ._q_touch_event import QTouchEvent
  from ._q_font_metrics_f import QFontMetricsF
  from ._q_pdf_writer import QPdfWriter
  from ._q_text_block_format import QTextBlockFormat
  from ._q_text_char_format import QTextCharFormat
  from ._q_text_frame_format import QTextFrameFormat
  from ._q_text_list_format import QTextListFormat
  from ._q_single_point_event import QSinglePointEvent
  from ._q_text_image_format import QTextImageFormat
  from ._q_text_table_cell_format import QTextTableCellFormat
  from ._q_text_table_format import QTextTableFormat
  from ._q_abstract_file_icon_provider import QAbstractFileIconProvider
  from ._q_text_document import QTextDocument
  from ._q_text_block import QTextBlock
  from ._q_text_inline_object import QTextInlineObject
  from ._q_text_layout import QTextLayout
  from ._q_text_engine import QTextEngine
  from ._q_text_object import QTextObject
  from ._q_text_frame import QTextFrame
  from ._q_abstract_text_document_layout import QAbstractTextDocumentLayout
  from ._q_text_cursor import QTextCursor
  from ._q_text_table import QTextTable
  from ._q_text_document_fragment import QTextDocumentFragment
  from ._q_enter_event import QEnterEvent
  from ._q_hover_event import QHoverEvent
  from ._q_mouse_event import QMouseEvent
  from ._q_native_gesture_event import QNativeGestureEvent
  from ._q_paint_engine import QPaintEngine
  from ._q_tablet_event import QTabletEvent
  from ._q_wheel_event import QWheelEvent
  from ._q_accessible_interface import QAccessibleInterface
  from ._q_accessible import QAccessible
  from ._q_accessible_event import QAccessibleEvent
  from ._q_screen import QScreen
  from ._q_cursor import QCursor
  from ._q_window import QWindow
  from ._q_icon import QIcon
  from ._q_icon_engine import QIconEngine
  from ._q_vulkan_functions import QVulkanFunctions
  from ._q_vulkan_device_functions import QVulkanDeviceFunctions
  from ._q_vulkan_instance import QVulkanInstance
  from ._q_file_system_model import QFileSystemModel
  from ._q_syntax_highlighter import QSyntaxHighlighter
  from ._q_text_document_writer import QTextDocumentWriter
  from ._q_text_fragment import QTextFragment
  from ._q_text_line import QTextLine
  from ._q_text_object_interface import QTextObjectInterface
  from ._q_text_table_cell import QTextTableCell
  from ._q_accessible_announcement_event import QAccessibleAnnouncementEvent
  from ._q_accessible_attributes_interface import (
      QAccessibleAttributesInterface)
  from ._q_accessible_bridge import QAccessibleBridge
  from ._q_accessible_object import QAccessibleObject
  from ._q_accessible_selection_interface import (
      QAccessibleSelectionInterface)
  from ._q_accessible_state_change_event import QAccessibleStateChangeEvent
  from ._q_accessible_table_model_change_event import (
      QAccessibleTableModelChangeEvent)
  from ._q_accessible_text_cursor_event import QAccessibleTextCursorEvent
  from ._q_accessible_text_interface import QAccessibleTextInterface
  from ._q_accessible_value_change_event import QAccessibleValueChangeEvent
  from ._q_action import QAction
  from ._q_action_group import QActionGroup
  from ._q_backing_store import QBackingStore
  from ._q_child_window_event import QChildWindowEvent
  from ._q_offscreen_surface import QOffscreenSurface
  from ._q_open_g_l_context import QOpenGLContext
  from ._q_screen_orientation_change_event import (
      QScreenOrientationChangeEvent)
  from ._q_standard_item import QStandardItem
  from ._q_standard_item_model import QStandardItemModel
  from ._q_text_block_group import QTextBlockGroup
  from ._q_vulkan_window import QVulkanWindow
  from ._q_accessible_application import QAccessibleApplication
  from ._q_accessible_table_interface import QAccessibleTableInterface
  from ._q_accessible_text_insert_event import QAccessibleTextInsertEvent
  from ._q_accessible_text_remove_event import QAccessibleTextRemoveEvent
  from ._q_accessible_text_selection_event import (
      QAccessibleTextSelectionEvent)
  from ._q_accessible_text_update_event import QAccessibleTextUpdateEvent
  from ._q_action_event import QActionEvent
  from ._q_open_g_l_functions_private import QOpenGLFunctionsPrivate
  from ._q_paint_device_window import QPaintDeviceWindow
  from ._q_text_list import QTextList
  from ._q_open_g_l_extra_functions_private import (
      QOpenGLExtraFunctionsPrivate)
  from ._q_open_g_l_functions import QOpenGLFunctions
  from ._q_raster_window import QRasterWindow
  from ._q_open_g_l_extra_functions import QOpenGLExtraFunctions
  from ._q_gui_application import QGuiApplication
  from ._q_session_manager import QSessionManager
  from ._q_window import QWindowList
  from ._q_rgb import qRgb
  from ._q_rgba import qRgba
  from ._q_red import qRed
  from ._q_green import qGreen
  from ._q_blue import qBlue
  from ._q_alpha import qAlpha
  from ._q_gray import qGray
  from ._q_is_gray import qIsGray
  from ._q_premultiply import qPremultiply
  from ._q_unpremultiply import qUnpremultiply
  from ._q_rgba64_function import qRgba64
  from ._q_pixel_format_rgba import qPixelFormatRgba
  from ._q_pixel_format_grayscale import qPixelFormatGrayscale
  from ._q_pixel_format_alpha import qPixelFormatAlpha
  from ._q_pixel_format_cmyk import qPixelFormatCmyk
  from ._q_pixel_format_hsl import qPixelFormatHsl
  from ._q_pixel_format_hsv import qPixelFormatHsv
  from ._q_pixel_format_yuv import qPixelFormatYuv
  from ._q_fuzzy_compare import qFuzzyCompare
  from ._q_accessible_role_string import qAccessibleRoleString
  from ._q_accessible_event_string import qAccessibleEventString
  from ._q_accessible_localized_action_description import (
      qAccessibleLocalizedActionDescription)
  from ._qt_set_sequence_auto_mnemonic import (
      qt_set_sequence_auto_mnemonic)
  from . import QColorConstants
  from . import QNativeInterface
  from . import QTest
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QMatrix3x3': '_q_matrix3x3',
      'QMatrix2x2': '_q_matrix2x2',
      'QMatrix2x3': '_q_matrix2x3',
      'QMatrix2x4': '_q_matrix2x4',
      'QMatrix3x2': '_q_matrix3x2',
      'QMatrix3x4': '_q_matrix3x4',
      'QMatrix4x2': '_q_matrix4x2',
      'QMatrix4x3': '_q_matrix4x3',
      'QAbstractUndoItem': '_q_abstract_undo_item',
      'QAccessibleHyperlinkInterface': '_q_accessible_hyperlink_interface',
      'QAccessibleImageInterface': '_q_accessible_image_interface',
      'QAccessibleTableCellInterface': '_q_accessible_table_cell_interface',
      'QBrushData': '_q_brush_data',
      'QPaintEngineState': '_q_paint_engine_state',
      'QRgba64': '_q_rgba64',
      'QTextBlockUserData': '_q_text_block_user_data',
      'QTextFrameLayoutData': '_q_text_frame_layout_data',
      'QTextItem': '_q_text_item',
      'QTextLength': '_q_text_length',
      'QTextOption': '_q_text_option',
      'QVulkanExtension': '_q_vulkan_extension',
      'QVulkanLayer': '_q_vulkan_layer',
      'QVulkanWindowRenderer': '_q_vulkan_window_renderer',
      'QBrushDataPointerDeleter': '_q_brush_data_pointer_deleter',
      'QAccessibleViewportInterface': '_q_accessible_viewport_interface',
      'QAccessibleActionInterface': '_q_accessible_action_interface',
      'QAccessibleEditableTextInterface':
          '_q_accessible_editable_text_interface',
      'QColor': '_q_color',
      'QGenericPluginFactory': '_q_generic_plugin_factory',
      'QPageRanges': '_q_page_ranges',
      'QPageSize': '_q_page_size',
      'QPolygon': '_q_polygon',
      'QUndoCommand': '_q_undo_command',
      'QColorTransform': '_q_color_transform',
      'QPageLayout': '_q_page_layout',
      'QPolygonF': '_q_polygon_f',
      'QAccessibilityHints': '_q_accessibility_hints',
      'QAccessibleBridgePlugin': '_q_accessible_bridge_plugin',
      'QAccessiblePlugin': '_q_accessible_plugin',
      'QAccessibleValueInterface': '_q_accessible_value_interface',
      'QApplicationStateChangeEvent': '_q_application_state_change_event',
      'QCloseEvent': '_q_close_event',
      'QColorSpace': '_q_color_space',
      'QDesktopServices': '_q_desktop_services',
      'QDragLeaveEvent': '_q_drag_leave_event',
      'QDropEvent': '_q_drop_event',
      'QFocusEvent': '_q_focus_event',
      'QFontVariableAxis': '_q_font_variable_axis',
      'QGenericPlugin': '_q_generic_plugin',
      'QGradient': '_q_gradient',
      'QHelpEvent': '_q_help_event',
      'QHideEvent': '_q_hide_event',
      'QIconDragEvent': '_q_icon_drag_event',
      'QIconEnginePlugin': '_q_icon_engine_plugin',
      'QImageIOPlugin': '_q_image_i_o_plugin',
      'QInputDevice': '_q_input_device',
      'QInputMethodEvent': '_q_input_method_event',
      'QInputMethodQueryEvent': '_q_input_method_query_event',
      'QKeySequence': '_q_key_sequence',
      'QMoveEvent': '_q_move_event',
      'QOpenGLContextGroup': '_q_open_g_l_context_group',
      'QPixelFormat': '_q_pixel_format',
      'QPlatformSurfaceEvent': '_q_platform_surface_event',
      'QPlatformSurface': '_q_platform_surface',
      'QPlatformScreen': '_q_platform_screen',
      'QPlatformCursor': '_q_platform_cursor',
      'QPlatformWindow': '_q_platform_window',
      'QPlatformOffscreenSurface': '_q_platform_offscreen_surface',
      'QPlatformNativeInterface': '_q_platform_native_interface',
      'QPlatformBackingStore': '_q_platform_backing_store',
      'QPlatformTextureList': '_q_platform_texture_list',
      'QPlatformVulkanInstance': '_q_platform_vulkan_instance',
      'QPlatformMenuItem': '_q_platform_menu_item',
      'QPlatformMenu': '_q_platform_menu',
      'QPlatformMenuBar': '_q_platform_menu_bar',
      'QPlatformBackingStoreRhiConfig':
          '_q_platform_backing_store_rhi_config',
      'QPlatformGraphicsBuffer': '_q_platform_graphics_buffer',
      'QPlatformPixmap': '_q_platform_pixmap',
      'QRhiResource': '_q_rhi_resource',
      'QRhiTexture': '_q_rhi_texture',
      'QRhiResourceUpdateBatch': '_q_rhi_resource_update_batch',
      'QRhi': '_q_rhi',
      'QRhiRenderTarget': '_q_rhi_render_target',
      'QRhiDepthStencilClearValue': '_q_rhi_depth_stencil_clear_value',
      'QRhiCommandBuffer': '_q_rhi_command_buffer',
      'QRhiBuffer': '_q_rhi_buffer',
      'QRhiViewport': '_q_rhi_viewport',
      'QRhiScissor': '_q_rhi_scissor',
      'QShader': '_q_shader',
      'QShaderVersion': '_q_shader_version',
      'QShaderCode': '_q_shader_code',
      'QShaderKey': '_q_shader_key',
      'QShaderDescription': '_q_shader_description',
      'QRhiShaderStage': '_q_rhi_shader_stage',
      'QRhiVertexInputBinding': '_q_rhi_vertex_input_binding',
      'QRhiVertexInputAttribute': '_q_rhi_vertex_input_attribute',
      'QRhiVertexInputLayout': '_q_rhi_vertex_input_layout',
      'QRhiSampler': '_q_rhi_sampler',
      'QRhiShaderResourceBinding': '_q_rhi_shader_resource_binding',
      'QRhiShaderResourceBindings': '_q_rhi_shader_resource_bindings',
      'QRhiRenderPassDescriptor': '_q_rhi_render_pass_descriptor',
      'QRhiGraphicsPipeline': '_q_rhi_graphics_pipeline',
      'QRhiTextureSubresourceUploadDescription':
          '_q_rhi_texture_subresource_upload_description',
      'QRhiTextureUploadEntry': '_q_rhi_texture_upload_entry',
      'QRhiTextureUploadDescription': '_q_rhi_texture_upload_description',
      'QRhiTextureCopyDescription': '_q_rhi_texture_copy_description',
      'QRhiReadbackDescription': '_q_rhi_readback_description',
      'QRhiReadbackResult': '_q_rhi_readback_result',
      'QRhiRenderBuffer': '_q_rhi_render_buffer',
      'QRhiShadingRateMap': '_q_rhi_shading_rate_map',
      'QRhiColorAttachment': '_q_rhi_color_attachment',
      'QRhiTextureRenderTargetDescription':
          '_q_rhi_texture_render_target_description',
      'QRhiTextureRenderTarget': '_q_rhi_texture_render_target',
      'QRhiSwapChainHdrInfo': '_q_rhi_swap_chain_hdr_info',
      'QRhiSwapChainProxyData': '_q_rhi_swap_chain_proxy_data',
      'QRhiSwapChainRenderTarget': '_q_rhi_swap_chain_render_target',
      'QRhiSwapChain': '_q_rhi_swap_chain',
      'QRhiComputePipeline': '_q_rhi_compute_pipeline',
      'QRhiDriverInfo': '_q_rhi_driver_info',
      'QRhiStats': '_q_rhi_stats',
      'QRhiInitParams': '_q_rhi_init_params',
      'QRhiNullInitParams': '_q_rhi_null_init_params',
      'QRhiGles2InitParams': '_q_rhi_gles2_init_params',
      'QRhiNativeHandles': '_q_rhi_native_handles',
      'QRhiNullNativeHandles': '_q_rhi_null_native_handles',
      'QRhiGles2NativeHandles': '_q_rhi_gles2_native_handles',
      'QRhiVulkanInitParams': '_q_rhi_vulkan_init_params',
      'QRhiVulkanNativeHandles': '_q_rhi_vulkan_native_handles',
      'QRhiVulkanCommandBufferNativeHandles':
          '_q_rhi_vulkan_command_buffer_native_handles',
      'QRhiVulkanRenderPassNativeHandles':
          '_q_rhi_vulkan_render_pass_native_handles',
      'QRhiVulkanQueueSubmitParams': '_q_rhi_vulkan_queue_submit_params',
      'QRhiD3D11InitParams': '_q_rhi_d3_d11_init_params',
      'QRhiD3D11NativeHandles': '_q_rhi_d3_d11_native_handles',
      'QRhiD3D12InitParams': '_q_rhi_d3_d12_init_params',
      'QRhiD3D12NativeHandles': '_q_rhi_d3_d12_native_handles',
      'QRhiD3D12CommandBufferNativeHandles':
          '_q_rhi_d3_d12_command_buffer_native_handles',
      'QRhiMetalInitParams': '_q_rhi_metal_init_params',
      'QRhiMetalNativeHandles': '_q_rhi_metal_native_handles',
      'QRhiMetalCommandBufferNativeHandles':
          '_q_rhi_metal_command_buffer_native_handles',
      'QRhiAdapter': '_q_rhi_adapter',
      'QPointingDeviceUniqueId': '_q_pointing_device_unique_id',
      'QResizeEvent': '_q_resize_event',
      'QScrollEvent': '_q_scroll_event',
      'QScrollPrepareEvent': '_q_scroll_prepare_event',
      'QShowEvent': '_q_show_event',
      'QStatusTipEvent': '_q_status_tip_event',
      'QStyleHints': '_q_style_hints',
      'QSurface': '_q_surface',
      'QToolBarChangeEvent': '_q_tool_bar_change_event',
      'QUndoStack': '_q_undo_stack',
      'QUtiMimeConverter': '_q_uti_mime_converter',
      'QValidator': '_q_validator',
      'QWhatsThisClickedEvent': '_q_whats_this_clicked_event',
      'QWindowStateChangeEvent': '_q_window_state_change_event',
      'QWindowsMimeConverter': '_q_windows_mime_converter',
      'QTransform': '_q_transform',
      'QFont': '_q_font',
      'QRegion': '_q_region',
      'QFontInfo': '_q_font_info',
      'QFontDatabase': '_q_font_database',
      'QImageIOHandler': '_q_image_i_o_handler',
      'QImageReader': '_q_image_reader',
      'QPaintDevice': '_q_paint_device',
      'QImage': '_q_image',
      'QBrush': '_q_brush',
      'QImageWriter': '_q_image_writer',
      'QPainterPath': '_q_painter_path',
      'QPen': '_q_pen',
      'QRawFont': '_q_raw_font',
      'QGlyphRun': '_q_glyph_run',
      'QStaticText': '_q_static_text',
      'QPicture': '_q_picture',
      'QPixmap': '_q_pixmap',
      'QBitmap': '_q_bitmap',
      'QPainter': '_q_painter',
      'QConicalGradient': '_q_conical_gradient',
      'QDoubleValidator': '_q_double_validator',
      'QDragMoveEvent': '_q_drag_move_event',
      'QInputEvent': '_q_input_event',
      'QIntValidator': '_q_int_validator',
      'QLinearGradient': '_q_linear_gradient',
      'QPdfOutputIntent': '_q_pdf_output_intent',
      'QRadialGradient': '_q_radial_gradient',
      'QRegularExpressionValidator': '_q_regular_expression_validator',
      'QShortcut': '_q_shortcut',
      'QSurfaceFormat': '_q_surface_format',
      'QUndoGroup': '_q_undo_group',
      'QClipboard': '_q_clipboard',
      'QContextMenuEvent': '_q_context_menu_event',
      'QDrag': '_q_drag',
      'QDragEnterEvent': '_q_drag_enter_event',
      'QExposeEvent': '_q_expose_event',
      'QFileOpenEvent': '_q_file_open_event',
      'QFontMetrics': '_q_font_metrics',
      'QInputMethod': '_q_input_method',
      'QKeyEvent': '_q_key_event',
      'QVector4D': '_q_vector4_d',
      'QVector3D': '_q_vector3_d',
      'QQuaternion': '_q_quaternion',
      'QMatrix4x4': '_q_matrix4x4',
      'QVector2D': '_q_vector2_d',
      'QMovie': '_q_movie',
      'QPagedPaintDevice': '_q_paged_paint_device',
      'QPaintEvent': '_q_paint_event',
      'QPainterPathStroker': '_q_painter_path_stroker',
      'QPainterStateGuard': '_q_painter_state_guard',
      'QPalette': '_q_palette',
      'QPixmapCache': '_q_pixmap_cache',
      'QShortcutEvent': '_q_shortcut_event',
      'QTextFormat': '_q_text_format',
      'QEventPoint': '_q_event_point',
      'QPointerEvent': '_q_pointer_event',
      'QPointingDevice': '_q_pointing_device',
      'QTouchEvent': '_q_touch_event',
      'QFontMetricsF': '_q_font_metrics_f',
      'QPdfWriter': '_q_pdf_writer',
      'QTextBlockFormat': '_q_text_block_format',
      'QTextCharFormat': '_q_text_char_format',
      'QTextFrameFormat': '_q_text_frame_format',
      'QTextListFormat': '_q_text_list_format',
      'QSinglePointEvent': '_q_single_point_event',
      'QTextImageFormat': '_q_text_image_format',
      'QTextTableCellFormat': '_q_text_table_cell_format',
      'QTextTableFormat': '_q_text_table_format',
      'QAbstractFileIconProvider': '_q_abstract_file_icon_provider',
      'QTextDocument': '_q_text_document',
      'QTextBlock': '_q_text_block',
      'QTextInlineObject': '_q_text_inline_object',
      'QTextLayout': '_q_text_layout',
      'QTextEngine': '_q_text_engine',
      'QTextObject': '_q_text_object',
      'QTextFrame': '_q_text_frame',
      'QAbstractTextDocumentLayout': '_q_abstract_text_document_layout',
      'QTextCursor': '_q_text_cursor',
      'QTextTable': '_q_text_table',
      'QTextDocumentFragment': '_q_text_document_fragment',
      'QEnterEvent': '_q_enter_event',
      'QHoverEvent': '_q_hover_event',
      'QMouseEvent': '_q_mouse_event',
      'QNativeGestureEvent': '_q_native_gesture_event',
      'QPaintEngine': '_q_paint_engine',
      'QTabletEvent': '_q_tablet_event',
      'QWheelEvent': '_q_wheel_event',
      'QAccessibleInterface': '_q_accessible_interface',
      'QAccessible': '_q_accessible',
      'QAccessibleEvent': '_q_accessible_event',
      'QScreen': '_q_screen',
      'QCursor': '_q_cursor',
      'QWindow': '_q_window',
      'QIcon': '_q_icon',
      'QIconEngine': '_q_icon_engine',
      'QVulkanFunctions': '_q_vulkan_functions',
      'QVulkanDeviceFunctions': '_q_vulkan_device_functions',
      'QVulkanInstance': '_q_vulkan_instance',
      'QFileSystemModel': '_q_file_system_model',
      'QSyntaxHighlighter': '_q_syntax_highlighter',
      'QTextDocumentWriter': '_q_text_document_writer',
      'QTextFragment': '_q_text_fragment',
      'QTextLine': '_q_text_line',
      'QTextObjectInterface': '_q_text_object_interface',
      'QTextTableCell': '_q_text_table_cell',
      'QAccessibleAnnouncementEvent': '_q_accessible_announcement_event',
      'QAccessibleAttributesInterface': '_q_accessible_attributes_interface',
      'QAccessibleBridge': '_q_accessible_bridge',
      'QAccessibleObject': '_q_accessible_object',
      'QAccessibleSelectionInterface': '_q_accessible_selection_interface',
      'QAccessibleStateChangeEvent': '_q_accessible_state_change_event',
      'QAccessibleTableModelChangeEvent':
          '_q_accessible_table_model_change_event',
      'QAccessibleTextCursorEvent': '_q_accessible_text_cursor_event',
      'QAccessibleTextInterface': '_q_accessible_text_interface',
      'QAccessibleValueChangeEvent': '_q_accessible_value_change_event',
      'QAction': '_q_action',
      'QActionGroup': '_q_action_group',
      'QBackingStore': '_q_backing_store',
      'QChildWindowEvent': '_q_child_window_event',
      'QOffscreenSurface': '_q_offscreen_surface',
      'QOpenGLContext': '_q_open_g_l_context',
      'QScreenOrientationChangeEvent': '_q_screen_orientation_change_event',
      'QStandardItem': '_q_standard_item',
      'QStandardItemModel': '_q_standard_item_model',
      'QTextBlockGroup': '_q_text_block_group',
      'QVulkanWindow': '_q_vulkan_window',
      'QAccessibleApplication': '_q_accessible_application',
      'QAccessibleTableInterface': '_q_accessible_table_interface',
      'QAccessibleTextInsertEvent': '_q_accessible_text_insert_event',
      'QAccessibleTextRemoveEvent': '_q_accessible_text_remove_event',
      'QAccessibleTextSelectionEvent': '_q_accessible_text_selection_event',
      'QAccessibleTextUpdateEvent': '_q_accessible_text_update_event',
      'QActionEvent': '_q_action_event',
      'QOpenGLFunctionsPrivate': '_q_open_g_l_functions_private',
      'QPaintDeviceWindow': '_q_paint_device_window',
      'QTextList': '_q_text_list',
      'QOpenGLExtraFunctionsPrivate': '_q_open_g_l_extra_functions_private',
      'QOpenGLFunctions': '_q_open_g_l_functions',
      'QRasterWindow': '_q_raster_window',
      'QOpenGLExtraFunctions': '_q_open_g_l_extra_functions',
      'QGuiApplication': '_q_gui_application',
      'QSessionManager': '_q_session_manager',
      'QWindowList': '_q_window',
      'qRgb': '_q_rgb',
      'qRgba': '_q_rgba',
      'qRed': '_q_red',
      'qGreen': '_q_green',
      'qBlue': '_q_blue',
      'qAlpha': '_q_alpha',
      'qGray': '_q_gray',
      'qIsGray': '_q_is_gray',
      'qPremultiply': '_q_premultiply',
      'qUnpremultiply': '_q_unpremultiply',
      'qRgba64': '_q_rgba64_function',
      'qPixelFormatRgba': '_q_pixel_format_rgba',
      'qPixelFormatGrayscale': '_q_pixel_format_grayscale',
      'qPixelFormatAlpha': '_q_pixel_format_alpha',
      'qPixelFormatCmyk': '_q_pixel_format_cmyk',
      'qPixelFormatHsl': '_q_pixel_format_hsl',
      'qPixelFormatHsv': '_q_pixel_format_hsv',
      'qPixelFormatYuv': '_q_pixel_format_yuv',
      'qFuzzyCompare': '_q_fuzzy_compare',
      'qAccessibleRoleString': '_q_accessible_role_string',
      'qAccessibleEventString': '_q_accessible_event_string',
      'qAccessibleLocalizedActionDescription':
          '_q_accessible_localized_action_description',
      'qt_set_sequence_auto_mnemonic': '_qt_set_sequence_auto_mnemonic',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = (
      'QColorConstants',
      'QNativeInterface',
      'QTest',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_abstract_text_document_layout',
       'QAbstractTextDocumentLayout.PaintContext'):
          'QAbstractTextDocumentLayout.PaintContext',
      ('_q_abstract_text_document_layout',
       'QAbstractTextDocumentLayout.Selection'):
          'QAbstractTextDocumentLayout.Selection',
      ('_q_accessible',
       'QAccessible.ActivationObserver'):
          'QAccessible.ActivationObserver',
      ('_q_accessible', 'QAccessible.State'): 'QAccessible.State',
      ('_q_color_space',
       'QColorSpace.PrimaryPoints'):
          'QColorSpace.PrimaryPoints',
      ('_q_font', 'QFont.Tag'): 'QFont.Tag',
      ('_q_gradient', 'QGradient.QGradientData'): 'QGradient.QGradientData',
      ('_q_icon_engine',
       'QIconEngine.ScaledPixmapArgument'):
          'QIconEngine.ScaledPixmapArgument',
      ('_q_input_method_event',
       'QInputMethodEvent.Attribute'):
          'QInputMethodEvent.Attribute',
      ('_q_open_g_l_extra_functions_private',
       'QOpenGLExtraFunctionsPrivate.Functions'):
          'QOpenGLExtraFunctionsPrivate.Functions',
      ('_q_open_g_l_functions_private',
       'QOpenGLFunctionsPrivate.Functions'):
          'QOpenGLFunctionsPrivate.Functions',
      ('_q_page_ranges', 'QPageRanges.Range'): 'QPageRanges.Range',
      ('_q_painter', 'QPainter.PixmapFragment'): 'QPainter.PixmapFragment',
      ('_q_painter_path', 'QPainterPath.Element'): 'QPainterPath.Element',
      ('_q_pixmap_cache', 'QPixmapCache.Key'): 'QPixmapCache.Key',
      ('_q_platform_screen', 'QPlatformScreen.Mode'): 'QPlatformScreen.Mode',
      ('_q_quaternion', 'QQuaternion.Axes'): 'QQuaternion.Axes',
      ('_q_quaternion', 'QQuaternion.Axis'): 'QQuaternion.Axis',
      ('_q_rhi_buffer',
       'QRhiBuffer.NativeBuffer'):
          'QRhiBuffer.NativeBuffer',
      ('_q_rhi_graphics_pipeline',
       'QRhiGraphicsPipeline.StencilOpState'):
          'QRhiGraphicsPipeline.StencilOpState',
      ('_q_rhi_graphics_pipeline',
       'QRhiGraphicsPipeline.TargetBlend'):
          'QRhiGraphicsPipeline.TargetBlend',
      ('_q_rhi_render_buffer',
       'QRhiRenderBuffer.NativeRenderBuffer'):
          'QRhiRenderBuffer.NativeRenderBuffer',
      ('_q_rhi_shading_rate_map',
       'QRhiShadingRateMap.NativeShadingRateMap'):
          'QRhiShadingRateMap.NativeShadingRateMap',
      ('_q_rhi_texture',
       'QRhiTexture.NativeTexture'):
          'QRhiTexture.NativeTexture',
      ('_q_rhi_texture', 'QRhiTexture.ViewFormat'): 'QRhiTexture.ViewFormat',
      ('_q_shader', 'QShader.NativeShaderInfo'): 'QShader.NativeShaderInfo',
      ('_q_shader',
       'QShader.SeparateToCombinedImageSamplerMapping'):
          'QShader.SeparateToCombinedImageSamplerMapping',
      ('_q_shader_description',
       'QShaderDescription.BlockVariable'):
          'QShaderDescription.BlockVariable',
      ('_q_shader_description',
       'QShaderDescription.BuiltinVariable'):
          'QShaderDescription.BuiltinVariable',
      ('_q_shader_description',
       'QShaderDescription.InOutVariable'):
          'QShaderDescription.InOutVariable',
      ('_q_shader_description',
       'QShaderDescription.PushConstantBlock'):
          'QShaderDescription.PushConstantBlock',
      ('_q_shader_description',
       'QShaderDescription.StorageBlock'):
          'QShaderDescription.StorageBlock',
      ('_q_shader_description',
       'QShaderDescription.UniformBlock'):
          'QShaderDescription.UniformBlock',
      ('_q_text_block', 'QTextBlock.iterator'): 'QTextBlock.iterator',
      ('_q_text_frame', 'QTextFrame.iterator'): 'QTextFrame.iterator',
      ('_q_text_layout',
       'QTextLayout.FormatRange'):
          'QTextLayout.FormatRange',
      ('_q_text_option', 'QTextOption.Tab'): 'QTextOption.Tab',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtGui import QMatrix3x3'. Python calls this for a name
    the package does not hold yet. A class is brought in with its file, which
    brings in the files that class needs and no others. A namespace is a
    package of its own. A member of an enumerating class is taken from that
    class: C++ has it as a name of the package itself. What this gives is
    kept here for the next time.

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
