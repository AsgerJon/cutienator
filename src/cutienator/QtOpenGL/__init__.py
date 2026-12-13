"""
The 'cutienator.QtOpenGL' package provides the cute classes of the part
of Qt named QtOpenGL, under the name PySide6 has for it.

  from cutienator.QtOpenGL import QOpenGLBuffer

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
    'QOpenGLBuffer',
    'QOpenGLPixelTransferOptions',
    'QOpenGLVersionStatus',
    'QOpenGLDebugMessage',
    'QOpenGLFramebufferObject',
    'QOpenGLFramebufferObjectFormat',
    'QOpenGLDebugLogger',
    'QOpenGLTimeMonitor',
    'QOpenGLTimerQuery',
    'QOpenGLVertexArrayObject',
    'QOpenGLPaintDevice',
    'QOpenGLTexture',
    'QOpenGLVersionProfile',
    'QOpenGLTextureBlitter',
    'QAbstractOpenGLFunctions',
    'QOpenGLShader',
    'QOpenGLVersionFunctionsBackend',
    'QOpenGLVersionFunctionsFactory',
    'QAbstractOpenGLFunctionsPrivate',
    'QOpenGLFunctions_1_0',
    'QOpenGLFunctions_1_0_CoreBackend',
    'QOpenGLFunctions_1_0_DeprecatedBackend',
    'QOpenGLFunctions_1_1',
    'QOpenGLFunctions_1_1_CoreBackend',
    'QOpenGLFunctions_1_1_DeprecatedBackend',
    'QOpenGLFunctions_1_2',
    'QOpenGLFunctions_1_2_CoreBackend',
    'QOpenGLFunctions_1_2_DeprecatedBackend',
    'QOpenGLFunctions_1_3',
    'QOpenGLFunctions_1_3_CoreBackend',
    'QOpenGLFunctions_1_3_DeprecatedBackend',
    'QOpenGLFunctions_1_4',
    'QOpenGLFunctions_1_4_CoreBackend',
    'QOpenGLFunctions_1_4_DeprecatedBackend',
    'QOpenGLFunctions_1_5',
    'QOpenGLFunctions_1_5_CoreBackend',
    'QOpenGLFunctions_2_0',
    'QOpenGLFunctions_2_0_CoreBackend',
    'QOpenGLFunctions_2_0_DeprecatedBackend',
    'QOpenGLFunctions_2_1',
    'QOpenGLFunctions_2_1_CoreBackend',
    'QOpenGLFunctions_3_0',
    'QOpenGLFunctions_3_0_CoreBackend',
    'QOpenGLFunctions_3_0_DeprecatedBackend',
    'QOpenGLFunctions_3_1',
    'QOpenGLFunctions_3_1_CoreBackend',
    'QOpenGLFunctions_3_2_Compatibility',
    'QOpenGLFunctions_3_2_Core',
    'QOpenGLFunctions_3_2_CoreBackend',
    'QOpenGLFunctions_3_3_Compatibility',
    'QOpenGLFunctions_3_3_Core',
    'QOpenGLFunctions_3_3_CoreBackend',
    'QOpenGLFunctions_3_3_DeprecatedBackend',
    'QOpenGLFunctions_4_0_Compatibility',
    'QOpenGLFunctions_4_0_Core',
    'QOpenGLFunctions_4_0_CoreBackend',
    'QOpenGLFunctions_4_1_Compatibility',
    'QOpenGLFunctions_4_1_Core',
    'QOpenGLFunctions_4_1_CoreBackend',
    'QOpenGLFunctions_4_2_Compatibility',
    'QOpenGLFunctions_4_2_Core',
    'QOpenGLFunctions_4_2_CoreBackend',
    'QOpenGLFunctions_4_3_Compatibility',
    'QOpenGLFunctions_4_3_Core',
    'QOpenGLFunctions_4_3_CoreBackend',
    'QOpenGLFunctions_4_4_Compatibility',
    'QOpenGLFunctions_4_4_Core',
    'QOpenGLFunctions_4_4_CoreBackend',
    'QOpenGLFunctions_4_5_Compatibility',
    'QOpenGLFunctions_4_5_Core',
    'QOpenGLFunctions_4_5_CoreBackend',
    'QOpenGLFunctions_4_5_DeprecatedBackend',
    'QOpenGLShaderProgram',
    'QOpenGLVersionFunctionsStorage',
    'QOpenGLWindow',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_open_g_l_buffer import QOpenGLBuffer
  from ._q_open_g_l_pixel_transfer_options import QOpenGLPixelTransferOptions
  from ._q_open_g_l_version_status import QOpenGLVersionStatus
  from ._q_open_g_l_debug_message import QOpenGLDebugMessage
  from ._q_open_g_l_framebuffer_object import QOpenGLFramebufferObject
  from ._q_open_g_l_framebuffer_object_format import (
      QOpenGLFramebufferObjectFormat)
  from ._q_open_g_l_debug_logger import QOpenGLDebugLogger
  from ._q_open_g_l_time_monitor import QOpenGLTimeMonitor
  from ._q_open_g_l_timer_query import QOpenGLTimerQuery
  from ._q_open_g_l_vertex_array_object import QOpenGLVertexArrayObject
  from ._q_open_g_l_paint_device import QOpenGLPaintDevice
  from ._q_open_g_l_texture import QOpenGLTexture
  from ._q_open_g_l_version_profile import QOpenGLVersionProfile
  from ._q_open_g_l_texture_blitter import QOpenGLTextureBlitter
  from ._q_abstract_open_g_l_functions import QAbstractOpenGLFunctions
  from ._q_open_g_l_shader import QOpenGLShader
  from ._q_open_g_l_version_functions_backend import (
      QOpenGLVersionFunctionsBackend)
  from ._q_open_g_l_version_functions_factory import (
      QOpenGLVersionFunctionsFactory)
  from ._q_abstract_open_g_l_functions_private import (
      QAbstractOpenGLFunctionsPrivate)
  from ._q_open_g_l_functions_1_0 import QOpenGLFunctions_1_0
  from ._q_open_g_l_functions_1_0_core_backend import (
      QOpenGLFunctions_1_0_CoreBackend)
  from ._q_open_g_l_functions_1_0_deprecated_backend import (
      QOpenGLFunctions_1_0_DeprecatedBackend)
  from ._q_open_g_l_functions_1_1 import QOpenGLFunctions_1_1
  from ._q_open_g_l_functions_1_1_core_backend import (
      QOpenGLFunctions_1_1_CoreBackend)
  from ._q_open_g_l_functions_1_1_deprecated_backend import (
      QOpenGLFunctions_1_1_DeprecatedBackend)
  from ._q_open_g_l_functions_1_2 import QOpenGLFunctions_1_2
  from ._q_open_g_l_functions_1_2_core_backend import (
      QOpenGLFunctions_1_2_CoreBackend)
  from ._q_open_g_l_functions_1_2_deprecated_backend import (
      QOpenGLFunctions_1_2_DeprecatedBackend)
  from ._q_open_g_l_functions_1_3 import QOpenGLFunctions_1_3
  from ._q_open_g_l_functions_1_3_core_backend import (
      QOpenGLFunctions_1_3_CoreBackend)
  from ._q_open_g_l_functions_1_3_deprecated_backend import (
      QOpenGLFunctions_1_3_DeprecatedBackend)
  from ._q_open_g_l_functions_1_4 import QOpenGLFunctions_1_4
  from ._q_open_g_l_functions_1_4_core_backend import (
      QOpenGLFunctions_1_4_CoreBackend)
  from ._q_open_g_l_functions_1_4_deprecated_backend import (
      QOpenGLFunctions_1_4_DeprecatedBackend)
  from ._q_open_g_l_functions_1_5 import QOpenGLFunctions_1_5
  from ._q_open_g_l_functions_1_5_core_backend import (
      QOpenGLFunctions_1_5_CoreBackend)
  from ._q_open_g_l_functions_2_0 import QOpenGLFunctions_2_0
  from ._q_open_g_l_functions_2_0_core_backend import (
      QOpenGLFunctions_2_0_CoreBackend)
  from ._q_open_g_l_functions_2_0_deprecated_backend import (
      QOpenGLFunctions_2_0_DeprecatedBackend)
  from ._q_open_g_l_functions_2_1 import QOpenGLFunctions_2_1
  from ._q_open_g_l_functions_2_1_core_backend import (
      QOpenGLFunctions_2_1_CoreBackend)
  from ._q_open_g_l_functions_3_0 import QOpenGLFunctions_3_0
  from ._q_open_g_l_functions_3_0_core_backend import (
      QOpenGLFunctions_3_0_CoreBackend)
  from ._q_open_g_l_functions_3_0_deprecated_backend import (
      QOpenGLFunctions_3_0_DeprecatedBackend)
  from ._q_open_g_l_functions_3_1 import QOpenGLFunctions_3_1
  from ._q_open_g_l_functions_3_1_core_backend import (
      QOpenGLFunctions_3_1_CoreBackend)
  from ._q_open_g_l_functions_3_2_compatibility import (
      QOpenGLFunctions_3_2_Compatibility)
  from ._q_open_g_l_functions_3_2_core import QOpenGLFunctions_3_2_Core
  from ._q_open_g_l_functions_3_2_core_backend import (
      QOpenGLFunctions_3_2_CoreBackend)
  from ._q_open_g_l_functions_3_3_compatibility import (
      QOpenGLFunctions_3_3_Compatibility)
  from ._q_open_g_l_functions_3_3_core import QOpenGLFunctions_3_3_Core
  from ._q_open_g_l_functions_3_3_core_backend import (
      QOpenGLFunctions_3_3_CoreBackend)
  from ._q_open_g_l_functions_3_3_deprecated_backend import (
      QOpenGLFunctions_3_3_DeprecatedBackend)
  from ._q_open_g_l_functions_4_0_compatibility import (
      QOpenGLFunctions_4_0_Compatibility)
  from ._q_open_g_l_functions_4_0_core import QOpenGLFunctions_4_0_Core
  from ._q_open_g_l_functions_4_0_core_backend import (
      QOpenGLFunctions_4_0_CoreBackend)
  from ._q_open_g_l_functions_4_1_compatibility import (
      QOpenGLFunctions_4_1_Compatibility)
  from ._q_open_g_l_functions_4_1_core import QOpenGLFunctions_4_1_Core
  from ._q_open_g_l_functions_4_1_core_backend import (
      QOpenGLFunctions_4_1_CoreBackend)
  from ._q_open_g_l_functions_4_2_compatibility import (
      QOpenGLFunctions_4_2_Compatibility)
  from ._q_open_g_l_functions_4_2_core import QOpenGLFunctions_4_2_Core
  from ._q_open_g_l_functions_4_2_core_backend import (
      QOpenGLFunctions_4_2_CoreBackend)
  from ._q_open_g_l_functions_4_3_compatibility import (
      QOpenGLFunctions_4_3_Compatibility)
  from ._q_open_g_l_functions_4_3_core import QOpenGLFunctions_4_3_Core
  from ._q_open_g_l_functions_4_3_core_backend import (
      QOpenGLFunctions_4_3_CoreBackend)
  from ._q_open_g_l_functions_4_4_compatibility import (
      QOpenGLFunctions_4_4_Compatibility)
  from ._q_open_g_l_functions_4_4_core import QOpenGLFunctions_4_4_Core
  from ._q_open_g_l_functions_4_4_core_backend import (
      QOpenGLFunctions_4_4_CoreBackend)
  from ._q_open_g_l_functions_4_5_compatibility import (
      QOpenGLFunctions_4_5_Compatibility)
  from ._q_open_g_l_functions_4_5_core import QOpenGLFunctions_4_5_Core
  from ._q_open_g_l_functions_4_5_core_backend import (
      QOpenGLFunctions_4_5_CoreBackend)
  from ._q_open_g_l_functions_4_5_deprecated_backend import (
      QOpenGLFunctions_4_5_DeprecatedBackend)
  from ._q_open_g_l_shader_program import QOpenGLShaderProgram
  from ._q_open_g_l_version_functions_storage import (
      QOpenGLVersionFunctionsStorage)
  from ._q_open_g_l_window import QOpenGLWindow
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QOpenGLBuffer': '_q_open_g_l_buffer',
      'QOpenGLPixelTransferOptions': '_q_open_g_l_pixel_transfer_options',
      'QOpenGLVersionStatus': '_q_open_g_l_version_status',
      'QOpenGLDebugMessage': '_q_open_g_l_debug_message',
      'QOpenGLFramebufferObject': '_q_open_g_l_framebuffer_object',
      'QOpenGLFramebufferObjectFormat':
          '_q_open_g_l_framebuffer_object_format',
      'QOpenGLDebugLogger': '_q_open_g_l_debug_logger',
      'QOpenGLTimeMonitor': '_q_open_g_l_time_monitor',
      'QOpenGLTimerQuery': '_q_open_g_l_timer_query',
      'QOpenGLVertexArrayObject': '_q_open_g_l_vertex_array_object',
      'QOpenGLPaintDevice': '_q_open_g_l_paint_device',
      'QOpenGLTexture': '_q_open_g_l_texture',
      'QOpenGLVersionProfile': '_q_open_g_l_version_profile',
      'QOpenGLTextureBlitter': '_q_open_g_l_texture_blitter',
      'QAbstractOpenGLFunctions': '_q_abstract_open_g_l_functions',
      'QOpenGLShader': '_q_open_g_l_shader',
      'QOpenGLVersionFunctionsBackend':
          '_q_open_g_l_version_functions_backend',
      'QOpenGLVersionFunctionsFactory':
          '_q_open_g_l_version_functions_factory',
      'QAbstractOpenGLFunctionsPrivate':
          '_q_abstract_open_g_l_functions_private',
      'QOpenGLFunctions_1_0': '_q_open_g_l_functions_1_0',
      'QOpenGLFunctions_1_0_CoreBackend':
          '_q_open_g_l_functions_1_0_core_backend',
      'QOpenGLFunctions_1_0_DeprecatedBackend':
          '_q_open_g_l_functions_1_0_deprecated_backend',
      'QOpenGLFunctions_1_1': '_q_open_g_l_functions_1_1',
      'QOpenGLFunctions_1_1_CoreBackend':
          '_q_open_g_l_functions_1_1_core_backend',
      'QOpenGLFunctions_1_1_DeprecatedBackend':
          '_q_open_g_l_functions_1_1_deprecated_backend',
      'QOpenGLFunctions_1_2': '_q_open_g_l_functions_1_2',
      'QOpenGLFunctions_1_2_CoreBackend':
          '_q_open_g_l_functions_1_2_core_backend',
      'QOpenGLFunctions_1_2_DeprecatedBackend':
          '_q_open_g_l_functions_1_2_deprecated_backend',
      'QOpenGLFunctions_1_3': '_q_open_g_l_functions_1_3',
      'QOpenGLFunctions_1_3_CoreBackend':
          '_q_open_g_l_functions_1_3_core_backend',
      'QOpenGLFunctions_1_3_DeprecatedBackend':
          '_q_open_g_l_functions_1_3_deprecated_backend',
      'QOpenGLFunctions_1_4': '_q_open_g_l_functions_1_4',
      'QOpenGLFunctions_1_4_CoreBackend':
          '_q_open_g_l_functions_1_4_core_backend',
      'QOpenGLFunctions_1_4_DeprecatedBackend':
          '_q_open_g_l_functions_1_4_deprecated_backend',
      'QOpenGLFunctions_1_5': '_q_open_g_l_functions_1_5',
      'QOpenGLFunctions_1_5_CoreBackend':
          '_q_open_g_l_functions_1_5_core_backend',
      'QOpenGLFunctions_2_0': '_q_open_g_l_functions_2_0',
      'QOpenGLFunctions_2_0_CoreBackend':
          '_q_open_g_l_functions_2_0_core_backend',
      'QOpenGLFunctions_2_0_DeprecatedBackend':
          '_q_open_g_l_functions_2_0_deprecated_backend',
      'QOpenGLFunctions_2_1': '_q_open_g_l_functions_2_1',
      'QOpenGLFunctions_2_1_CoreBackend':
          '_q_open_g_l_functions_2_1_core_backend',
      'QOpenGLFunctions_3_0': '_q_open_g_l_functions_3_0',
      'QOpenGLFunctions_3_0_CoreBackend':
          '_q_open_g_l_functions_3_0_core_backend',
      'QOpenGLFunctions_3_0_DeprecatedBackend':
          '_q_open_g_l_functions_3_0_deprecated_backend',
      'QOpenGLFunctions_3_1': '_q_open_g_l_functions_3_1',
      'QOpenGLFunctions_3_1_CoreBackend':
          '_q_open_g_l_functions_3_1_core_backend',
      'QOpenGLFunctions_3_2_Compatibility':
          '_q_open_g_l_functions_3_2_compatibility',
      'QOpenGLFunctions_3_2_Core': '_q_open_g_l_functions_3_2_core',
      'QOpenGLFunctions_3_2_CoreBackend':
          '_q_open_g_l_functions_3_2_core_backend',
      'QOpenGLFunctions_3_3_Compatibility':
          '_q_open_g_l_functions_3_3_compatibility',
      'QOpenGLFunctions_3_3_Core': '_q_open_g_l_functions_3_3_core',
      'QOpenGLFunctions_3_3_CoreBackend':
          '_q_open_g_l_functions_3_3_core_backend',
      'QOpenGLFunctions_3_3_DeprecatedBackend':
          '_q_open_g_l_functions_3_3_deprecated_backend',
      'QOpenGLFunctions_4_0_Compatibility':
          '_q_open_g_l_functions_4_0_compatibility',
      'QOpenGLFunctions_4_0_Core': '_q_open_g_l_functions_4_0_core',
      'QOpenGLFunctions_4_0_CoreBackend':
          '_q_open_g_l_functions_4_0_core_backend',
      'QOpenGLFunctions_4_1_Compatibility':
          '_q_open_g_l_functions_4_1_compatibility',
      'QOpenGLFunctions_4_1_Core': '_q_open_g_l_functions_4_1_core',
      'QOpenGLFunctions_4_1_CoreBackend':
          '_q_open_g_l_functions_4_1_core_backend',
      'QOpenGLFunctions_4_2_Compatibility':
          '_q_open_g_l_functions_4_2_compatibility',
      'QOpenGLFunctions_4_2_Core': '_q_open_g_l_functions_4_2_core',
      'QOpenGLFunctions_4_2_CoreBackend':
          '_q_open_g_l_functions_4_2_core_backend',
      'QOpenGLFunctions_4_3_Compatibility':
          '_q_open_g_l_functions_4_3_compatibility',
      'QOpenGLFunctions_4_3_Core': '_q_open_g_l_functions_4_3_core',
      'QOpenGLFunctions_4_3_CoreBackend':
          '_q_open_g_l_functions_4_3_core_backend',
      'QOpenGLFunctions_4_4_Compatibility':
          '_q_open_g_l_functions_4_4_compatibility',
      'QOpenGLFunctions_4_4_Core': '_q_open_g_l_functions_4_4_core',
      'QOpenGLFunctions_4_4_CoreBackend':
          '_q_open_g_l_functions_4_4_core_backend',
      'QOpenGLFunctions_4_5_Compatibility':
          '_q_open_g_l_functions_4_5_compatibility',
      'QOpenGLFunctions_4_5_Core': '_q_open_g_l_functions_4_5_core',
      'QOpenGLFunctions_4_5_CoreBackend':
          '_q_open_g_l_functions_4_5_core_backend',
      'QOpenGLFunctions_4_5_DeprecatedBackend':
          '_q_open_g_l_functions_4_5_deprecated_backend',
      'QOpenGLShaderProgram': '_q_open_g_l_shader_program',
      'QOpenGLVersionFunctionsStorage':
          '_q_open_g_l_version_functions_storage',
      'QOpenGLWindow': '_q_open_g_l_window',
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
      ('_q_open_g_l_functions_1_0_core_backend',
       'QOpenGLFunctions_1_0_CoreBackend.Functions'):
          'QOpenGLFunctions_1_0_CoreBackend.Functions',
      ('_q_open_g_l_functions_1_0_deprecated_backend',
       'QOpenGLFunctions_1_0_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_1_0_DeprecatedBackend.Functions',
      ('_q_open_g_l_functions_1_1_core_backend',
       'QOpenGLFunctions_1_1_CoreBackend.Functions'):
          'QOpenGLFunctions_1_1_CoreBackend.Functions',
      ('_q_open_g_l_functions_1_1_deprecated_backend',
       'QOpenGLFunctions_1_1_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_1_1_DeprecatedBackend.Functions',
      ('_q_open_g_l_functions_1_2_core_backend',
       'QOpenGLFunctions_1_2_CoreBackend.Functions'):
          'QOpenGLFunctions_1_2_CoreBackend.Functions',
      ('_q_open_g_l_functions_1_2_deprecated_backend',
       'QOpenGLFunctions_1_2_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_1_2_DeprecatedBackend.Functions',
      ('_q_open_g_l_functions_1_3_core_backend',
       'QOpenGLFunctions_1_3_CoreBackend.Functions'):
          'QOpenGLFunctions_1_3_CoreBackend.Functions',
      ('_q_open_g_l_functions_1_3_deprecated_backend',
       'QOpenGLFunctions_1_3_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_1_3_DeprecatedBackend.Functions',
      ('_q_open_g_l_functions_1_4_core_backend',
       'QOpenGLFunctions_1_4_CoreBackend.Functions'):
          'QOpenGLFunctions_1_4_CoreBackend.Functions',
      ('_q_open_g_l_functions_1_4_deprecated_backend',
       'QOpenGLFunctions_1_4_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_1_4_DeprecatedBackend.Functions',
      ('_q_open_g_l_functions_1_5_core_backend',
       'QOpenGLFunctions_1_5_CoreBackend.Functions'):
          'QOpenGLFunctions_1_5_CoreBackend.Functions',
      ('_q_open_g_l_functions_2_0_core_backend',
       'QOpenGLFunctions_2_0_CoreBackend.Functions'):
          'QOpenGLFunctions_2_0_CoreBackend.Functions',
      ('_q_open_g_l_functions_2_0_deprecated_backend',
       'QOpenGLFunctions_2_0_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_2_0_DeprecatedBackend.Functions',
      ('_q_open_g_l_functions_2_1_core_backend',
       'QOpenGLFunctions_2_1_CoreBackend.Functions'):
          'QOpenGLFunctions_2_1_CoreBackend.Functions',
      ('_q_open_g_l_functions_3_0_core_backend',
       'QOpenGLFunctions_3_0_CoreBackend.Functions'):
          'QOpenGLFunctions_3_0_CoreBackend.Functions',
      ('_q_open_g_l_functions_3_0_deprecated_backend',
       'QOpenGLFunctions_3_0_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_3_0_DeprecatedBackend.Functions',
      ('_q_open_g_l_functions_3_1_core_backend',
       'QOpenGLFunctions_3_1_CoreBackend.Functions'):
          'QOpenGLFunctions_3_1_CoreBackend.Functions',
      ('_q_open_g_l_functions_3_2_core_backend',
       'QOpenGLFunctions_3_2_CoreBackend.Functions'):
          'QOpenGLFunctions_3_2_CoreBackend.Functions',
      ('_q_open_g_l_functions_3_3_core_backend',
       'QOpenGLFunctions_3_3_CoreBackend.Functions'):
          'QOpenGLFunctions_3_3_CoreBackend.Functions',
      ('_q_open_g_l_functions_3_3_deprecated_backend',
       'QOpenGLFunctions_3_3_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_3_3_DeprecatedBackend.Functions',
      ('_q_open_g_l_functions_4_0_core_backend',
       'QOpenGLFunctions_4_0_CoreBackend.Functions'):
          'QOpenGLFunctions_4_0_CoreBackend.Functions',
      ('_q_open_g_l_functions_4_1_core_backend',
       'QOpenGLFunctions_4_1_CoreBackend.Functions'):
          'QOpenGLFunctions_4_1_CoreBackend.Functions',
      ('_q_open_g_l_functions_4_2_core_backend',
       'QOpenGLFunctions_4_2_CoreBackend.Functions'):
          'QOpenGLFunctions_4_2_CoreBackend.Functions',
      ('_q_open_g_l_functions_4_3_core_backend',
       'QOpenGLFunctions_4_3_CoreBackend.Functions'):
          'QOpenGLFunctions_4_3_CoreBackend.Functions',
      ('_q_open_g_l_functions_4_4_core_backend',
       'QOpenGLFunctions_4_4_CoreBackend.Functions'):
          'QOpenGLFunctions_4_4_CoreBackend.Functions',
      ('_q_open_g_l_functions_4_5_core_backend',
       'QOpenGLFunctions_4_5_CoreBackend.Functions'):
          'QOpenGLFunctions_4_5_CoreBackend.Functions',
      ('_q_open_g_l_functions_4_5_deprecated_backend',
       'QOpenGLFunctions_4_5_DeprecatedBackend.Functions'):
          'QOpenGLFunctions_4_5_DeprecatedBackend.Functions',
      ('_q_open_g_l_vertex_array_object',
       'QOpenGLVertexArrayObject.Binder'):
          'QOpenGLVertexArrayObject.Binder',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtOpenGL import QOpenGLBuffer'. Python calls this for a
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
