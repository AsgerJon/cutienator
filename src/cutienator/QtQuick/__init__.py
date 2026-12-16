"""
The 'cutienator.QtQuick' package provides the cute classes of the part
of Qt named QtQuick, under the name PySide6 has for it.

  from cutienator.QtQuick import QSGMaterialType, QSGNode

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
    'QSGMaterialType',
    'QSGNode',
    'QSGOpacityNode',
    'QSGRenderNode',
    'QSGRootNode',
    'QQuickGraphicsConfiguration',
    'QSGGeometry',
    'QQuickCloseEvent',
    'QQuickGradientStop',
    'QQuickGradient',
    'QQuickImageResponse',
    'QQuickItemGrabResult',
    'QSGTextureProvider',
    'QQuickImageProvider',
    'QQuickAsyncImageProvider',
    'QSGBasicGeometryNode',
    'QSGClipNode',
    'QSGTransformNode',
    'QQuickGraphicsDevice',
    'QQuickRenderTarget',
    'QSGTexture',
    'QQuickItem',
    'QQuickWindow',
    'QQuickRenderControl',
    'QQuickTransform',
    'QSGRendererInterface',
    'QSGDynamicTexture',
    'QSGTextNode',
    'QQuickFramebufferObject',
    'QQuickRhiItem',
    'QQuickTextDocument',
    'QQuickTextureFactory',
    'QQuickView',
    'QSGMaterial',
    'QQuickPaintedItem',
    'QQuickRhiItemRenderer',
    'QSGFlatColorMaterial',
    'QSGGeometryNode',
    'QSGMaterialShader',
    'QSGOpaqueTextureMaterial',
    'QSGVertexColorMaterial',
    'QSGImageNode',
    'QSGNinePatchNode',
    'QSGNodeVisitor',
    'QSGRectangleNode',
    'QSGSimpleRectNode',
    'QSGSimpleTextureNode',
    'QSGTextureMaterial',
    'QNativeInterface',
    'QQuickOpenGLUtils',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_s_g_material_type import QSGMaterialType
  from ._q_s_g_node import QSGNode
  from ._q_s_g_opacity_node import QSGOpacityNode
  from ._q_s_g_render_node import QSGRenderNode
  from ._q_s_g_root_node import QSGRootNode
  from ._q_quick_graphics_configuration import QQuickGraphicsConfiguration
  from ._q_s_g_geometry import QSGGeometry
  from ._q_quick_close_event import QQuickCloseEvent
  from ._q_quick_gradient_stop import QQuickGradientStop
  from ._q_quick_gradient import QQuickGradient
  from ._q_quick_image_response import QQuickImageResponse
  from ._q_quick_item_grab_result import QQuickItemGrabResult
  from ._q_s_g_texture_provider import QSGTextureProvider
  from ._q_quick_image_provider import QQuickImageProvider
  from ._q_quick_async_image_provider import QQuickAsyncImageProvider
  from ._q_s_g_basic_geometry_node import QSGBasicGeometryNode
  from ._q_s_g_clip_node import QSGClipNode
  from ._q_s_g_transform_node import QSGTransformNode
  from ._q_quick_graphics_device import QQuickGraphicsDevice
  from ._q_quick_render_target import QQuickRenderTarget
  from ._q_s_g_texture import QSGTexture
  from ._q_quick_item import QQuickItem
  from ._q_quick_window import QQuickWindow
  from ._q_quick_render_control import QQuickRenderControl
  from ._q_quick_transform import QQuickTransform
  from ._q_s_g_renderer_interface import QSGRendererInterface
  from ._q_s_g_dynamic_texture import QSGDynamicTexture
  from ._q_s_g_text_node import QSGTextNode
  from ._q_quick_framebuffer_object import QQuickFramebufferObject
  from ._q_quick_rhi_item import QQuickRhiItem
  from ._q_quick_text_document import QQuickTextDocument
  from ._q_quick_texture_factory import QQuickTextureFactory
  from ._q_quick_view import QQuickView
  from ._q_s_g_material import QSGMaterial
  from ._q_quick_painted_item import QQuickPaintedItem
  from ._q_quick_rhi_item_renderer import QQuickRhiItemRenderer
  from ._q_s_g_flat_color_material import QSGFlatColorMaterial
  from ._q_s_g_geometry_node import QSGGeometryNode
  from ._q_s_g_material_shader import QSGMaterialShader
  from ._q_s_g_opaque_texture_material import QSGOpaqueTextureMaterial
  from ._q_s_g_vertex_color_material import QSGVertexColorMaterial
  from ._q_s_g_image_node import QSGImageNode
  from ._q_s_g_nine_patch_node import QSGNinePatchNode
  from ._q_s_g_node_visitor import QSGNodeVisitor
  from ._q_s_g_rectangle_node import QSGRectangleNode
  from ._q_s_g_simple_rect_node import QSGSimpleRectNode
  from ._q_s_g_simple_texture_node import QSGSimpleTextureNode
  from ._q_s_g_texture_material import QSGTextureMaterial
  from . import QNativeInterface
  from . import QQuickOpenGLUtils
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QSGMaterialType': '_q_s_g_material_type',
      'QSGNode': '_q_s_g_node',
      'QSGOpacityNode': '_q_s_g_opacity_node',
      'QSGRenderNode': '_q_s_g_render_node',
      'QSGRootNode': '_q_s_g_root_node',
      'QQuickGraphicsConfiguration': '_q_quick_graphics_configuration',
      'QSGGeometry': '_q_s_g_geometry',
      'QQuickCloseEvent': '_q_quick_close_event',
      'QQuickGradientStop': '_q_quick_gradient_stop',
      'QQuickGradient': '_q_quick_gradient',
      'QQuickImageResponse': '_q_quick_image_response',
      'QQuickItemGrabResult': '_q_quick_item_grab_result',
      'QSGTextureProvider': '_q_s_g_texture_provider',
      'QQuickImageProvider': '_q_quick_image_provider',
      'QQuickAsyncImageProvider': '_q_quick_async_image_provider',
      'QSGBasicGeometryNode': '_q_s_g_basic_geometry_node',
      'QSGClipNode': '_q_s_g_clip_node',
      'QSGTransformNode': '_q_s_g_transform_node',
      'QQuickGraphicsDevice': '_q_quick_graphics_device',
      'QQuickRenderTarget': '_q_quick_render_target',
      'QSGTexture': '_q_s_g_texture',
      'QQuickItem': '_q_quick_item',
      'QQuickWindow': '_q_quick_window',
      'QQuickRenderControl': '_q_quick_render_control',
      'QQuickTransform': '_q_quick_transform',
      'QSGRendererInterface': '_q_s_g_renderer_interface',
      'QSGDynamicTexture': '_q_s_g_dynamic_texture',
      'QSGTextNode': '_q_s_g_text_node',
      'QQuickFramebufferObject': '_q_quick_framebuffer_object',
      'QQuickRhiItem': '_q_quick_rhi_item',
      'QQuickTextDocument': '_q_quick_text_document',
      'QQuickTextureFactory': '_q_quick_texture_factory',
      'QQuickView': '_q_quick_view',
      'QSGMaterial': '_q_s_g_material',
      'QQuickPaintedItem': '_q_quick_painted_item',
      'QQuickRhiItemRenderer': '_q_quick_rhi_item_renderer',
      'QSGFlatColorMaterial': '_q_s_g_flat_color_material',
      'QSGGeometryNode': '_q_s_g_geometry_node',
      'QSGMaterialShader': '_q_s_g_material_shader',
      'QSGOpaqueTextureMaterial': '_q_s_g_opaque_texture_material',
      'QSGVertexColorMaterial': '_q_s_g_vertex_color_material',
      'QSGImageNode': '_q_s_g_image_node',
      'QSGNinePatchNode': '_q_s_g_nine_patch_node',
      'QSGNodeVisitor': '_q_s_g_node_visitor',
      'QSGRectangleNode': '_q_s_g_rectangle_node',
      'QSGSimpleRectNode': '_q_s_g_simple_rect_node',
      'QSGSimpleTextureNode': '_q_s_g_simple_texture_node',
      'QSGTextureMaterial': '_q_s_g_texture_material',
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
      'QNativeInterface',
      'QQuickOpenGLUtils',
  )
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_q_quick_framebuffer_object',
       'QQuickFramebufferObject.Renderer'):
          'QQuickFramebufferObject.Renderer',
      ('_q_quick_item',
       'QQuickItem.ItemChangeData'):
          'QQuickItem.ItemChangeData',
      ('_q_quick_item',
       'QQuickItem.UpdatePaintNodeData'):
          'QQuickItem.UpdatePaintNodeData',
      ('_q_quick_window',
       'QQuickWindow.GraphicsStateInfo'):
          'QQuickWindow.GraphicsStateInfo',
      ('_q_s_g_geometry', 'QSGGeometry.Attribute'): 'QSGGeometry.Attribute',
      ('_q_s_g_geometry',
       'QSGGeometry.AttributeSet'):
          'QSGGeometry.AttributeSet',
      ('_q_s_g_geometry',
       'QSGGeometry.ColoredPoint2D'):
          'QSGGeometry.ColoredPoint2D',
      ('_q_s_g_geometry', 'QSGGeometry.Point2D'): 'QSGGeometry.Point2D',
      ('_q_s_g_geometry',
       'QSGGeometry.TexturedPoint2D'):
          'QSGGeometry.TexturedPoint2D',
      ('_q_s_g_material_shader',
       'QSGMaterialShader.GraphicsPipelineState'):
          'QSGMaterialShader.GraphicsPipelineState',
      ('_q_s_g_material_shader',
       'QSGMaterialShader.RenderState'):
          'QSGMaterialShader.RenderState',
      ('_q_s_g_render_node',
       'QSGRenderNode.RenderState'):
          'QSGRenderNode.RenderState',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtQuick import QSGMaterialType'. Python calls this for a
    name the package does not hold yet. A class is brought in with its file,
    which brings in the files that class needs and no others. A namespace is
    a package of its own. A member of an enumerating class is taken from that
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
