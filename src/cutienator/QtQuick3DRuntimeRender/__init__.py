"""
The 'cutienator.QtQuick3DRuntimeRender' package provides the cute classes of
the part of Qt named QtQuick3DRuntimeRender.

  from cutienator.QtQuick3DRuntimeRender import QSSGRenderGraphObject

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QSSGRenderGraphObject',
    'QSSGFrameData',
    'QSSGRenderExtension',
    'QSSGRenderTextureProviderExtension',
    'QSSGRenderContextInterface',
    'QSSGRhiSamplerDescription',
    'QSSGRhiContext',
    'QSSGRhiGraphicsPipelineState',
    'QSSGRenderHelpers',
    'QSSGModelHelpers',
    'QSSGCameraHelpers',
    'QSSGRenderExtensionHelpers',
    'QSSGRenderPickResult',
    'QSSGLightmapperOptions',
    'QSSGDebugDrawSystem',
    'QSSGPrepContextId',
    'QSSGPrepResultId',
    'QSSGRenderablesId',
    'QSSGRenderablesFilter',
    'QSSGRenderablesFilters',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_s_s_g_render_graph_object import QSSGRenderGraphObject
  from ._q_s_s_g_frame_data import QSSGFrameData
  from ._q_s_s_g_render_extension import QSSGRenderExtension
  from ._q_s_s_g_render_texture_provider_extension import (
      QSSGRenderTextureProviderExtension)
  from ._q_s_s_g_render_context_interface import QSSGRenderContextInterface
  from ._q_s_s_g_rhi_sampler_description import QSSGRhiSamplerDescription
  from ._q_s_s_g_rhi_context import QSSGRhiContext
  from ._q_s_s_g_rhi_graphics_pipeline_state import (
      QSSGRhiGraphicsPipelineState)
  from ._q_s_s_g_render_helpers import QSSGRenderHelpers
  from ._q_s_s_g_model_helpers import QSSGModelHelpers
  from ._q_s_s_g_camera_helpers import QSSGCameraHelpers
  from ._q_s_s_g_render_extension_helpers import QSSGRenderExtensionHelpers
  from ._q_s_s_g_render_pick_result import QSSGRenderPickResult
  from ._q_s_s_g_lightmapper_options import QSSGLightmapperOptions
  from ._q_s_s_g_debug_draw_system import QSSGDebugDrawSystem
  from ._q_s_s_g_prep_context_id import QSSGPrepContextId
  from ._q_s_s_g_prep_result_id import QSSGPrepResultId
  from ._q_s_s_g_renderables_id import QSSGRenderablesId
  from ._q_s_s_g_renderables_filter import QSSGRenderablesFilter
  from ._q_s_s_g_renderables_filter import QSSGRenderablesFilters
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QSSGRenderGraphObject': '_q_s_s_g_render_graph_object',
      'QSSGFrameData': '_q_s_s_g_frame_data',
      'QSSGRenderExtension': '_q_s_s_g_render_extension',
      'QSSGRenderTextureProviderExtension':
          '_q_s_s_g_render_texture_provider_extension',
      'QSSGRenderContextInterface': '_q_s_s_g_render_context_interface',
      'QSSGRhiSamplerDescription': '_q_s_s_g_rhi_sampler_description',
      'QSSGRhiContext': '_q_s_s_g_rhi_context',
      'QSSGRhiGraphicsPipelineState': '_q_s_s_g_rhi_graphics_pipeline_state',
      'QSSGRenderHelpers': '_q_s_s_g_render_helpers',
      'QSSGModelHelpers': '_q_s_s_g_model_helpers',
      'QSSGCameraHelpers': '_q_s_s_g_camera_helpers',
      'QSSGRenderExtensionHelpers': '_q_s_s_g_render_extension_helpers',
      'QSSGRenderPickResult': '_q_s_s_g_render_pick_result',
      'QSSGLightmapperOptions': '_q_s_s_g_lightmapper_options',
      'QSSGDebugDrawSystem': '_q_s_s_g_debug_draw_system',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'QSSGPrepContextId': '_q_s_s_g_prep_context_id',
      'QSSGPrepResultId': '_q_s_s_g_prep_result_id',
      'QSSGRenderablesId': '_q_s_s_g_renderables_id',
      'QSSGRenderablesFilter': '_q_s_s_g_renderables_filter',
      'QSSGRenderablesFilters': '_q_s_s_g_renderables_filter',
  }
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
      ('_q_s_s_g_frame_data',
       'QSSGFrameData.Result'):
          'QSSGFrameData.Result',
  }

  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtQuick3DRuntimeRender import QSSGRenderGraphObject'.
    Python calls this for a name the package does not hold yet. A class is
    brought in with its file, which brings in the files that class needs and
    no others. A namespace is a package of its own. A member of an
    enumerating class is taken from that class: C++ has it as a name of the
    package itself. What this gives is kept here for the next time.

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
