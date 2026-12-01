"""
The namespace 'Qt3DAnimation::Quick' of Qt, a package of 'cutienator.Qt3DQuickAnimation':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.Qt3DQuickAnimation import Qt3DAnimation
  Qt3DAnimation.Quick.QQuick3DAnimationController

A class is brought in the first time it is asked for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QQuick3DAnimationController',
    'QQuick3DAnimationGroup',
    'QQuick3DKeyframeAnimation',
    'QQuick3DMorphTarget',
    'QQuick3DMorphingAnimation',
    'QQuick3DVertexBlendAnimation',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ..._qt3_d_animation__quick__q_quick3_d_animation_controller import QQuick3DAnimationController
  from ..._qt3_d_animation__quick__q_quick3_d_animation_group import QQuick3DAnimationGroup
  from ..._qt3_d_animation__quick__q_quick3_d_keyframe_animation import QQuick3DKeyframeAnimation
  from ..._qt3_d_animation__quick__q_quick3_d_morph_target import QQuick3DMorphTarget
  from ..._qt3_d_animation__quick__q_quick3_d_morphing_animation import QQuick3DMorphingAnimation
  from ..._qt3_d_animation__quick__q_quick3_d_vertex_blend_animation import QQuick3DVertexBlendAnimation
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'QQuick3DAnimationController': '_qt3_d_animation__quick__q_quick3_d_animation_controller',
      'QQuick3DAnimationGroup': '_qt3_d_animation__quick__q_quick3_d_animation_group',
      'QQuick3DKeyframeAnimation': '_qt3_d_animation__quick__q_quick3_d_keyframe_animation',
      'QQuick3DMorphTarget': '_qt3_d_animation__quick__q_quick3_d_morph_target',
      'QQuick3DMorphingAnimation': '_qt3_d_animation__quick__q_quick3_d_morphing_animation',
      'QQuick3DVertexBlendAnimation': '_qt3_d_animation__quick__q_quick3_d_vertex_blend_animation',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'Qt3DAnimation.Quick.QQuick3DAnimationController'.
    Python calls this for a name the package does not hold yet, and what it
    gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The namespace has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      module = importlib.import_module('...%s' % __class_files__[name], __name__)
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
    return [*__all__]
