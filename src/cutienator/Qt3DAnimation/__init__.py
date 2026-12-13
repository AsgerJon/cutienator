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

  from ._q_animation_clip_data import QAnimationClipData
  from ._q_channel import QChannel
  from ._q_channel_component import QChannelComponent
  from ._q_animation_callback import QAnimationCallback
  from ._q_abstract_animation import QAbstractAnimation
  from ._q_abstract_animation_clip import QAbstractAnimationClip
  from ._q_abstract_channel_mapping import QAbstractChannelMapping
  from ._q_abstract_clip_blend_node import QAbstractClipBlendNode
  from ._q_animation_aspect import QAnimationAspect
  from ._q_channel_mapper import QChannelMapper
  from ._q_clock import QClock
  from ._q_abstract_clip_animator import QAbstractClipAnimator
  from ._q_additive_clip_blend import QAdditiveClipBlend
  from ._q_animation_clip import QAnimationClip
  from ._q_animation_clip_loader import QAnimationClipLoader
  from ._q_animation_group import QAnimationGroup
  from ._q_callback_mapping import QCallbackMapping
  from ._q_channel_mapping import QChannelMapping
  from ._q_clip_blend_value import QClipBlendValue
  from ._q_lerp_clip_blend import QLerpClipBlend
  from ._q_skeleton_mapping import QSkeletonMapping
  from ._q_animation_controller import QAnimationController
  from ._q_blended_clip_animator import QBlendedClipAnimator
  from ._q_clip_animator import QClipAnimator
  from ._q_key_frame import QKeyFrame
  from ._q_keyframe_animation import QKeyframeAnimation
  from ._q_morph_target import QMorphTarget
  from ._q_morphing_animation import QMorphingAnimation
  from ._q_vertex_blend_animation import QVertexBlendAnimation
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'Qt3DAnimation'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QAnimationClipData': '_q_animation_clip_data',
      'QChannel': '_q_channel',
      'QChannelComponent': '_q_channel_component',
      'QAnimationCallback': '_q_animation_callback',
      'QAbstractAnimation': '_q_abstract_animation',
      'QAbstractAnimationClip': '_q_abstract_animation_clip',
      'QAbstractChannelMapping': '_q_abstract_channel_mapping',
      'QAbstractClipBlendNode': '_q_abstract_clip_blend_node',
      'QAnimationAspect': '_q_animation_aspect',
      'QChannelMapper': '_q_channel_mapper',
      'QClock': '_q_clock',
      'QAbstractClipAnimator': '_q_abstract_clip_animator',
      'QAdditiveClipBlend': '_q_additive_clip_blend',
      'QAnimationClip': '_q_animation_clip',
      'QAnimationClipLoader': '_q_animation_clip_loader',
      'QAnimationGroup': '_q_animation_group',
      'QCallbackMapping': '_q_callback_mapping',
      'QChannelMapping': '_q_channel_mapping',
      'QClipBlendValue': '_q_clip_blend_value',
      'QLerpClipBlend': '_q_lerp_clip_blend',
      'QSkeletonMapping': '_q_skeleton_mapping',
      'QAnimationController': '_q_animation_controller',
      'QBlendedClipAnimator': '_q_blended_clip_animator',
      'QClipAnimator': '_q_clip_animator',
      'QKeyFrame': '_q_key_frame',
      'QKeyframeAnimation': '_q_keyframe_animation',
      'QMorphTarget': '_q_morph_target',
      'QMorphingAnimation': '_q_morphing_animation',
      'QVertexBlendAnimation': '_q_vertex_blend_animation',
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
      ('_q_abstract_animation',
       'QAbstractAnimation'):
          'Qt3DAnimation.QAbstractAnimation',
      ('_q_abstract_animation_clip',
       'QAbstractAnimationClip'):
          'Qt3DAnimation.QAbstractAnimationClip',
      ('_q_abstract_channel_mapping',
       'QAbstractChannelMapping'):
          'Qt3DAnimation.QAbstractChannelMapping',
      ('_q_abstract_clip_animator',
       'QAbstractClipAnimator'):
          'Qt3DAnimation.QAbstractClipAnimator',
      ('_q_abstract_clip_blend_node',
       'QAbstractClipBlendNode'):
          'Qt3DAnimation.QAbstractClipBlendNode',
      ('_q_additive_clip_blend',
       'QAdditiveClipBlend'):
          'Qt3DAnimation.QAdditiveClipBlend',
      ('_q_animation_aspect',
       'QAnimationAspect'):
          'Qt3DAnimation.QAnimationAspect',
      ('_q_animation_callback',
       'QAnimationCallback'):
          'Qt3DAnimation.QAnimationCallback',
      ('_q_animation_clip',
       'QAnimationClip'):
          'Qt3DAnimation.QAnimationClip',
      ('_q_animation_clip_data',
       'QAnimationClipData'):
          'Qt3DAnimation.QAnimationClipData',
      ('_q_animation_clip_loader',
       'QAnimationClipLoader'):
          'Qt3DAnimation.QAnimationClipLoader',
      ('_q_animation_controller',
       'QAnimationController'):
          'Qt3DAnimation.QAnimationController',
      ('_q_animation_group',
       'QAnimationGroup'):
          'Qt3DAnimation.QAnimationGroup',
      ('_q_blended_clip_animator',
       'QBlendedClipAnimator'):
          'Qt3DAnimation.QBlendedClipAnimator',
      ('_q_callback_mapping',
       'QCallbackMapping'):
          'Qt3DAnimation.QCallbackMapping',
      ('_q_channel', 'QChannel'): 'Qt3DAnimation.QChannel',
      ('_q_channel_component',
       'QChannelComponent'):
          'Qt3DAnimation.QChannelComponent',
      ('_q_channel_mapper',
       'QChannelMapper'):
          'Qt3DAnimation.QChannelMapper',
      ('_q_channel_mapping',
       'QChannelMapping'):
          'Qt3DAnimation.QChannelMapping',
      ('_q_clip_animator', 'QClipAnimator'): 'Qt3DAnimation.QClipAnimator',
      ('_q_clip_blend_value',
       'QClipBlendValue'):
          'Qt3DAnimation.QClipBlendValue',
      ('_q_clock', 'QClock'): 'Qt3DAnimation.QClock',
      ('_q_key_frame', 'QKeyFrame'): 'Qt3DAnimation.QKeyFrame',
      ('_q_keyframe_animation',
       'QKeyframeAnimation'):
          'Qt3DAnimation.QKeyframeAnimation',
      ('_q_lerp_clip_blend',
       'QLerpClipBlend'):
          'Qt3DAnimation.QLerpClipBlend',
      ('_q_morph_target', 'QMorphTarget'): 'Qt3DAnimation.QMorphTarget',
      ('_q_morphing_animation',
       'QMorphingAnimation'):
          'Qt3DAnimation.QMorphingAnimation',
      ('_q_skeleton_mapping',
       'QSkeletonMapping'):
          'Qt3DAnimation.QSkeletonMapping',
      ('_q_vertex_blend_animation',
       'QVertexBlendAnimation'):
          'Qt3DAnimation.QVertexBlendAnimation',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.Qt3DAnimation import QAnimationClipData'. Python calls
    this for a name the package does not hold yet. A class is brought in with
    its file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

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
