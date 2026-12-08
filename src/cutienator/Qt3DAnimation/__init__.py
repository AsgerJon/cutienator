"""
The 'cutienator.Qt3DAnimation' package provides the cute classes of the
part of Qt named Qt3DAnimation, under the name PySide6 has for it.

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
    'Qt3DAnimation',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from . import Qt3DAnimation
else:
  #  Where each class is: the file that is brought in the first
  #  time the class is asked for.
  __class_files__ = {
  }
  #  The namespaces of the part, each a package of its own.
  __space_packages__ = ('Qt3DAnimation',)
  #  The name each class of the part goes by where it is not the
  #  name of its class statement, by its file and its qualified
  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_qt3_d_animation__q_abstract_animation',
       'QAbstractAnimation'):
          'Qt3DAnimation.QAbstractAnimation',
      ('_qt3_d_animation__q_abstract_animation_clip',
       'QAbstractAnimationClip'):
          'Qt3DAnimation.QAbstractAnimationClip',
      ('_qt3_d_animation__q_abstract_channel_mapping',
       'QAbstractChannelMapping'):
          'Qt3DAnimation.QAbstractChannelMapping',
      ('_qt3_d_animation__q_abstract_clip_animator',
       'QAbstractClipAnimator'):
          'Qt3DAnimation.QAbstractClipAnimator',
      ('_qt3_d_animation__q_abstract_clip_blend_node',
       'QAbstractClipBlendNode'):
          'Qt3DAnimation.QAbstractClipBlendNode',
      ('_qt3_d_animation__q_additive_clip_blend',
       'QAdditiveClipBlend'):
          'Qt3DAnimation.QAdditiveClipBlend',
      ('_qt3_d_animation__q_animation_aspect',
       'QAnimationAspect'):
          'Qt3DAnimation.QAnimationAspect',
      ('_qt3_d_animation__q_animation_callback',
       'QAnimationCallback'):
          'Qt3DAnimation.QAnimationCallback',
      ('_qt3_d_animation__q_animation_clip',
       'QAnimationClip'):
          'Qt3DAnimation.QAnimationClip',
      ('_qt3_d_animation__q_animation_clip_data',
       'QAnimationClipData'):
          'Qt3DAnimation.QAnimationClipData',
      ('_qt3_d_animation__q_animation_clip_loader',
       'QAnimationClipLoader'):
          'Qt3DAnimation.QAnimationClipLoader',
      ('_qt3_d_animation__q_animation_controller',
       'QAnimationController'):
          'Qt3DAnimation.QAnimationController',
      ('_qt3_d_animation__q_animation_group',
       'QAnimationGroup'):
          'Qt3DAnimation.QAnimationGroup',
      ('_qt3_d_animation__q_blended_clip_animator',
       'QBlendedClipAnimator'):
          'Qt3DAnimation.QBlendedClipAnimator',
      ('_qt3_d_animation__q_callback_mapping',
       'QCallbackMapping'):
          'Qt3DAnimation.QCallbackMapping',
      ('_qt3_d_animation__q_channel', 'QChannel'): 'Qt3DAnimation.QChannel',
      ('_qt3_d_animation__q_channel_component',
       'QChannelComponent'):
          'Qt3DAnimation.QChannelComponent',
      ('_qt3_d_animation__q_channel_mapper',
       'QChannelMapper'):
          'Qt3DAnimation.QChannelMapper',
      ('_qt3_d_animation__q_channel_mapping',
       'QChannelMapping'):
          'Qt3DAnimation.QChannelMapping',
      ('_qt3_d_animation__q_clip_animator',
       'QClipAnimator'):
          'Qt3DAnimation.QClipAnimator',
      ('_qt3_d_animation__q_clip_blend_value',
       'QClipBlendValue'):
          'Qt3DAnimation.QClipBlendValue',
      ('_qt3_d_animation__q_clock', 'QClock'): 'Qt3DAnimation.QClock',
      ('_qt3_d_animation__q_key_frame',
       'QKeyFrame'):
          'Qt3DAnimation.QKeyFrame',
      ('_qt3_d_animation__q_keyframe_animation',
       'QKeyframeAnimation'):
          'Qt3DAnimation.QKeyframeAnimation',
      ('_qt3_d_animation__q_lerp_clip_blend',
       'QLerpClipBlend'):
          'Qt3DAnimation.QLerpClipBlend',
      ('_qt3_d_animation__q_morph_target',
       'QMorphTarget'):
          'Qt3DAnimation.QMorphTarget',
      ('_qt3_d_animation__q_morphing_animation',
       'QMorphingAnimation'):
          'Qt3DAnimation.QMorphingAnimation',
      ('_qt3_d_animation__q_skeleton_mapping',
       'QSkeletonMapping'):
          'Qt3DAnimation.QSkeletonMapping',
      ('_qt3_d_animation__q_vertex_blend_animation',
       'QVertexBlendAnimation'):
          'Qt3DAnimation.QVertexBlendAnimation',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a class of this part the first time it is asked for,
    as by 'from cutienator.Qt3DAnimation import Qt3DAnimation'. Python calls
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
