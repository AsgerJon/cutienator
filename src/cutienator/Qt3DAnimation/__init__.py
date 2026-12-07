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
      ('_qt3_d_animation__animation__abstract_evaluate_clip_animator_job',
       'AbstractEvaluateClipAnimatorJob'):
          'Qt3DAnimation.Animation.AbstractEvaluateClipAnimatorJob',
      ('_qt3_d_animation__animation__additive_clip_blend',
       'AdditiveClipBlend'):
          'Qt3DAnimation.Animation.AdditiveClipBlend',
      ('_qt3_d_animation__animation__animation_callback_and_value',
       'AnimationCallbackAndValue'):
          'Qt3DAnimation.Animation.AnimationCallbackAndValue',
      ('_qt3_d_animation__animation__animation_clip',
       'AnimationClip'):
          'Qt3DAnimation.Animation.AnimationClip',
      ('_qt3_d_animation__animation__animation_clip_loader_manager',
       'AnimationClipLoaderManager'):
          'Qt3DAnimation.Animation.AnimationClipLoaderManager',
      ('_qt3_d_animation__animation__animation_record',
       'AnimationRecord'):
          'Qt3DAnimation.Animation.AnimationRecord',
      ('_qt3_d_animation__animation__animation_record',
       'AnimationRecord.TargetChange'):
          'Qt3DAnimation.Animation.AnimationRecord.TargetChange',
      ('_qt3_d_animation__animation__animator_evaluation_data',
       'AnimatorEvaluationData'):
          'Qt3DAnimation.Animation.AnimatorEvaluationData',
      ('_qt3_d_animation__animation__backend_node',
       'BackendNode'):
          'Qt3DAnimation.Animation.BackendNode',
      ('_qt3_d_animation__animation__bezier_evaluator',
       'BezierEvaluator'):
          'Qt3DAnimation.Animation.BezierEvaluator',
      ('_qt3_d_animation__animation__blended_clip_animator',
       'BlendedClipAnimator'):
          'Qt3DAnimation.Animation.BlendedClipAnimator',
      ('_qt3_d_animation__animation__blended_clip_animator_manager',
       'BlendedClipAnimatorManager'):
          'Qt3DAnimation.Animation.BlendedClipAnimatorManager',
      ('_qt3_d_animation__animation__build_blend_trees_job',
       'BuildBlendTreesJob'):
          'Qt3DAnimation.Animation.BuildBlendTreesJob',
      ('_qt3_d_animation__animation__channel',
       'Channel'):
          'Qt3DAnimation.Animation.Channel',
      ('_qt3_d_animation__animation__channel_component',
       'ChannelComponent'):
          'Qt3DAnimation.Animation.ChannelComponent',
      ('_qt3_d_animation__animation__channel_mapper',
       'ChannelMapper'):
          'Qt3DAnimation.Animation.ChannelMapper',
      ('_qt3_d_animation__animation__channel_mapper_manager',
       'ChannelMapperManager'):
          'Qt3DAnimation.Animation.ChannelMapperManager',
      ('_qt3_d_animation__animation__channel_mapping',
       'ChannelMapping'):
          'Qt3DAnimation.Animation.ChannelMapping',
      ('_qt3_d_animation__animation__channel_mapping_manager',
       'ChannelMappingManager'):
          'Qt3DAnimation.Animation.ChannelMappingManager',
      ('_qt3_d_animation__animation__channel_name_and_type',
       'ChannelNameAndType'):
          'Qt3DAnimation.Animation.ChannelNameAndType',
      ('_qt3_d_animation__animation__clip_animator',
       'ClipAnimator'):
          'Qt3DAnimation.Animation.ClipAnimator',
      ('_qt3_d_animation__animation__clip_animator_manager',
       'ClipAnimatorManager'):
          'Qt3DAnimation.Animation.ClipAnimatorManager',
      ('_qt3_d_animation__animation__clip_blend_node',
       'ClipBlendNode'):
          'Qt3DAnimation.Animation.ClipBlendNode',
      ('_qt3_d_animation__animation__clip_blend_node_manager',
       'ClipBlendNodeManager'):
          'Qt3DAnimation.Animation.ClipBlendNodeManager',
      ('_qt3_d_animation__animation__clip_blend_node_visitor',
       'ClipBlendNodeVisitor'):
          'Qt3DAnimation.Animation.ClipBlendNodeVisitor',
      ('_qt3_d_animation__animation__clip_blend_value',
       'ClipBlendValue'):
          'Qt3DAnimation.Animation.ClipBlendValue',
      ('_qt3_d_animation__animation__clip_evaluation_data',
       'ClipEvaluationData'):
          'Qt3DAnimation.Animation.ClipEvaluationData',
      ('_qt3_d_animation__animation__clip_format',
       'ClipFormat'):
          'Qt3DAnimation.Animation.ClipFormat',
      ('_qt3_d_animation__animation__clock',
       'Clock'):
          'Qt3DAnimation.Animation.Clock',
      ('_qt3_d_animation__animation__clock_manager',
       'ClockManager'):
          'Qt3DAnimation.Animation.ClockManager',
      ('_qt3_d_animation__animation__component_value',
       'ComponentValue'):
          'Qt3DAnimation.Animation.ComponentValue',
      ('_qt3_d_animation__animation__evaluate_blend_clip_animator_job',
       'EvaluateBlendClipAnimatorJob'):
          'Qt3DAnimation.Animation.EvaluateBlendClipAnimatorJob',
      ('_qt3_d_animation__animation__evaluate_clip_animator_job',
       'EvaluateClipAnimatorJob'):
          'Qt3DAnimation.Animation.EvaluateClipAnimatorJob',
      ('_qt3_d_animation__animation__f_curve',
       'FCurve'):
          'Qt3DAnimation.Animation.FCurve',
      ('_qt3_d_animation__animation__find_running_clip_animators_job',
       'FindRunningClipAnimatorsJob'):
          'Qt3DAnimation.Animation.FindRunningClipAnimatorsJob',
      ('_qt3_d_animation__animation__function_range_finder',
       'FunctionRangeFinder'):
          'Qt3DAnimation.Animation.FunctionRangeFinder',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter'):
          'Qt3DAnimation.Animation.GLTFImporter',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.AccessorData'):
          'Qt3DAnimation.Animation.GLTFImporter.AccessorData',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.Animation'):
          'Qt3DAnimation.Animation.GLTFImporter.Animation',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.AnimationNameAndChannels'):
          'Qt3DAnimation.Animation.GLTFImporter.AnimationNameAndChannels',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.BufferData'):
          'Qt3DAnimation.Animation.GLTFImporter.BufferData',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.BufferView'):
          'Qt3DAnimation.Animation.GLTFImporter.BufferView',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.Channel'):
          'Qt3DAnimation.Animation.GLTFImporter.Channel',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.Node'):
          'Qt3DAnimation.Animation.GLTFImporter.Node',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.RawData'):
          'Qt3DAnimation.Animation.GLTFImporter.RawData',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.Sampler'):
          'Qt3DAnimation.Animation.GLTFImporter.Sampler',
      ('_qt3_d_animation__animation__g_l_t_f_importer',
       'GLTFImporter.Skin'):
          'Qt3DAnimation.Animation.GLTFImporter.Skin',
      ('_qt3_d_animation__animation__handler',
       'Handler'):
          'Qt3DAnimation.Animation.Handler',
      ('_qt3_d_animation__animation__keyframe',
       'Keyframe'):
          'Qt3DAnimation.Animation.Keyframe',
      ('_qt3_d_animation__animation__lerp_clip_blend',
       'LerpClipBlend'):
          'Qt3DAnimation.Animation.LerpClipBlend',
      ('_qt3_d_animation__animation__load_animation_clip_job',
       'LoadAnimationClipJob'):
          'Qt3DAnimation.Animation.LoadAnimationClipJob',
      ('_qt3_d_animation__animation__mapping_data',
       'MappingData'):
          'Qt3DAnimation.Animation.MappingData',
      ('_qt3_d_animation__animation__skeleton',
       'Skeleton'):
          'Qt3DAnimation.Animation.Skeleton',
      ('_qt3_d_animation__animation__skeleton_manager',
       'SkeletonManager'):
          'Qt3DAnimation.Animation.SkeletonManager',
      ('_qt3_d_animation__q_abstract_animation',
       'QAbstractAnimation'):
          'Qt3DAnimation.QAbstractAnimation',
      ('_qt3_d_animation__q_abstract_animation_clip',
       'QAbstractAnimationClip'):
          'Qt3DAnimation.QAbstractAnimationClip',
      ('_qt3_d_animation__q_abstract_animation_clip_private',
       'QAbstractAnimationClipPrivate'):
          'Qt3DAnimation.QAbstractAnimationClipPrivate',
      ('_qt3_d_animation__q_abstract_animation_private',
       'QAbstractAnimationPrivate'):
          'Qt3DAnimation.QAbstractAnimationPrivate',
      ('_qt3_d_animation__q_abstract_channel_mapping',
       'QAbstractChannelMapping'):
          'Qt3DAnimation.QAbstractChannelMapping',
      ('_qt3_d_animation__q_abstract_channel_mapping_data',
       'QAbstractChannelMappingData'):
          'Qt3DAnimation.QAbstractChannelMappingData',
      ('_qt3_d_animation__q_abstract_channel_mapping_private',
       'QAbstractChannelMappingPrivate'):
          'Qt3DAnimation.QAbstractChannelMappingPrivate',
      ('_qt3_d_animation__q_abstract_clip_animator',
       'QAbstractClipAnimator'):
          'Qt3DAnimation.QAbstractClipAnimator',
      ('_qt3_d_animation__q_abstract_clip_animator_data',
       'QAbstractClipAnimatorData'):
          'Qt3DAnimation.QAbstractClipAnimatorData',
      ('_qt3_d_animation__q_abstract_clip_animator_private',
       'QAbstractClipAnimatorPrivate'):
          'Qt3DAnimation.QAbstractClipAnimatorPrivate',
      ('_qt3_d_animation__q_abstract_clip_blend_node',
       'QAbstractClipBlendNode'):
          'Qt3DAnimation.QAbstractClipBlendNode',
      ('_qt3_d_animation__q_abstract_clip_blend_node_private',
       'QAbstractClipBlendNodePrivate'):
          'Qt3DAnimation.QAbstractClipBlendNodePrivate',
      ('_qt3_d_animation__q_additive_clip_blend',
       'QAdditiveClipBlend'):
          'Qt3DAnimation.QAdditiveClipBlend',
      ('_qt3_d_animation__q_additive_clip_blend_data',
       'QAdditiveClipBlendData'):
          'Qt3DAnimation.QAdditiveClipBlendData',
      ('_qt3_d_animation__q_additive_clip_blend_private',
       'QAdditiveClipBlendPrivate'):
          'Qt3DAnimation.QAdditiveClipBlendPrivate',
      ('_qt3_d_animation__q_animation_aspect',
       'QAnimationAspect'):
          'Qt3DAnimation.QAnimationAspect',
      ('_qt3_d_animation__q_animation_aspect_private',
       'QAnimationAspectPrivate'):
          'Qt3DAnimation.QAnimationAspectPrivate',
      ('_qt3_d_animation__q_animation_callback',
       'QAnimationCallback'):
          'Qt3DAnimation.QAnimationCallback',
      ('_qt3_d_animation__q_animation_clip',
       'QAnimationClip'):
          'Qt3DAnimation.QAnimationClip',
      ('_qt3_d_animation__q_animation_clip_change_data',
       'QAnimationClipChangeData'):
          'Qt3DAnimation.QAnimationClipChangeData',
      ('_qt3_d_animation__q_animation_clip_data',
       'QAnimationClipData'):
          'Qt3DAnimation.QAnimationClipData',
      ('_qt3_d_animation__q_animation_clip_loader',
       'QAnimationClipLoader'):
          'Qt3DAnimation.QAnimationClipLoader',
      ('_qt3_d_animation__q_animation_clip_loader_data',
       'QAnimationClipLoaderData'):
          'Qt3DAnimation.QAnimationClipLoaderData',
      ('_qt3_d_animation__q_animation_clip_loader_private',
       'QAnimationClipLoaderPrivate'):
          'Qt3DAnimation.QAnimationClipLoaderPrivate',
      ('_qt3_d_animation__q_animation_clip_private',
       'QAnimationClipPrivate'):
          'Qt3DAnimation.QAnimationClipPrivate',
      ('_qt3_d_animation__q_animation_controller',
       'QAnimationController'):
          'Qt3DAnimation.QAnimationController',
      ('_qt3_d_animation__q_animation_controller_private',
       'QAnimationControllerPrivate'):
          'Qt3DAnimation.QAnimationControllerPrivate',
      ('_qt3_d_animation__q_animation_group',
       'QAnimationGroup'):
          'Qt3DAnimation.QAnimationGroup',
      ('_qt3_d_animation__q_animation_group_private',
       'QAnimationGroupPrivate'):
          'Qt3DAnimation.QAnimationGroupPrivate',
      ('_qt3_d_animation__q_blended_clip_animator',
       'QBlendedClipAnimator'):
          'Qt3DAnimation.QBlendedClipAnimator',
      ('_qt3_d_animation__q_blended_clip_animator_data',
       'QBlendedClipAnimatorData'):
          'Qt3DAnimation.QBlendedClipAnimatorData',
      ('_qt3_d_animation__q_blended_clip_animator_private',
       'QBlendedClipAnimatorPrivate'):
          'Qt3DAnimation.QBlendedClipAnimatorPrivate',
      ('_qt3_d_animation__q_callback_mapping',
       'QCallbackMapping'):
          'Qt3DAnimation.QCallbackMapping',
      ('_qt3_d_animation__q_callback_mapping_data',
       'QCallbackMappingData'):
          'Qt3DAnimation.QCallbackMappingData',
      ('_qt3_d_animation__q_callback_mapping_private',
       'QCallbackMappingPrivate'):
          'Qt3DAnimation.QCallbackMappingPrivate',
      ('_qt3_d_animation__q_channel', 'QChannel'): 'Qt3DAnimation.QChannel',
      ('_qt3_d_animation__q_channel_component',
       'QChannelComponent'):
          'Qt3DAnimation.QChannelComponent',
      ('_qt3_d_animation__q_channel_mapper',
       'QChannelMapper'):
          'Qt3DAnimation.QChannelMapper',
      ('_qt3_d_animation__q_channel_mapper_data',
       'QChannelMapperData'):
          'Qt3DAnimation.QChannelMapperData',
      ('_qt3_d_animation__q_channel_mapper_private',
       'QChannelMapperPrivate'):
          'Qt3DAnimation.QChannelMapperPrivate',
      ('_qt3_d_animation__q_channel_mapping',
       'QChannelMapping'):
          'Qt3DAnimation.QChannelMapping',
      ('_qt3_d_animation__q_channel_mapping_data',
       'QChannelMappingData'):
          'Qt3DAnimation.QChannelMappingData',
      ('_qt3_d_animation__q_channel_mapping_private',
       'QChannelMappingPrivate'):
          'Qt3DAnimation.QChannelMappingPrivate',
      ('_qt3_d_animation__q_clip_animator',
       'QClipAnimator'):
          'Qt3DAnimation.QClipAnimator',
      ('_qt3_d_animation__q_clip_animator_data',
       'QClipAnimatorData'):
          'Qt3DAnimation.QClipAnimatorData',
      ('_qt3_d_animation__q_clip_animator_private',
       'QClipAnimatorPrivate'):
          'Qt3DAnimation.QClipAnimatorPrivate',
      ('_qt3_d_animation__q_clip_blend_value',
       'QClipBlendValue'):
          'Qt3DAnimation.QClipBlendValue',
      ('_qt3_d_animation__q_clip_blend_value_data',
       'QClipBlendValueData'):
          'Qt3DAnimation.QClipBlendValueData',
      ('_qt3_d_animation__q_clip_blend_value_private',
       'QClipBlendValuePrivate'):
          'Qt3DAnimation.QClipBlendValuePrivate',
      ('_qt3_d_animation__q_clock', 'QClock'): 'Qt3DAnimation.QClock',
      ('_qt3_d_animation__q_clock_data',
       'QClockData'):
          'Qt3DAnimation.QClockData',
      ('_qt3_d_animation__q_clock_private',
       'QClockPrivate'):
          'Qt3DAnimation.QClockPrivate',
      ('_qt3_d_animation__q_key_frame',
       'QKeyFrame'):
          'Qt3DAnimation.QKeyFrame',
      ('_qt3_d_animation__q_keyframe_animation',
       'QKeyframeAnimation'):
          'Qt3DAnimation.QKeyframeAnimation',
      ('_qt3_d_animation__q_keyframe_animation_private',
       'QKeyframeAnimationPrivate'):
          'Qt3DAnimation.QKeyframeAnimationPrivate',
      ('_qt3_d_animation__q_lerp_clip_blend',
       'QLerpClipBlend'):
          'Qt3DAnimation.QLerpClipBlend',
      ('_qt3_d_animation__q_lerp_clip_blend_data',
       'QLerpClipBlendData'):
          'Qt3DAnimation.QLerpClipBlendData',
      ('_qt3_d_animation__q_lerp_clip_blend_private',
       'QLerpClipBlendPrivate'):
          'Qt3DAnimation.QLerpClipBlendPrivate',
      ('_qt3_d_animation__q_morph_target',
       'QMorphTarget'):
          'Qt3DAnimation.QMorphTarget',
      ('_qt3_d_animation__q_morph_target_private',
       'QMorphTargetPrivate'):
          'Qt3DAnimation.QMorphTargetPrivate',
      ('_qt3_d_animation__q_morphing_animation',
       'QMorphingAnimation'):
          'Qt3DAnimation.QMorphingAnimation',
      ('_qt3_d_animation__q_morphing_animation_private',
       'QMorphingAnimationPrivate'):
          'Qt3DAnimation.QMorphingAnimationPrivate',
      ('_qt3_d_animation__q_skeleton_mapping',
       'QSkeletonMapping'):
          'Qt3DAnimation.QSkeletonMapping',
      ('_qt3_d_animation__q_skeleton_mapping_data',
       'QSkeletonMappingData'):
          'Qt3DAnimation.QSkeletonMappingData',
      ('_qt3_d_animation__q_skeleton_mapping_private',
       'QSkeletonMappingPrivate'):
          'Qt3DAnimation.QSkeletonMappingPrivate',
      ('_qt3_d_animation__q_vertex_blend_animation',
       'QVertexBlendAnimation'):
          'Qt3DAnimation.QVertexBlendAnimation',
      ('_qt3_d_animation__q_vertex_blend_animation_private',
       'QVertexBlendAnimationPrivate'):
          'Qt3DAnimation.QVertexBlendAnimationPrivate',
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
