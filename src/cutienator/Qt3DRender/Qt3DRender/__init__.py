"""
The namespace 'Qt3DRender' of Qt, a package of 'cutienator.Qt3DRender':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.Qt3DRender import Qt3DRender
  Qt3DRender.QTextureData

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from .._qt3_d_render import Qt3DRender as _Enums

#  The enums of the namespace, and the names of their
#  members, as names of the package itself, where C++ has
#  them: 'Qt.AlignLeft'.
globals().update({
    name: value for name, value in _Enums.__dict__.items()
    if not name.startswith('_')})

__all__ = (
    'QTextureData',
    'QTextureDataUpdate',
    'QTextureImageDataGenerator',
    'PropertyReaderInterface',
    'QGraphicsApiFilter',
    'QRenderCapabilities',
    'QRenderCaptureReply',
    'QStencilOperationArguments',
    'QStencilTestArguments',
    'QTextureWrapMode',
    'QAbstractTexture',
    'QAbstractTextureImage',
    'QEffect',
    'QFilterKey',
    'QFrameGraphNode',
    'QParameter',
    'QPickingSettings',
    'QRenderAspect',
    'QRenderPass',
    'QRenderState',
    'QRenderTargetOutput',
    'QShaderProgram',
    'QTechnique',
    'QAbstractLight',
    'QAbstractRayCaster',
    'QAlphaCoverage',
    'QAlphaTest',
    'QBlendEquation',
    'QBlendEquationArguments',
    'QBlitFramebuffer',
    'QBufferCapture',
    'QCameraSelector',
    'QClearBuffers',
    'QColorMask',
    'QComputeCommand',
    'QCullFace',
    'QDebugOverlay',
    'QDepthRange',
    'QDepthTest',
    'QDispatchCompute',
    'QDithering',
    'QEnvironmentLight',
    'QFrontFace',
    'QFrustumCulling',
    'QLayer',
    'QLayerFilter',
    'QLineWidth',
    'QMaterial',
    'QMemoryBarrier',
    'QMultiSampleAntiAliasing',
    'QNoDepthMask',
    'QNoDraw',
    'QNoPicking',
    'QPaintedTextureImage',
    'QPointSize',
    'QPolygonOffset',
    'QProximityFilter',
    'QRasterMode',
    'QRenderCapture',
    'QRenderPassFilter',
    'QRenderSettings',
    'QRenderStateSet',
    'QRenderSurfaceSelector',
    'QRenderTarget',
    'QRenderTargetSelector',
    'QSceneLoader',
    'QScissorTest',
    'QSeamlessCubemap',
    'QSetFence',
    'QShaderData',
    'QShaderImage',
    'QShaderProgramBuilder',
    'QSharedGLTexture',
    'QSortPolicy',
    'QStencilMask',
    'QStencilOperation',
    'QStencilTest',
    'QSubtreeEnabler',
    'QTechniqueFilter',
    'QTexture1D',
    'QTexture1DArray',
    'QTexture2D',
    'QTexture2DArray',
    'QTexture2DMultisample',
    'QTexture2DMultisampleArray',
    'QTexture3D',
    'QTextureBuffer',
    'QTextureCubeMap',
    'QTextureCubeMapArray',
    'QTextureImage',
    'QTextureLoader',
    'QTextureRectangle',
    'QViewport',
    'QWaitFence',
    'QCamera',
    'QCameraLens',
    'QClipPlane',
    'QDirectionalLight',
    'QLevelOfDetailBoundingSphere',
    'QPickEvent',
    'QPointLight',
    'QRayCaster',
    'QRayCasterHit',
    'QScreenRayCaster',
    'QSpotLight',
    'QTextureImageData',
    'QGeometryRenderer',
    'QObjectPicker',
    'QPickLineEvent',
    'QPickPointEvent',
    'QPickTriangleEvent',
    'QPickingProxy',
    'QMesh',
    'QLevelOfDetail',
    'QLevelOfDetailSwitch',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._qt3_d_render__q_texture_data import QTextureData
  from .._qt3_d_render__q_texture_data_update import QTextureDataUpdate
  from .._qt3_d_render__q_texture_image_data_generator import QTextureImageDataGenerator
  from .._qt3_d_render__property_reader_interface import PropertyReaderInterface
  from .._qt3_d_render__q_graphics_api_filter import QGraphicsApiFilter
  from .._qt3_d_render__q_render_capabilities import QRenderCapabilities
  from .._qt3_d_render__q_render_capture_reply import QRenderCaptureReply
  from .._qt3_d_render__q_stencil_operation_arguments import QStencilOperationArguments
  from .._qt3_d_render__q_stencil_test_arguments import QStencilTestArguments
  from .._qt3_d_render__q_texture_wrap_mode import QTextureWrapMode
  from .._qt3_d_render__q_abstract_texture import QAbstractTexture
  from .._qt3_d_render__q_abstract_texture_image import QAbstractTextureImage
  from .._qt3_d_render__q_effect import QEffect
  from .._qt3_d_render__q_filter_key import QFilterKey
  from .._qt3_d_render__q_frame_graph_node import QFrameGraphNode
  from .._qt3_d_render__q_parameter import QParameter
  from .._qt3_d_render__q_picking_settings import QPickingSettings
  from .._qt3_d_render__q_render_aspect import QRenderAspect
  from .._qt3_d_render__q_render_pass import QRenderPass
  from .._qt3_d_render__q_render_state import QRenderState
  from .._qt3_d_render__q_render_target_output import QRenderTargetOutput
  from .._qt3_d_render__q_shader_program import QShaderProgram
  from .._qt3_d_render__q_technique import QTechnique
  from .._qt3_d_render__q_abstract_light import QAbstractLight
  from .._qt3_d_render__q_abstract_ray_caster import QAbstractRayCaster
  from .._qt3_d_render__q_alpha_coverage import QAlphaCoverage
  from .._qt3_d_render__q_alpha_test import QAlphaTest
  from .._qt3_d_render__q_blend_equation import QBlendEquation
  from .._qt3_d_render__q_blend_equation_arguments import QBlendEquationArguments
  from .._qt3_d_render__q_blit_framebuffer import QBlitFramebuffer
  from .._qt3_d_render__q_buffer_capture import QBufferCapture
  from .._qt3_d_render__q_camera_selector import QCameraSelector
  from .._qt3_d_render__q_clear_buffers import QClearBuffers
  from .._qt3_d_render__q_color_mask import QColorMask
  from .._qt3_d_render__q_compute_command import QComputeCommand
  from .._qt3_d_render__q_cull_face import QCullFace
  from .._qt3_d_render__q_debug_overlay import QDebugOverlay
  from .._qt3_d_render__q_depth_range import QDepthRange
  from .._qt3_d_render__q_depth_test import QDepthTest
  from .._qt3_d_render__q_dispatch_compute import QDispatchCompute
  from .._qt3_d_render__q_dithering import QDithering
  from .._qt3_d_render__q_environment_light import QEnvironmentLight
  from .._qt3_d_render__q_front_face import QFrontFace
  from .._qt3_d_render__q_frustum_culling import QFrustumCulling
  from .._qt3_d_render__q_layer import QLayer
  from .._qt3_d_render__q_layer_filter import QLayerFilter
  from .._qt3_d_render__q_line_width import QLineWidth
  from .._qt3_d_render__q_material import QMaterial
  from .._qt3_d_render__q_memory_barrier import QMemoryBarrier
  from .._qt3_d_render__q_multi_sample_anti_aliasing import QMultiSampleAntiAliasing
  from .._qt3_d_render__q_no_depth_mask import QNoDepthMask
  from .._qt3_d_render__q_no_draw import QNoDraw
  from .._qt3_d_render__q_no_picking import QNoPicking
  from .._qt3_d_render__q_painted_texture_image import QPaintedTextureImage
  from .._qt3_d_render__q_point_size import QPointSize
  from .._qt3_d_render__q_polygon_offset import QPolygonOffset
  from .._qt3_d_render__q_proximity_filter import QProximityFilter
  from .._qt3_d_render__q_raster_mode import QRasterMode
  from .._qt3_d_render__q_render_capture import QRenderCapture
  from .._qt3_d_render__q_render_pass_filter import QRenderPassFilter
  from .._qt3_d_render__q_render_settings import QRenderSettings
  from .._qt3_d_render__q_render_state_set import QRenderStateSet
  from .._qt3_d_render__q_render_surface_selector import QRenderSurfaceSelector
  from .._qt3_d_render__q_render_target import QRenderTarget
  from .._qt3_d_render__q_render_target_selector import QRenderTargetSelector
  from .._qt3_d_render__q_scene_loader import QSceneLoader
  from .._qt3_d_render__q_scissor_test import QScissorTest
  from .._qt3_d_render__q_seamless_cubemap import QSeamlessCubemap
  from .._qt3_d_render__q_set_fence import QSetFence
  from .._qt3_d_render__q_shader_data import QShaderData
  from .._qt3_d_render__q_shader_image import QShaderImage
  from .._qt3_d_render__q_shader_program_builder import QShaderProgramBuilder
  from .._qt3_d_render__q_shared_g_l_texture import QSharedGLTexture
  from .._qt3_d_render__q_sort_policy import QSortPolicy
  from .._qt3_d_render__q_stencil_mask import QStencilMask
  from .._qt3_d_render__q_stencil_operation import QStencilOperation
  from .._qt3_d_render__q_stencil_test import QStencilTest
  from .._qt3_d_render__q_subtree_enabler import QSubtreeEnabler
  from .._qt3_d_render__q_technique_filter import QTechniqueFilter
  from .._qt3_d_render__q_texture1_d import QTexture1D
  from .._qt3_d_render__q_texture1_d_array import QTexture1DArray
  from .._qt3_d_render__q_texture2_d import QTexture2D
  from .._qt3_d_render__q_texture2_d_array import QTexture2DArray
  from .._qt3_d_render__q_texture2_d_multisample import QTexture2DMultisample
  from .._qt3_d_render__q_texture2_d_multisample_array import QTexture2DMultisampleArray
  from .._qt3_d_render__q_texture3_d import QTexture3D
  from .._qt3_d_render__q_texture_buffer import QTextureBuffer
  from .._qt3_d_render__q_texture_cube_map import QTextureCubeMap
  from .._qt3_d_render__q_texture_cube_map_array import QTextureCubeMapArray
  from .._qt3_d_render__q_texture_image import QTextureImage
  from .._qt3_d_render__q_texture_loader import QTextureLoader
  from .._qt3_d_render__q_texture_rectangle import QTextureRectangle
  from .._qt3_d_render__q_viewport import QViewport
  from .._qt3_d_render__q_wait_fence import QWaitFence
  from .._qt3_d_render__q_camera import QCamera
  from .._qt3_d_render__q_camera_lens import QCameraLens
  from .._qt3_d_render__q_clip_plane import QClipPlane
  from .._qt3_d_render__q_directional_light import QDirectionalLight
  from .._qt3_d_render__q_level_of_detail_bounding_sphere import QLevelOfDetailBoundingSphere
  from .._qt3_d_render__q_pick_event import QPickEvent
  from .._qt3_d_render__q_point_light import QPointLight
  from .._qt3_d_render__q_ray_caster import QRayCaster
  from .._qt3_d_render__q_ray_caster_hit import QRayCasterHit
  from .._qt3_d_render__q_screen_ray_caster import QScreenRayCaster
  from .._qt3_d_render__q_spot_light import QSpotLight
  from .._qt3_d_render__q_texture_image_data import QTextureImageData
  from .._qt3_d_render__q_geometry_renderer import QGeometryRenderer
  from .._qt3_d_render__q_object_picker import QObjectPicker
  from .._qt3_d_render__q_pick_line_event import QPickLineEvent
  from .._qt3_d_render__q_pick_point_event import QPickPointEvent
  from .._qt3_d_render__q_pick_triangle_event import QPickTriangleEvent
  from .._qt3_d_render__q_picking_proxy import QPickingProxy
  from .._qt3_d_render__q_mesh import QMesh
  from .._qt3_d_render__q_level_of_detail import QLevelOfDetail
  from .._qt3_d_render__q_level_of_detail_switch import QLevelOfDetailSwitch
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'QTextureData': '_qt3_d_render__q_texture_data',
      'QTextureDataUpdate': '_qt3_d_render__q_texture_data_update',
      'QTextureImageDataGenerator': '_qt3_d_render__q_texture_image_data_generator',
      'PropertyReaderInterface': '_qt3_d_render__property_reader_interface',
      'QGraphicsApiFilter': '_qt3_d_render__q_graphics_api_filter',
      'QRenderCapabilities': '_qt3_d_render__q_render_capabilities',
      'QRenderCaptureReply': '_qt3_d_render__q_render_capture_reply',
      'QStencilOperationArguments': '_qt3_d_render__q_stencil_operation_arguments',
      'QStencilTestArguments': '_qt3_d_render__q_stencil_test_arguments',
      'QTextureWrapMode': '_qt3_d_render__q_texture_wrap_mode',
      'QAbstractTexture': '_qt3_d_render__q_abstract_texture',
      'QAbstractTextureImage': '_qt3_d_render__q_abstract_texture_image',
      'QEffect': '_qt3_d_render__q_effect',
      'QFilterKey': '_qt3_d_render__q_filter_key',
      'QFrameGraphNode': '_qt3_d_render__q_frame_graph_node',
      'QParameter': '_qt3_d_render__q_parameter',
      'QPickingSettings': '_qt3_d_render__q_picking_settings',
      'QRenderAspect': '_qt3_d_render__q_render_aspect',
      'QRenderPass': '_qt3_d_render__q_render_pass',
      'QRenderState': '_qt3_d_render__q_render_state',
      'QRenderTargetOutput': '_qt3_d_render__q_render_target_output',
      'QShaderProgram': '_qt3_d_render__q_shader_program',
      'QTechnique': '_qt3_d_render__q_technique',
      'QAbstractLight': '_qt3_d_render__q_abstract_light',
      'QAbstractRayCaster': '_qt3_d_render__q_abstract_ray_caster',
      'QAlphaCoverage': '_qt3_d_render__q_alpha_coverage',
      'QAlphaTest': '_qt3_d_render__q_alpha_test',
      'QBlendEquation': '_qt3_d_render__q_blend_equation',
      'QBlendEquationArguments': '_qt3_d_render__q_blend_equation_arguments',
      'QBlitFramebuffer': '_qt3_d_render__q_blit_framebuffer',
      'QBufferCapture': '_qt3_d_render__q_buffer_capture',
      'QCameraSelector': '_qt3_d_render__q_camera_selector',
      'QClearBuffers': '_qt3_d_render__q_clear_buffers',
      'QColorMask': '_qt3_d_render__q_color_mask',
      'QComputeCommand': '_qt3_d_render__q_compute_command',
      'QCullFace': '_qt3_d_render__q_cull_face',
      'QDebugOverlay': '_qt3_d_render__q_debug_overlay',
      'QDepthRange': '_qt3_d_render__q_depth_range',
      'QDepthTest': '_qt3_d_render__q_depth_test',
      'QDispatchCompute': '_qt3_d_render__q_dispatch_compute',
      'QDithering': '_qt3_d_render__q_dithering',
      'QEnvironmentLight': '_qt3_d_render__q_environment_light',
      'QFrontFace': '_qt3_d_render__q_front_face',
      'QFrustumCulling': '_qt3_d_render__q_frustum_culling',
      'QLayer': '_qt3_d_render__q_layer',
      'QLayerFilter': '_qt3_d_render__q_layer_filter',
      'QLineWidth': '_qt3_d_render__q_line_width',
      'QMaterial': '_qt3_d_render__q_material',
      'QMemoryBarrier': '_qt3_d_render__q_memory_barrier',
      'QMultiSampleAntiAliasing': '_qt3_d_render__q_multi_sample_anti_aliasing',
      'QNoDepthMask': '_qt3_d_render__q_no_depth_mask',
      'QNoDraw': '_qt3_d_render__q_no_draw',
      'QNoPicking': '_qt3_d_render__q_no_picking',
      'QPaintedTextureImage': '_qt3_d_render__q_painted_texture_image',
      'QPointSize': '_qt3_d_render__q_point_size',
      'QPolygonOffset': '_qt3_d_render__q_polygon_offset',
      'QProximityFilter': '_qt3_d_render__q_proximity_filter',
      'QRasterMode': '_qt3_d_render__q_raster_mode',
      'QRenderCapture': '_qt3_d_render__q_render_capture',
      'QRenderPassFilter': '_qt3_d_render__q_render_pass_filter',
      'QRenderSettings': '_qt3_d_render__q_render_settings',
      'QRenderStateSet': '_qt3_d_render__q_render_state_set',
      'QRenderSurfaceSelector': '_qt3_d_render__q_render_surface_selector',
      'QRenderTarget': '_qt3_d_render__q_render_target',
      'QRenderTargetSelector': '_qt3_d_render__q_render_target_selector',
      'QSceneLoader': '_qt3_d_render__q_scene_loader',
      'QScissorTest': '_qt3_d_render__q_scissor_test',
      'QSeamlessCubemap': '_qt3_d_render__q_seamless_cubemap',
      'QSetFence': '_qt3_d_render__q_set_fence',
      'QShaderData': '_qt3_d_render__q_shader_data',
      'QShaderImage': '_qt3_d_render__q_shader_image',
      'QShaderProgramBuilder': '_qt3_d_render__q_shader_program_builder',
      'QSharedGLTexture': '_qt3_d_render__q_shared_g_l_texture',
      'QSortPolicy': '_qt3_d_render__q_sort_policy',
      'QStencilMask': '_qt3_d_render__q_stencil_mask',
      'QStencilOperation': '_qt3_d_render__q_stencil_operation',
      'QStencilTest': '_qt3_d_render__q_stencil_test',
      'QSubtreeEnabler': '_qt3_d_render__q_subtree_enabler',
      'QTechniqueFilter': '_qt3_d_render__q_technique_filter',
      'QTexture1D': '_qt3_d_render__q_texture1_d',
      'QTexture1DArray': '_qt3_d_render__q_texture1_d_array',
      'QTexture2D': '_qt3_d_render__q_texture2_d',
      'QTexture2DArray': '_qt3_d_render__q_texture2_d_array',
      'QTexture2DMultisample': '_qt3_d_render__q_texture2_d_multisample',
      'QTexture2DMultisampleArray': '_qt3_d_render__q_texture2_d_multisample_array',
      'QTexture3D': '_qt3_d_render__q_texture3_d',
      'QTextureBuffer': '_qt3_d_render__q_texture_buffer',
      'QTextureCubeMap': '_qt3_d_render__q_texture_cube_map',
      'QTextureCubeMapArray': '_qt3_d_render__q_texture_cube_map_array',
      'QTextureImage': '_qt3_d_render__q_texture_image',
      'QTextureLoader': '_qt3_d_render__q_texture_loader',
      'QTextureRectangle': '_qt3_d_render__q_texture_rectangle',
      'QViewport': '_qt3_d_render__q_viewport',
      'QWaitFence': '_qt3_d_render__q_wait_fence',
      'QCamera': '_qt3_d_render__q_camera',
      'QCameraLens': '_qt3_d_render__q_camera_lens',
      'QClipPlane': '_qt3_d_render__q_clip_plane',
      'QDirectionalLight': '_qt3_d_render__q_directional_light',
      'QLevelOfDetailBoundingSphere': '_qt3_d_render__q_level_of_detail_bounding_sphere',
      'QPickEvent': '_qt3_d_render__q_pick_event',
      'QPointLight': '_qt3_d_render__q_point_light',
      'QRayCaster': '_qt3_d_render__q_ray_caster',
      'QRayCasterHit': '_qt3_d_render__q_ray_caster_hit',
      'QScreenRayCaster': '_qt3_d_render__q_screen_ray_caster',
      'QSpotLight': '_qt3_d_render__q_spot_light',
      'QTextureImageData': '_qt3_d_render__q_texture_image_data',
      'QGeometryRenderer': '_qt3_d_render__q_geometry_renderer',
      'QObjectPicker': '_qt3_d_render__q_object_picker',
      'QPickLineEvent': '_qt3_d_render__q_pick_line_event',
      'QPickPointEvent': '_qt3_d_render__q_pick_point_event',
      'QPickTriangleEvent': '_qt3_d_render__q_pick_triangle_event',
      'QPickingProxy': '_qt3_d_render__q_picking_proxy',
      'QMesh': '_qt3_d_render__q_mesh',
      'QLevelOfDetail': '_qt3_d_render__q_level_of_detail',
      'QLevelOfDetailSwitch': '_qt3_d_render__q_level_of_detail_switch',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = (
      '...Qt3DQuickScene2D.Qt3DRender',
  )


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'Qt3DRender.QTextureData'. Python calls this for a name
    the package does not hold yet, and what it gives is kept here for the
    next time.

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
    return [*__all__, *(
        name for name in _Enums.__dict__ if not name.startswith('_'))]
