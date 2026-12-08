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
    'Qt3DRender',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from . import Qt3DRender
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('Qt3DRender',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt3_d_render__property_reader_interface',
       'PropertyReaderInterface'):
          'Qt3DRender.PropertyReaderInterface',
      ('_qt3_d_render__q_abstract_light',
       'QAbstractLight'):
          'Qt3DRender.QAbstractLight',
      ('_qt3_d_render__q_abstract_ray_caster',
       'QAbstractRayCaster'):
          'Qt3DRender.QAbstractRayCaster',
      ('_qt3_d_render__q_abstract_texture',
       'QAbstractTexture'):
          'Qt3DRender.QAbstractTexture',
      ('_qt3_d_render__q_abstract_texture_image',
       'QAbstractTextureImage'):
          'Qt3DRender.QAbstractTextureImage',
      ('_qt3_d_render__q_alpha_coverage',
       'QAlphaCoverage'):
          'Qt3DRender.QAlphaCoverage',
      ('_qt3_d_render__q_alpha_test', 'QAlphaTest'): 'Qt3DRender.QAlphaTest',
      ('_qt3_d_render__q_blend_equation',
       'QBlendEquation'):
          'Qt3DRender.QBlendEquation',
      ('_qt3_d_render__q_blend_equation_arguments',
       'QBlendEquationArguments'):
          'Qt3DRender.QBlendEquationArguments',
      ('_qt3_d_render__q_blit_framebuffer',
       'QBlitFramebuffer'):
          'Qt3DRender.QBlitFramebuffer',
      ('_qt3_d_render__q_buffer_capture',
       'QBufferCapture'):
          'Qt3DRender.QBufferCapture',
      ('_qt3_d_render__q_camera', 'QCamera'): 'Qt3DRender.QCamera',
      ('_qt3_d_render__q_camera_lens',
       'QCameraLens'):
          'Qt3DRender.QCameraLens',
      ('_qt3_d_render__q_camera_selector',
       'QCameraSelector'):
          'Qt3DRender.QCameraSelector',
      ('_qt3_d_render__q_clear_buffers',
       'QClearBuffers'):
          'Qt3DRender.QClearBuffers',
      ('_qt3_d_render__q_clip_plane', 'QClipPlane'): 'Qt3DRender.QClipPlane',
      ('_qt3_d_render__q_color_mask', 'QColorMask'): 'Qt3DRender.QColorMask',
      ('_qt3_d_render__q_compute_command',
       'QComputeCommand'):
          'Qt3DRender.QComputeCommand',
      ('_qt3_d_render__q_cull_face', 'QCullFace'): 'Qt3DRender.QCullFace',
      ('_qt3_d_render__q_debug_overlay',
       'QDebugOverlay'):
          'Qt3DRender.QDebugOverlay',
      ('_qt3_d_render__q_depth_range',
       'QDepthRange'):
          'Qt3DRender.QDepthRange',
      ('_qt3_d_render__q_depth_test', 'QDepthTest'): 'Qt3DRender.QDepthTest',
      ('_qt3_d_render__q_directional_light',
       'QDirectionalLight'):
          'Qt3DRender.QDirectionalLight',
      ('_qt3_d_render__q_dispatch_compute',
       'QDispatchCompute'):
          'Qt3DRender.QDispatchCompute',
      ('_qt3_d_render__q_dithering', 'QDithering'): 'Qt3DRender.QDithering',
      ('_qt3_d_render__q_effect', 'QEffect'): 'Qt3DRender.QEffect',
      ('_qt3_d_render__q_environment_light',
       'QEnvironmentLight'):
          'Qt3DRender.QEnvironmentLight',
      ('_qt3_d_render__q_filter_key', 'QFilterKey'): 'Qt3DRender.QFilterKey',
      ('_qt3_d_render__q_frame_graph_node',
       'QFrameGraphNode'):
          'Qt3DRender.QFrameGraphNode',
      ('_qt3_d_render__q_front_face', 'QFrontFace'): 'Qt3DRender.QFrontFace',
      ('_qt3_d_render__q_frustum_culling',
       'QFrustumCulling'):
          'Qt3DRender.QFrustumCulling',
      ('_qt3_d_render__q_geometry_renderer',
       'QGeometryRenderer'):
          'Qt3DRender.QGeometryRenderer',
      ('_qt3_d_render__q_graphics_api_filter',
       'QGraphicsApiFilter'):
          'Qt3DRender.QGraphicsApiFilter',
      ('_qt3_d_render__q_layer', 'QLayer'): 'Qt3DRender.QLayer',
      ('_qt3_d_render__q_layer_filter',
       'QLayerFilter'):
          'Qt3DRender.QLayerFilter',
      ('_qt3_d_render__q_level_of_detail',
       'QLevelOfDetail'):
          'Qt3DRender.QLevelOfDetail',
      ('_qt3_d_render__q_level_of_detail_bounding_sphere',
       'QLevelOfDetailBoundingSphere'):
          'Qt3DRender.QLevelOfDetailBoundingSphere',
      ('_qt3_d_render__q_level_of_detail_switch',
       'QLevelOfDetailSwitch'):
          'Qt3DRender.QLevelOfDetailSwitch',
      ('_qt3_d_render__q_line_width', 'QLineWidth'): 'Qt3DRender.QLineWidth',
      ('_qt3_d_render__q_material', 'QMaterial'): 'Qt3DRender.QMaterial',
      ('_qt3_d_render__q_memory_barrier',
       'QMemoryBarrier'):
          'Qt3DRender.QMemoryBarrier',
      ('_qt3_d_render__q_mesh', 'QMesh'): 'Qt3DRender.QMesh',
      ('_qt3_d_render__q_multi_sample_anti_aliasing',
       'QMultiSampleAntiAliasing'):
          'Qt3DRender.QMultiSampleAntiAliasing',
      ('_qt3_d_render__q_no_depth_mask',
       'QNoDepthMask'):
          'Qt3DRender.QNoDepthMask',
      ('_qt3_d_render__q_no_draw', 'QNoDraw'): 'Qt3DRender.QNoDraw',
      ('_qt3_d_render__q_no_picking', 'QNoPicking'): 'Qt3DRender.QNoPicking',
      ('_qt3_d_render__q_object_picker',
       'QObjectPicker'):
          'Qt3DRender.QObjectPicker',
      ('_qt3_d_render__q_painted_texture_image',
       'QPaintedTextureImage'):
          'Qt3DRender.QPaintedTextureImage',
      ('_qt3_d_render__q_parameter', 'QParameter'): 'Qt3DRender.QParameter',
      ('_qt3_d_render__q_pick_event', 'QPickEvent'): 'Qt3DRender.QPickEvent',
      ('_qt3_d_render__q_pick_line_event',
       'QPickLineEvent'):
          'Qt3DRender.QPickLineEvent',
      ('_qt3_d_render__q_pick_point_event',
       'QPickPointEvent'):
          'Qt3DRender.QPickPointEvent',
      ('_qt3_d_render__q_pick_triangle_event',
       'QPickTriangleEvent'):
          'Qt3DRender.QPickTriangleEvent',
      ('_qt3_d_render__q_picking_proxy',
       'QPickingProxy'):
          'Qt3DRender.QPickingProxy',
      ('_qt3_d_render__q_picking_settings',
       'QPickingSettings'):
          'Qt3DRender.QPickingSettings',
      ('_qt3_d_render__q_point_light',
       'QPointLight'):
          'Qt3DRender.QPointLight',
      ('_qt3_d_render__q_point_size', 'QPointSize'): 'Qt3DRender.QPointSize',
      ('_qt3_d_render__q_polygon_offset',
       'QPolygonOffset'):
          'Qt3DRender.QPolygonOffset',
      ('_qt3_d_render__q_proximity_filter',
       'QProximityFilter'):
          'Qt3DRender.QProximityFilter',
      ('_qt3_d_render__q_raster_mode',
       'QRasterMode'):
          'Qt3DRender.QRasterMode',
      ('_qt3_d_render__q_ray_caster', 'QRayCaster'): 'Qt3DRender.QRayCaster',
      ('_qt3_d_render__q_ray_caster_hit',
       'QRayCasterHit'):
          'Qt3DRender.QRayCasterHit',
      ('_qt3_d_render__q_render_aspect',
       'QRenderAspect'):
          'Qt3DRender.QRenderAspect',
      ('_qt3_d_render__q_render_capabilities',
       'QRenderCapabilities'):
          'Qt3DRender.QRenderCapabilities',
      ('_qt3_d_render__q_render_capture',
       'QRenderCapture'):
          'Qt3DRender.QRenderCapture',
      ('_qt3_d_render__q_render_capture_reply',
       'QRenderCaptureReply'):
          'Qt3DRender.QRenderCaptureReply',
      ('_qt3_d_render__q_render_pass',
       'QRenderPass'):
          'Qt3DRender.QRenderPass',
      ('_qt3_d_render__q_render_pass_filter',
       'QRenderPassFilter'):
          'Qt3DRender.QRenderPassFilter',
      ('_qt3_d_render__q_render_settings',
       'QRenderSettings'):
          'Qt3DRender.QRenderSettings',
      ('_qt3_d_render__q_render_state',
       'QRenderState'):
          'Qt3DRender.QRenderState',
      ('_qt3_d_render__q_render_state_set',
       'QRenderStateSet'):
          'Qt3DRender.QRenderStateSet',
      ('_qt3_d_render__q_render_surface_selector',
       'QRenderSurfaceSelector'):
          'Qt3DRender.QRenderSurfaceSelector',
      ('_qt3_d_render__q_render_target',
       'QRenderTarget'):
          'Qt3DRender.QRenderTarget',
      ('_qt3_d_render__q_render_target_output',
       'QRenderTargetOutput'):
          'Qt3DRender.QRenderTargetOutput',
      ('_qt3_d_render__q_render_target_selector',
       'QRenderTargetSelector'):
          'Qt3DRender.QRenderTargetSelector',
      ('_qt3_d_render__q_scene_loader',
       'QSceneLoader'):
          'Qt3DRender.QSceneLoader',
      ('_qt3_d_render__q_scissor_test',
       'QScissorTest'):
          'Qt3DRender.QScissorTest',
      ('_qt3_d_render__q_screen_ray_caster',
       'QScreenRayCaster'):
          'Qt3DRender.QScreenRayCaster',
      ('_qt3_d_render__q_seamless_cubemap',
       'QSeamlessCubemap'):
          'Qt3DRender.QSeamlessCubemap',
      ('_qt3_d_render__q_set_fence', 'QSetFence'): 'Qt3DRender.QSetFence',
      ('_qt3_d_render__q_shader_data',
       'QShaderData'):
          'Qt3DRender.QShaderData',
      ('_qt3_d_render__q_shader_image',
       'QShaderImage'):
          'Qt3DRender.QShaderImage',
      ('_qt3_d_render__q_shader_program',
       'QShaderProgram'):
          'Qt3DRender.QShaderProgram',
      ('_qt3_d_render__q_shader_program_builder',
       'QShaderProgramBuilder'):
          'Qt3DRender.QShaderProgramBuilder',
      ('_qt3_d_render__q_shared_g_l_texture',
       'QSharedGLTexture'):
          'Qt3DRender.QSharedGLTexture',
      ('_qt3_d_render__q_sort_policy',
       'QSortPolicy'):
          'Qt3DRender.QSortPolicy',
      ('_qt3_d_render__q_spot_light', 'QSpotLight'): 'Qt3DRender.QSpotLight',
      ('_qt3_d_render__q_stencil_mask',
       'QStencilMask'):
          'Qt3DRender.QStencilMask',
      ('_qt3_d_render__q_stencil_operation',
       'QStencilOperation'):
          'Qt3DRender.QStencilOperation',
      ('_qt3_d_render__q_stencil_operation_arguments',
       'QStencilOperationArguments'):
          'Qt3DRender.QStencilOperationArguments',
      ('_qt3_d_render__q_stencil_test',
       'QStencilTest'):
          'Qt3DRender.QStencilTest',
      ('_qt3_d_render__q_stencil_test_arguments',
       'QStencilTestArguments'):
          'Qt3DRender.QStencilTestArguments',
      ('_qt3_d_render__q_subtree_enabler',
       'QSubtreeEnabler'):
          'Qt3DRender.QSubtreeEnabler',
      ('_qt3_d_render__q_technique', 'QTechnique'): 'Qt3DRender.QTechnique',
      ('_qt3_d_render__q_technique_filter',
       'QTechniqueFilter'):
          'Qt3DRender.QTechniqueFilter',
      ('_qt3_d_render__q_texture1_d', 'QTexture1D'): 'Qt3DRender.QTexture1D',
      ('_qt3_d_render__q_texture1_d_array',
       'QTexture1DArray'):
          'Qt3DRender.QTexture1DArray',
      ('_qt3_d_render__q_texture2_d', 'QTexture2D'): 'Qt3DRender.QTexture2D',
      ('_qt3_d_render__q_texture2_d_array',
       'QTexture2DArray'):
          'Qt3DRender.QTexture2DArray',
      ('_qt3_d_render__q_texture2_d_multisample',
       'QTexture2DMultisample'):
          'Qt3DRender.QTexture2DMultisample',
      ('_qt3_d_render__q_texture2_d_multisample_array',
       'QTexture2DMultisampleArray'):
          'Qt3DRender.QTexture2DMultisampleArray',
      ('_qt3_d_render__q_texture3_d', 'QTexture3D'): 'Qt3DRender.QTexture3D',
      ('_qt3_d_render__q_texture_buffer',
       'QTextureBuffer'):
          'Qt3DRender.QTextureBuffer',
      ('_qt3_d_render__q_texture_cube_map',
       'QTextureCubeMap'):
          'Qt3DRender.QTextureCubeMap',
      ('_qt3_d_render__q_texture_cube_map_array',
       'QTextureCubeMapArray'):
          'Qt3DRender.QTextureCubeMapArray',
      ('_qt3_d_render__q_texture_data',
       'QTextureData'):
          'Qt3DRender.QTextureData',
      ('_qt3_d_render__q_texture_data_update',
       'QTextureDataUpdate'):
          'Qt3DRender.QTextureDataUpdate',
      ('_qt3_d_render__q_texture_image',
       'QTextureImage'):
          'Qt3DRender.QTextureImage',
      ('_qt3_d_render__q_texture_image_data',
       'QTextureImageData'):
          'Qt3DRender.QTextureImageData',
      ('_qt3_d_render__q_texture_image_data_generator',
       'QTextureImageDataGenerator'):
          'Qt3DRender.QTextureImageDataGenerator',
      ('_qt3_d_render__q_texture_loader',
       'QTextureLoader'):
          'Qt3DRender.QTextureLoader',
      ('_qt3_d_render__q_texture_rectangle',
       'QTextureRectangle'):
          'Qt3DRender.QTextureRectangle',
      ('_qt3_d_render__q_texture_wrap_mode',
       'QTextureWrapMode'):
          'Qt3DRender.QTextureWrapMode',
      ('_qt3_d_render__q_viewport', 'QViewport'): 'Qt3DRender.QViewport',
      ('_qt3_d_render__q_wait_fence', 'QWaitFence'): 'Qt3DRender.QWaitFence',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.Qt3DRender import Qt3DRender'. Python calls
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
