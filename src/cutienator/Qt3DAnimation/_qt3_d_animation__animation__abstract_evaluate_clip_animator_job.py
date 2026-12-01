"""
Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/abstractevaluateclipanimatorjob_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import WAIT
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class AbstractEvaluateClipAnimatorJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's
  Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob: a plain Python
  object standing in front of one C++
  Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  No function of Qt's
  Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob yet. None can be
  made from Python: one comes out of a function of another class that gives
  one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob::
    setPostFrameData(const AnimationRecord &record, const
    QVector<AnimationCallbackAndValue> &callbacks)': names
    'QVector<Qt3DAnimation::Animation::AnimationCallbackAndValue>', which has
    no cute class yet.

  What has no ritual
  ------------------

  3 of the 4 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here; 1 the class is abstract, so C++ cannot make one, and
  the C++ class of ours does not fill in every function it leaves open.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob is
    created at the first use, not by
    'Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob.
  - Each name of Qt's
    Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob that has no
    cute function yet, '__init__', 'setPostFrameData', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob::
    AbstractEvaluateClipAnimatorJob()': the class is abstract, so C++ cannot
    make one, and the C++ class of ours does not fill in every function it
    leaves open.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.AbstractEvaluateClipAnimatorJob.__init__' "
        "has no cute function yet. Qt's "
        "'Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob::Abstrac"
        "tEvaluateClipAnimatorJob()': the class is abstract, so C++ cannot "
        "make one, and the C++ class of ours does not fill in every "
        "function it leaves open.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def setPostFrameData(*__, **_) -> Never:
    """
    Qt's 'void Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob::
    setPostFrameData(const AnimationRecord &record, const
    QVector<AnimationCallbackAndValue> &callbacks)': names
    'QVector<Qt3DAnimation::Animation::AnimationCallbackAndValue>', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.AbstractEvaluateClipAnimatorJob.setPostFra"
        "meData' has no cute function yet. Qt's 'void "
        "Qt3DAnimation::Animation::AbstractEvaluateClipAnimatorJob::setPostF"
        "rameData(const AnimationRecord &record, const "
        "QVector<AnimationCallbackAndValue> &callbacks)': names "
        "'QVector<Qt3DAnimation::Animation::AnimationCallbackAndValue>', "
        "which has no cute class yet.")
