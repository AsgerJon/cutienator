"""
The 'cutienator.Qt3DRender' package provides the cute classes of the
part of Qt named Qt3DRender, under the name PySide6 has for it.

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
    'API',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_texture_data import QTextureData
  from ._q_texture_data_update import QTextureDataUpdate
  from ._q_texture_image_data_generator import QTextureImageDataGenerator
  from ._property_reader_interface import PropertyReaderInterface
  from ._q_graphics_api_filter import QGraphicsApiFilter
  from ._q_render_capabilities import QRenderCapabilities
  from ._q_render_capture_reply import QRenderCaptureReply
  from ._q_stencil_operation_arguments import QStencilOperationArguments
  from ._q_stencil_test_arguments import QStencilTestArguments
  from ._q_texture_wrap_mode import QTextureWrapMode
  from ._q_abstract_texture import QAbstractTexture
  from ._q_abstract_texture_image import QAbstractTextureImage
  from ._q_effect import QEffect
  from ._q_filter_key import QFilterKey
  from ._q_frame_graph_node import QFrameGraphNode
  from ._q_parameter import QParameter
  from ._q_picking_settings import QPickingSettings
  from ._q_render_aspect import QRenderAspect
  from ._q_render_pass import QRenderPass
  from ._q_render_state import QRenderState
  from ._q_render_target_output import QRenderTargetOutput
  from ._q_shader_program import QShaderProgram
  from ._q_technique import QTechnique
  from ._q_abstract_light import QAbstractLight
  from ._q_abstract_ray_caster import QAbstractRayCaster
  from ._q_alpha_coverage import QAlphaCoverage
  from ._q_alpha_test import QAlphaTest
  from ._q_blend_equation import QBlendEquation
  from ._q_blend_equation_arguments import QBlendEquationArguments
  from ._q_blit_framebuffer import QBlitFramebuffer
  from ._q_buffer_capture import QBufferCapture
  from ._q_camera_selector import QCameraSelector
  from ._q_clear_buffers import QClearBuffers
  from ._q_color_mask import QColorMask
  from ._q_compute_command import QComputeCommand
  from ._q_cull_face import QCullFace
  from ._q_debug_overlay import QDebugOverlay
  from ._q_depth_range import QDepthRange
  from ._q_depth_test import QDepthTest
  from ._q_dispatch_compute import QDispatchCompute
  from ._q_dithering import QDithering
  from ._q_environment_light import QEnvironmentLight
  from ._q_front_face import QFrontFace
  from ._q_frustum_culling import QFrustumCulling
  from ._q_layer import QLayer
  from ._q_layer_filter import QLayerFilter
  from ._q_line_width import QLineWidth
  from ._q_material import QMaterial
  from ._q_memory_barrier import QMemoryBarrier
  from ._q_multi_sample_anti_aliasing import QMultiSampleAntiAliasing
  from ._q_no_depth_mask import QNoDepthMask
  from ._q_no_draw import QNoDraw
  from ._q_no_picking import QNoPicking
  from ._q_painted_texture_image import QPaintedTextureImage
  from ._q_point_size import QPointSize
  from ._q_polygon_offset import QPolygonOffset
  from ._q_proximity_filter import QProximityFilter
  from ._q_raster_mode import QRasterMode
  from ._q_render_capture import QRenderCapture
  from ._q_render_pass_filter import QRenderPassFilter
  from ._q_render_settings import QRenderSettings
  from ._q_render_state_set import QRenderStateSet
  from ._q_render_surface_selector import QRenderSurfaceSelector
  from ._q_render_target import QRenderTarget
  from ._q_render_target_selector import QRenderTargetSelector
  from ._q_scene_loader import QSceneLoader
  from ._q_scissor_test import QScissorTest
  from ._q_seamless_cubemap import QSeamlessCubemap
  from ._q_set_fence import QSetFence
  from ._q_shader_data import QShaderData
  from ._q_shader_image import QShaderImage
  from ._q_shader_program_builder import QShaderProgramBuilder
  from ._q_shared_g_l_texture import QSharedGLTexture
  from ._q_sort_policy import QSortPolicy
  from ._q_stencil_mask import QStencilMask
  from ._q_stencil_operation import QStencilOperation
  from ._q_stencil_test import QStencilTest
  from ._q_subtree_enabler import QSubtreeEnabler
  from ._q_technique_filter import QTechniqueFilter
  from ._q_texture1_d import QTexture1D
  from ._q_texture1_d_array import QTexture1DArray
  from ._q_texture2_d import QTexture2D
  from ._q_texture2_d_array import QTexture2DArray
  from ._q_texture2_d_multisample import QTexture2DMultisample
  from ._q_texture2_d_multisample_array import QTexture2DMultisampleArray
  from ._q_texture3_d import QTexture3D
  from ._q_texture_buffer import QTextureBuffer
  from ._q_texture_cube_map import QTextureCubeMap
  from ._q_texture_cube_map_array import QTextureCubeMapArray
  from ._q_texture_image import QTextureImage
  from ._q_texture_loader import QTextureLoader
  from ._q_texture_rectangle import QTextureRectangle
  from ._q_viewport import QViewport
  from ._q_wait_fence import QWaitFence
  from ._q_camera import QCamera
  from ._q_camera_lens import QCameraLens
  from ._q_clip_plane import QClipPlane
  from ._q_directional_light import QDirectionalLight
  from ._q_level_of_detail_bounding_sphere import (
      QLevelOfDetailBoundingSphere)
  from ._q_pick_event import QPickEvent
  from ._q_point_light import QPointLight
  from ._q_ray_caster import QRayCaster
  from ._q_ray_caster_hit import QRayCasterHit
  from ._q_screen_ray_caster import QScreenRayCaster
  from ._q_spot_light import QSpotLight
  from ._q_texture_image_data import QTextureImageData
  from ._q_geometry_renderer import QGeometryRenderer
  from ._q_object_picker import QObjectPicker
  from ._q_pick_line_event import QPickLineEvent
  from ._q_pick_point_event import QPickPointEvent
  from ._q_pick_triangle_event import QPickTriangleEvent
  from ._q_picking_proxy import QPickingProxy
  from ._q_mesh import QMesh
  from ._q_level_of_detail import QLevelOfDetail
  from ._q_level_of_detail_switch import QLevelOfDetailSwitch
  from ._a_p_i import API
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'Qt3DRender'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QTextureData': '_q_texture_data',
      'QTextureDataUpdate': '_q_texture_data_update',
      'QTextureImageDataGenerator': '_q_texture_image_data_generator',
      'PropertyReaderInterface': '_property_reader_interface',
      'QGraphicsApiFilter': '_q_graphics_api_filter',
      'QRenderCapabilities': '_q_render_capabilities',
      'QRenderCaptureReply': '_q_render_capture_reply',
      'QStencilOperationArguments': '_q_stencil_operation_arguments',
      'QStencilTestArguments': '_q_stencil_test_arguments',
      'QTextureWrapMode': '_q_texture_wrap_mode',
      'QAbstractTexture': '_q_abstract_texture',
      'QAbstractTextureImage': '_q_abstract_texture_image',
      'QEffect': '_q_effect',
      'QFilterKey': '_q_filter_key',
      'QFrameGraphNode': '_q_frame_graph_node',
      'QParameter': '_q_parameter',
      'QPickingSettings': '_q_picking_settings',
      'QRenderAspect': '_q_render_aspect',
      'QRenderPass': '_q_render_pass',
      'QRenderState': '_q_render_state',
      'QRenderTargetOutput': '_q_render_target_output',
      'QShaderProgram': '_q_shader_program',
      'QTechnique': '_q_technique',
      'QAbstractLight': '_q_abstract_light',
      'QAbstractRayCaster': '_q_abstract_ray_caster',
      'QAlphaCoverage': '_q_alpha_coverage',
      'QAlphaTest': '_q_alpha_test',
      'QBlendEquation': '_q_blend_equation',
      'QBlendEquationArguments': '_q_blend_equation_arguments',
      'QBlitFramebuffer': '_q_blit_framebuffer',
      'QBufferCapture': '_q_buffer_capture',
      'QCameraSelector': '_q_camera_selector',
      'QClearBuffers': '_q_clear_buffers',
      'QColorMask': '_q_color_mask',
      'QComputeCommand': '_q_compute_command',
      'QCullFace': '_q_cull_face',
      'QDebugOverlay': '_q_debug_overlay',
      'QDepthRange': '_q_depth_range',
      'QDepthTest': '_q_depth_test',
      'QDispatchCompute': '_q_dispatch_compute',
      'QDithering': '_q_dithering',
      'QEnvironmentLight': '_q_environment_light',
      'QFrontFace': '_q_front_face',
      'QFrustumCulling': '_q_frustum_culling',
      'QLayer': '_q_layer',
      'QLayerFilter': '_q_layer_filter',
      'QLineWidth': '_q_line_width',
      'QMaterial': '_q_material',
      'QMemoryBarrier': '_q_memory_barrier',
      'QMultiSampleAntiAliasing': '_q_multi_sample_anti_aliasing',
      'QNoDepthMask': '_q_no_depth_mask',
      'QNoDraw': '_q_no_draw',
      'QNoPicking': '_q_no_picking',
      'QPaintedTextureImage': '_q_painted_texture_image',
      'QPointSize': '_q_point_size',
      'QPolygonOffset': '_q_polygon_offset',
      'QProximityFilter': '_q_proximity_filter',
      'QRasterMode': '_q_raster_mode',
      'QRenderCapture': '_q_render_capture',
      'QRenderPassFilter': '_q_render_pass_filter',
      'QRenderSettings': '_q_render_settings',
      'QRenderStateSet': '_q_render_state_set',
      'QRenderSurfaceSelector': '_q_render_surface_selector',
      'QRenderTarget': '_q_render_target',
      'QRenderTargetSelector': '_q_render_target_selector',
      'QSceneLoader': '_q_scene_loader',
      'QScissorTest': '_q_scissor_test',
      'QSeamlessCubemap': '_q_seamless_cubemap',
      'QSetFence': '_q_set_fence',
      'QShaderData': '_q_shader_data',
      'QShaderImage': '_q_shader_image',
      'QShaderProgramBuilder': '_q_shader_program_builder',
      'QSharedGLTexture': '_q_shared_g_l_texture',
      'QSortPolicy': '_q_sort_policy',
      'QStencilMask': '_q_stencil_mask',
      'QStencilOperation': '_q_stencil_operation',
      'QStencilTest': '_q_stencil_test',
      'QSubtreeEnabler': '_q_subtree_enabler',
      'QTechniqueFilter': '_q_technique_filter',
      'QTexture1D': '_q_texture1_d',
      'QTexture1DArray': '_q_texture1_d_array',
      'QTexture2D': '_q_texture2_d',
      'QTexture2DArray': '_q_texture2_d_array',
      'QTexture2DMultisample': '_q_texture2_d_multisample',
      'QTexture2DMultisampleArray': '_q_texture2_d_multisample_array',
      'QTexture3D': '_q_texture3_d',
      'QTextureBuffer': '_q_texture_buffer',
      'QTextureCubeMap': '_q_texture_cube_map',
      'QTextureCubeMapArray': '_q_texture_cube_map_array',
      'QTextureImage': '_q_texture_image',
      'QTextureLoader': '_q_texture_loader',
      'QTextureRectangle': '_q_texture_rectangle',
      'QViewport': '_q_viewport',
      'QWaitFence': '_q_wait_fence',
      'QCamera': '_q_camera',
      'QCameraLens': '_q_camera_lens',
      'QClipPlane': '_q_clip_plane',
      'QDirectionalLight': '_q_directional_light',
      'QLevelOfDetailBoundingSphere': '_q_level_of_detail_bounding_sphere',
      'QPickEvent': '_q_pick_event',
      'QPointLight': '_q_point_light',
      'QRayCaster': '_q_ray_caster',
      'QRayCasterHit': '_q_ray_caster_hit',
      'QScreenRayCaster': '_q_screen_ray_caster',
      'QSpotLight': '_q_spot_light',
      'QTextureImageData': '_q_texture_image_data',
      'QGeometryRenderer': '_q_geometry_renderer',
      'QObjectPicker': '_q_object_picker',
      'QPickLineEvent': '_q_pick_line_event',
      'QPickPointEvent': '_q_pick_point_event',
      'QPickTriangleEvent': '_q_pick_triangle_event',
      'QPickingProxy': '_q_picking_proxy',
      'QMesh': '_q_mesh',
      'QLevelOfDetail': '_q_level_of_detail',
      'QLevelOfDetailSwitch': '_q_level_of_detail_switch',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'API': '_a_p_i',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = (
      '..Qt3DQuickScene2D.Qt3DRender',
  )
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_property_reader_interface',
       'PropertyReaderInterface'):
          'Qt3DRender.PropertyReaderInterface',
      ('_q_abstract_light', 'QAbstractLight'): 'Qt3DRender.QAbstractLight',
      ('_q_abstract_ray_caster',
       'QAbstractRayCaster'):
          'Qt3DRender.QAbstractRayCaster',
      ('_q_abstract_texture',
       'QAbstractTexture'):
          'Qt3DRender.QAbstractTexture',
      ('_q_abstract_texture_image',
       'QAbstractTextureImage'):
          'Qt3DRender.QAbstractTextureImage',
      ('_q_alpha_coverage', 'QAlphaCoverage'): 'Qt3DRender.QAlphaCoverage',
      ('_q_alpha_test', 'QAlphaTest'): 'Qt3DRender.QAlphaTest',
      ('_q_blend_equation', 'QBlendEquation'): 'Qt3DRender.QBlendEquation',
      ('_q_blend_equation_arguments',
       'QBlendEquationArguments'):
          'Qt3DRender.QBlendEquationArguments',
      ('_q_blit_framebuffer',
       'QBlitFramebuffer'):
          'Qt3DRender.QBlitFramebuffer',
      ('_q_buffer_capture', 'QBufferCapture'): 'Qt3DRender.QBufferCapture',
      ('_q_camera', 'QCamera'): 'Qt3DRender.QCamera',
      ('_q_camera_lens', 'QCameraLens'): 'Qt3DRender.QCameraLens',
      ('_q_camera_selector',
       'QCameraSelector'):
          'Qt3DRender.QCameraSelector',
      ('_q_clear_buffers', 'QClearBuffers'): 'Qt3DRender.QClearBuffers',
      ('_q_clip_plane', 'QClipPlane'): 'Qt3DRender.QClipPlane',
      ('_q_color_mask', 'QColorMask'): 'Qt3DRender.QColorMask',
      ('_q_compute_command',
       'QComputeCommand'):
          'Qt3DRender.QComputeCommand',
      ('_q_cull_face', 'QCullFace'): 'Qt3DRender.QCullFace',
      ('_q_debug_overlay', 'QDebugOverlay'): 'Qt3DRender.QDebugOverlay',
      ('_q_depth_range', 'QDepthRange'): 'Qt3DRender.QDepthRange',
      ('_q_depth_test', 'QDepthTest'): 'Qt3DRender.QDepthTest',
      ('_q_directional_light',
       'QDirectionalLight'):
          'Qt3DRender.QDirectionalLight',
      ('_q_dispatch_compute',
       'QDispatchCompute'):
          'Qt3DRender.QDispatchCompute',
      ('_q_dithering', 'QDithering'): 'Qt3DRender.QDithering',
      ('_q_effect', 'QEffect'): 'Qt3DRender.QEffect',
      ('_q_environment_light',
       'QEnvironmentLight'):
          'Qt3DRender.QEnvironmentLight',
      ('_q_filter_key', 'QFilterKey'): 'Qt3DRender.QFilterKey',
      ('_q_frame_graph_node',
       'QFrameGraphNode'):
          'Qt3DRender.QFrameGraphNode',
      ('_q_front_face', 'QFrontFace'): 'Qt3DRender.QFrontFace',
      ('_q_frustum_culling',
       'QFrustumCulling'):
          'Qt3DRender.QFrustumCulling',
      ('_q_geometry_renderer',
       'QGeometryRenderer'):
          'Qt3DRender.QGeometryRenderer',
      ('_q_graphics_api_filter',
       'QGraphicsApiFilter'):
          'Qt3DRender.QGraphicsApiFilter',
      ('_q_layer', 'QLayer'): 'Qt3DRender.QLayer',
      ('_q_layer_filter', 'QLayerFilter'): 'Qt3DRender.QLayerFilter',
      ('_q_level_of_detail', 'QLevelOfDetail'): 'Qt3DRender.QLevelOfDetail',
      ('_q_level_of_detail_bounding_sphere',
       'QLevelOfDetailBoundingSphere'):
          'Qt3DRender.QLevelOfDetailBoundingSphere',
      ('_q_level_of_detail_switch',
       'QLevelOfDetailSwitch'):
          'Qt3DRender.QLevelOfDetailSwitch',
      ('_q_line_width', 'QLineWidth'): 'Qt3DRender.QLineWidth',
      ('_q_material', 'QMaterial'): 'Qt3DRender.QMaterial',
      ('_q_memory_barrier', 'QMemoryBarrier'): 'Qt3DRender.QMemoryBarrier',
      ('_q_mesh', 'QMesh'): 'Qt3DRender.QMesh',
      ('_q_multi_sample_anti_aliasing',
       'QMultiSampleAntiAliasing'):
          'Qt3DRender.QMultiSampleAntiAliasing',
      ('_q_no_depth_mask', 'QNoDepthMask'): 'Qt3DRender.QNoDepthMask',
      ('_q_no_draw', 'QNoDraw'): 'Qt3DRender.QNoDraw',
      ('_q_no_picking', 'QNoPicking'): 'Qt3DRender.QNoPicking',
      ('_q_object_picker', 'QObjectPicker'): 'Qt3DRender.QObjectPicker',
      ('_q_painted_texture_image',
       'QPaintedTextureImage'):
          'Qt3DRender.QPaintedTextureImage',
      ('_q_parameter', 'QParameter'): 'Qt3DRender.QParameter',
      ('_q_pick_event', 'QPickEvent'): 'Qt3DRender.QPickEvent',
      ('_q_pick_line_event', 'QPickLineEvent'): 'Qt3DRender.QPickLineEvent',
      ('_q_pick_point_event',
       'QPickPointEvent'):
          'Qt3DRender.QPickPointEvent',
      ('_q_pick_triangle_event',
       'QPickTriangleEvent'):
          'Qt3DRender.QPickTriangleEvent',
      ('_q_picking_proxy', 'QPickingProxy'): 'Qt3DRender.QPickingProxy',
      ('_q_picking_settings',
       'QPickingSettings'):
          'Qt3DRender.QPickingSettings',
      ('_q_point_light', 'QPointLight'): 'Qt3DRender.QPointLight',
      ('_q_point_size', 'QPointSize'): 'Qt3DRender.QPointSize',
      ('_q_polygon_offset', 'QPolygonOffset'): 'Qt3DRender.QPolygonOffset',
      ('_q_proximity_filter',
       'QProximityFilter'):
          'Qt3DRender.QProximityFilter',
      ('_q_raster_mode', 'QRasterMode'): 'Qt3DRender.QRasterMode',
      ('_q_ray_caster', 'QRayCaster'): 'Qt3DRender.QRayCaster',
      ('_q_ray_caster_hit', 'QRayCasterHit'): 'Qt3DRender.QRayCasterHit',
      ('_q_render_aspect', 'QRenderAspect'): 'Qt3DRender.QRenderAspect',
      ('_q_render_capabilities',
       'QRenderCapabilities'):
          'Qt3DRender.QRenderCapabilities',
      ('_q_render_capture', 'QRenderCapture'): 'Qt3DRender.QRenderCapture',
      ('_q_render_capture_reply',
       'QRenderCaptureReply'):
          'Qt3DRender.QRenderCaptureReply',
      ('_q_render_pass', 'QRenderPass'): 'Qt3DRender.QRenderPass',
      ('_q_render_pass_filter',
       'QRenderPassFilter'):
          'Qt3DRender.QRenderPassFilter',
      ('_q_render_settings',
       'QRenderSettings'):
          'Qt3DRender.QRenderSettings',
      ('_q_render_state', 'QRenderState'): 'Qt3DRender.QRenderState',
      ('_q_render_state_set',
       'QRenderStateSet'):
          'Qt3DRender.QRenderStateSet',
      ('_q_render_surface_selector',
       'QRenderSurfaceSelector'):
          'Qt3DRender.QRenderSurfaceSelector',
      ('_q_render_target', 'QRenderTarget'): 'Qt3DRender.QRenderTarget',
      ('_q_render_target_output',
       'QRenderTargetOutput'):
          'Qt3DRender.QRenderTargetOutput',
      ('_q_render_target_selector',
       'QRenderTargetSelector'):
          'Qt3DRender.QRenderTargetSelector',
      ('_q_scene_loader', 'QSceneLoader'): 'Qt3DRender.QSceneLoader',
      ('_q_scissor_test', 'QScissorTest'): 'Qt3DRender.QScissorTest',
      ('_q_screen_ray_caster',
       'QScreenRayCaster'):
          'Qt3DRender.QScreenRayCaster',
      ('_q_seamless_cubemap',
       'QSeamlessCubemap'):
          'Qt3DRender.QSeamlessCubemap',
      ('_q_set_fence', 'QSetFence'): 'Qt3DRender.QSetFence',
      ('_q_shader_data', 'QShaderData'): 'Qt3DRender.QShaderData',
      ('_q_shader_image', 'QShaderImage'): 'Qt3DRender.QShaderImage',
      ('_q_shader_program', 'QShaderProgram'): 'Qt3DRender.QShaderProgram',
      ('_q_shader_program_builder',
       'QShaderProgramBuilder'):
          'Qt3DRender.QShaderProgramBuilder',
      ('_q_shared_g_l_texture',
       'QSharedGLTexture'):
          'Qt3DRender.QSharedGLTexture',
      ('_q_sort_policy', 'QSortPolicy'): 'Qt3DRender.QSortPolicy',
      ('_q_spot_light', 'QSpotLight'): 'Qt3DRender.QSpotLight',
      ('_q_stencil_mask', 'QStencilMask'): 'Qt3DRender.QStencilMask',
      ('_q_stencil_operation',
       'QStencilOperation'):
          'Qt3DRender.QStencilOperation',
      ('_q_stencil_operation_arguments',
       'QStencilOperationArguments'):
          'Qt3DRender.QStencilOperationArguments',
      ('_q_stencil_test', 'QStencilTest'): 'Qt3DRender.QStencilTest',
      ('_q_stencil_test_arguments',
       'QStencilTestArguments'):
          'Qt3DRender.QStencilTestArguments',
      ('_q_subtree_enabler',
       'QSubtreeEnabler'):
          'Qt3DRender.QSubtreeEnabler',
      ('_q_technique', 'QTechnique'): 'Qt3DRender.QTechnique',
      ('_q_technique_filter',
       'QTechniqueFilter'):
          'Qt3DRender.QTechniqueFilter',
      ('_q_texture1_d', 'QTexture1D'): 'Qt3DRender.QTexture1D',
      ('_q_texture1_d_array',
       'QTexture1DArray'):
          'Qt3DRender.QTexture1DArray',
      ('_q_texture2_d', 'QTexture2D'): 'Qt3DRender.QTexture2D',
      ('_q_texture2_d_array',
       'QTexture2DArray'):
          'Qt3DRender.QTexture2DArray',
      ('_q_texture2_d_multisample',
       'QTexture2DMultisample'):
          'Qt3DRender.QTexture2DMultisample',
      ('_q_texture2_d_multisample_array',
       'QTexture2DMultisampleArray'):
          'Qt3DRender.QTexture2DMultisampleArray',
      ('_q_texture3_d', 'QTexture3D'): 'Qt3DRender.QTexture3D',
      ('_q_texture_buffer', 'QTextureBuffer'): 'Qt3DRender.QTextureBuffer',
      ('_q_texture_cube_map',
       'QTextureCubeMap'):
          'Qt3DRender.QTextureCubeMap',
      ('_q_texture_cube_map_array',
       'QTextureCubeMapArray'):
          'Qt3DRender.QTextureCubeMapArray',
      ('_q_texture_data', 'QTextureData'): 'Qt3DRender.QTextureData',
      ('_q_texture_data_update',
       'QTextureDataUpdate'):
          'Qt3DRender.QTextureDataUpdate',
      ('_q_texture_image', 'QTextureImage'): 'Qt3DRender.QTextureImage',
      ('_q_texture_image_data',
       'QTextureImageData'):
          'Qt3DRender.QTextureImageData',
      ('_q_texture_image_data_generator',
       'QTextureImageDataGenerator'):
          'Qt3DRender.QTextureImageDataGenerator',
      ('_q_texture_loader', 'QTextureLoader'): 'Qt3DRender.QTextureLoader',
      ('_q_texture_rectangle',
       'QTextureRectangle'):
          'Qt3DRender.QTextureRectangle',
      ('_q_texture_wrap_mode',
       'QTextureWrapMode'):
          'Qt3DRender.QTextureWrapMode',
      ('_q_viewport', 'QViewport'): 'Qt3DRender.QViewport',
      ('_q_wait_fence', 'QWaitFence'): 'Qt3DRender.QWaitFence',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.Qt3DRender import QTextureData'. Python calls this for a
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
