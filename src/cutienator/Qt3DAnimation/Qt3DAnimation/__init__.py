"""
The namespace 'Qt3DAnimation' of Qt, a package of 'cutienator.Qt3DAnimation':
what Qt writes inside it, under the names C++ has for it.

  from cutienator.Qt3DAnimation import Qt3DAnimation
  Qt3DAnimation.QAnimationClipData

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
    'QAnimationClipData',
    'QChannel',
    'QChannelComponent',
    'QAnimationCallback',
    'QAbstractAnimation',
    'QAbstractAnimationClip',
    'QAbstractChannelMapping',
    'QAbstractClipBlendNode',
    'QAnimationAspect',
    'QChannelMapper',
    'QClock',
    'QAbstractClipAnimator',
    'QAdditiveClipBlend',
    'QAnimationClip',
    'QAnimationClipLoader',
    'QAnimationGroup',
    'QCallbackMapping',
    'QChannelMapping',
    'QClipBlendValue',
    'QLerpClipBlend',
    'QSkeletonMapping',
    'QAnimationController',
    'QBlendedClipAnimator',
    'QClipAnimator',
    'QKeyFrame',
    'QKeyframeAnimation',
    'QMorphTarget',
    'QMorphingAnimation',
    'QVertexBlendAnimation',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from .._qt3_d_animation__q_animation_clip_data import QAnimationClipData
  from .._qt3_d_animation__q_channel import QChannel
  from .._qt3_d_animation__q_channel_component import QChannelComponent
  from .._qt3_d_animation__q_animation_callback import QAnimationCallback
  from .._qt3_d_animation__q_abstract_animation import QAbstractAnimation
  from .._qt3_d_animation__q_abstract_animation_clip import QAbstractAnimationClip
  from .._qt3_d_animation__q_abstract_channel_mapping import QAbstractChannelMapping
  from .._qt3_d_animation__q_abstract_clip_blend_node import QAbstractClipBlendNode
  from .._qt3_d_animation__q_animation_aspect import QAnimationAspect
  from .._qt3_d_animation__q_channel_mapper import QChannelMapper
  from .._qt3_d_animation__q_clock import QClock
  from .._qt3_d_animation__q_abstract_clip_animator import QAbstractClipAnimator
  from .._qt3_d_animation__q_additive_clip_blend import QAdditiveClipBlend
  from .._qt3_d_animation__q_animation_clip import QAnimationClip
  from .._qt3_d_animation__q_animation_clip_loader import QAnimationClipLoader
  from .._qt3_d_animation__q_animation_group import QAnimationGroup
  from .._qt3_d_animation__q_callback_mapping import QCallbackMapping
  from .._qt3_d_animation__q_channel_mapping import QChannelMapping
  from .._qt3_d_animation__q_clip_blend_value import QClipBlendValue
  from .._qt3_d_animation__q_lerp_clip_blend import QLerpClipBlend
  from .._qt3_d_animation__q_skeleton_mapping import QSkeletonMapping
  from .._qt3_d_animation__q_animation_controller import QAnimationController
  from .._qt3_d_animation__q_blended_clip_animator import QBlendedClipAnimator
  from .._qt3_d_animation__q_clip_animator import QClipAnimator
  from .._qt3_d_animation__q_key_frame import QKeyFrame
  from .._qt3_d_animation__q_keyframe_animation import QKeyframeAnimation
  from .._qt3_d_animation__q_morph_target import QMorphTarget
  from .._qt3_d_animation__q_morphing_animation import QMorphingAnimation
  from .._qt3_d_animation__q_vertex_blend_animation import QVertexBlendAnimation
else:
  #  Where each class is: the file in the folder of the part
  #  that is brought in the first time the class is asked for.
  __class_files__ = {
      'QAnimationClipData': '_qt3_d_animation__q_animation_clip_data',
      'QChannel': '_qt3_d_animation__q_channel',
      'QChannelComponent': '_qt3_d_animation__q_channel_component',
      'QAnimationCallback': '_qt3_d_animation__q_animation_callback',
      'QAbstractAnimation': '_qt3_d_animation__q_abstract_animation',
      'QAbstractAnimationClip': '_qt3_d_animation__q_abstract_animation_clip',
      'QAbstractChannelMapping': '_qt3_d_animation__q_abstract_channel_mapping',
      'QAbstractClipBlendNode': '_qt3_d_animation__q_abstract_clip_blend_node',
      'QAnimationAspect': '_qt3_d_animation__q_animation_aspect',
      'QChannelMapper': '_qt3_d_animation__q_channel_mapper',
      'QClock': '_qt3_d_animation__q_clock',
      'QAbstractClipAnimator': '_qt3_d_animation__q_abstract_clip_animator',
      'QAdditiveClipBlend': '_qt3_d_animation__q_additive_clip_blend',
      'QAnimationClip': '_qt3_d_animation__q_animation_clip',
      'QAnimationClipLoader': '_qt3_d_animation__q_animation_clip_loader',
      'QAnimationGroup': '_qt3_d_animation__q_animation_group',
      'QCallbackMapping': '_qt3_d_animation__q_callback_mapping',
      'QChannelMapping': '_qt3_d_animation__q_channel_mapping',
      'QClipBlendValue': '_qt3_d_animation__q_clip_blend_value',
      'QLerpClipBlend': '_qt3_d_animation__q_lerp_clip_blend',
      'QSkeletonMapping': '_qt3_d_animation__q_skeleton_mapping',
      'QAnimationController': '_qt3_d_animation__q_animation_controller',
      'QBlendedClipAnimator': '_qt3_d_animation__q_blended_clip_animator',
      'QClipAnimator': '_qt3_d_animation__q_clip_animator',
      'QKeyFrame': '_qt3_d_animation__q_key_frame',
      'QKeyframeAnimation': '_qt3_d_animation__q_keyframe_animation',
      'QMorphTarget': '_qt3_d_animation__q_morph_target',
      'QMorphingAnimation': '_qt3_d_animation__q_morphing_animation',
      'QVertexBlendAnimation': '_qt3_d_animation__q_vertex_blend_animation',
  }
  #  The namespaces right inside this one, each a package.
  __space_packages__ = ()
  #  The same namespace in the other parts that write in it.
  __also_in__ = ()


  def __getattr__(name: str) -> Any:
    """
    Brings in a class or a namespace of this namespace the first time it is
    asked for, as by 'Qt3DAnimation.QAnimationClipData'. Python calls this
    for a name the package does not hold yet, and what it gives is kept here
    for the next time.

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
    return [*__all__]
