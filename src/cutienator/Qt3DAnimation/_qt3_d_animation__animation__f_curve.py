"""
Qt3DAnimation::Animation::FCurve binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/fcurve_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DAnimation::Animation::FCurve to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QJsonObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonObject = WAIT['QJsonObject']


class FCurve(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::FCurve: a plain Python
  object standing in front of one C++ Qt3DAnimation::Animation::FCurve.

  C++ hands a Qt3DAnimation::Animation::FCurve around as a copy, so every C++
  Qt3DAnimation::Animation::FCurve behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::FCurve that has a ritual
  and that Python can call so far, 10 names in all: 'keyframeCount',
  'appendKeyframe', 'clearKeyframes', 'localTime', 'keyframe', 'startTime',
  'endTime', 'lowerKeyframeBound', 'read', 'setFromQChannelComponent'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::FCurve that Python can read are attributes, 3 in
  all: 'm_localTimes', 'm_keyframes', 'm_rangeFinder'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Keyframe &Qt3DAnimation::Animation::FCurve::keyframe(int index)':
    takes in Python what 'const Keyframe
    &Qt3DAnimation::Animation::FCurve::keyframe(int index) const' takes.
  - Qt's 'Qt3DAnimation::Animation::FCurve::~FCurve()': the destructor:
    Python removes its C++ Qt3DAnimation::Animation::FCurve by it, and has no
    other use for it.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 3 leans on 'Qt3DAnimation; 1 takes or
  gives a type that cannot be passed yet.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::FCurve is created at the first use, not
    by 'Qt3DAnimation::Animation::FCurve(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::FCurve back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::FCurve.
  - Each name of Qt's Qt3DAnimation::Animation::FCurve that has no cute
    function yet, 'evaluateAtTime', 'evaluateAtTimeAsSlerp', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::FCurve'

  #  Qt's '~Qt3DAnimation::Animation::FCurve()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DAnimation::Animation::FCurve behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation9Animation6FCurveD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::FCurve, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_localTimes = Field()
  m_keyframes = Field()
  m_rangeFinder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_localTimes.GET
  def _getM_localTimes(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float>
    Qt3DAnimation::Animation::FCurve::m_localTimes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::Animation::FCurve. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<float>
    #      Qt3DAnimation::Animation::FCurve::m_localTimes
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation6FCurve12m_localTimes',
    )
    return QList['float']._cuteInside(address, self)

  @m_keyframes.GET
  def _getM_keyframes(self) -> QList[Qt3DAnimation.Animation.Keyframe]:
    """
    Reads Qt's data member 'QList<Qt3DAnimation::Animation::Keyframe>
    Qt3DAnimation::Animation::FCurve::m_keyframes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::Animation::FCurve. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Keyframe>
    #      Qt3DAnimation::Animation::FCurve::m_keyframes
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation6FCurve11m_keyframes',
    )
    return QList[Qt3DAnimation.Animation.Keyframe]._cuteInside(address, self)

  @m_rangeFinder.GET
  def _getM_rangeFinder(self) -> Qt3DAnimation.Animation.FunctionRangeFinder:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::FunctionRangeFinder
    Qt3DAnimation::Animation::FCurve::m_rangeFinder' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::Animation::FCurve. It keeps this object alive while it is
    held.
    """
    #  reads the data member FunctionRangeFinder
    #      Qt3DAnimation::Animation::FCurve::m_rangeFinder
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation6FCurve13m_rangeFinder',
    )
    return Qt3DAnimation.Animation.FunctionRangeFinder._cuteInside(address, self)

  def keyframeCount(self) -> int:
    """
    Calls Qt's 'int Qt3DAnimation::Animation::FCurve::keyframeCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#keyframeCount
    """
    #  int Qt3DAnimation::Animation::FCurve::keyframeCount() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation6FCurve13keyframeCountEv',
    )

  @overload(int)
  def localTime(self, index: int) -> float:
    """
    Calls Qt's 'const float &Qt3DAnimation::Animation::FCurve::localTime(int
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#localTime

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  const float &Qt3DAnimation::Animation::FCurve::localTime(int index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation6FCurve9localTimeEi', index,
    )

  @overload(int)
  def keyframe(self, index: int) -> Qt3DAnimation.Animation.Keyframe:
    """
    Calls Qt's 'const Keyframe
    &Qt3DAnimation::Animation::FCurve::keyframe(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#keyframe

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Qt3DAnimation.Animation.Keyframe
      A new cute Qt3DAnimation::Animation::Keyframe around the copy Qt gave
      back. Python owns it.
    """
    #  const Keyframe &Qt3DAnimation::Animation::FCurve::keyframe(int index)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation6FCurve8keyframeEi', index,
    )
    return Qt3DAnimation.Animation.Keyframe._cuteOwning(address)

  def startTime(self) -> float:
    """
    Calls Qt's 'float Qt3DAnimation::Animation::FCurve::startTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#startTime
    """
    #  float Qt3DAnimation::Animation::FCurve::startTime() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation6FCurve9startTimeEv',
    )

  def endTime(self) -> float:
    """
    Calls Qt's 'float Qt3DAnimation::Animation::FCurve::endTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#endTime
    """
    #  float Qt3DAnimation::Animation::FCurve::endTime() const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation6FCurve7endTimeEv',
    )

  @overload(float)
  def lowerKeyframeBound(self, localTime: float) -> int:
    """
    Calls Qt's 'int
    Qt3DAnimation::Animation::FCurve::lowerKeyframeBound(float localTime)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html

    Parameters
    ----------

    localTime : float
      Passed on as it is.
    """
    #  int Qt3DAnimation::Animation::FCurve::lowerKeyframeBound(float
    #      localTime) const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation6FCurve18lowerKeyframeBoundEf',
        localTime,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_localTimes.SET
  def _setM_localTimes(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float>
    Qt3DAnimation::Animation::FCurve::m_localTimes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_localTimes', value, QList['float'])
    #  writes the data member QList<float>
    #      Qt3DAnimation::Animation::FCurve::m_localTimes
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation6FCurve12m_localTimes',
        self._valueOf(value),
    )

  @m_keyframes.SET
  def _setM_keyframes(
      self,
      value: QList[Qt3DAnimation.Animation.Keyframe],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DAnimation::Animation::Keyframe>
    Qt3DAnimation::Animation::FCurve::m_keyframes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.Animation.Keyframe](value)
    if not isinstance(value, QList[Qt3DAnimation.Animation.Keyframe]):
      raise TypeException(
          'm_keyframes', value, QList[Qt3DAnimation.Animation.Keyframe])
    #  writes the data member QList<Keyframe>
    #      Qt3DAnimation::Animation::FCurve::m_keyframes
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation6FCurve11m_keyframes',
        self._valueOf(value),
    )

  @m_rangeFinder.SET
  def _setM_rangeFinder(
      self,
      value: Qt3DAnimation.Animation.FunctionRangeFinder,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::Animation::FunctionRangeFinder
    Qt3DAnimation::Animation::FCurve::m_rangeFinder'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.Animation.FunctionRangeFinder):
      raise TypeException(
          'm_rangeFinder', value, Qt3DAnimation.Animation.FunctionRangeFinder)
    #  writes the data member FunctionRangeFinder
    #      Qt3DAnimation::Animation::FCurve::m_rangeFinder
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation6FCurve13m_rangeFinder',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DAnimation.QChannelComponent'])
  def setFromQChannelComponent(
      self,
      qcc: Qt3DAnimation.QChannelComponent,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::Animation::FCurve::setFromQChannelComponent(const
    QChannelComponent &qcc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html

    Parameters
    ----------

    qcc : Qt3DAnimation.QChannelComponent
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QChannelComponent, which stays Python's own.
    """
    #  void Qt3DAnimation::Animation::FCurve::setFromQChannelComponent(const
    #      QChannelComponent &qcc)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation6FCurve24setFromQChannelComponen'
        'tERKNS_17QChannelComponentE',
        self._valueOf(qcc),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FCurve:
    """
    Gives a new Qt3DAnimation::Animation::FCurve made by Qt's copy
    constructor: a C++ Qt3DAnimation::Animation::FCurve of its own, which
    Python owns, holding what this one holds.
    """
    return FCurve(self)

  def __deepcopy__(self, memo: dict) -> FCurve:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::FCurve whole."""
    return FCurve(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::FCurve::FCurve()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#FCurve
    """
    #  Qt3DAnimation::Animation::FCurve::FCurve()
    self._noteCreation(FCurve, lambda: Rituals.call(
        'ritual_ZN13Qt3DAnimation9Animation6FCurveC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FCurve) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::FCurve::FCurve(const
    Qt3DAnimation::Animation::FCurve &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#FCurve

    Parameters
    ----------

    other : FCurve
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::FCurve, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::FCurve::FCurve(const
    #      Qt3DAnimation::Animation::FCurve &other)
    self._noteCreation(FCurve, lambda: Rituals.call(
        'ritual_ZN13Qt3DAnimation9Animation6FCurveC1ERKS1_',
        self._valueOf(other),
    ))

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

  @overload(float, WAIT['Qt3DAnimation.Animation.Keyframe'])
  def appendKeyframe(
      self,
      localTime: float,
      keyframe: Qt3DAnimation.Animation.Keyframe,
  ) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::FCurve::appendKeyframe(float
    localTime, const Keyframe &keyframe)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#appendKeyframe

    Parameters
    ----------

    localTime : float
      Passed on as it is.

    keyframe : Qt3DAnimation.Animation.Keyframe
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::Keyframe, which stays Python's own.
    """
    #  void Qt3DAnimation::Animation::FCurve::appendKeyframe(float localTime,
    #      const Keyframe &keyframe)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation6FCurve14appendKeyframeEfRKNS0_8'
        'KeyframeE',
        localTime, self._valueOf(keyframe),
    )

  def clearKeyframes(self) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::FCurve::clearKeyframes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#clearKeyframes
    """
    #  void Qt3DAnimation::Animation::FCurve::clearKeyframes()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation6FCurve14clearKeyframesEv',
    )

  @overload(QJsonObject)
  def read(self, json: QJsonObject) -> None:
    """
    Calls Qt's 'void Qt3DAnimation::Animation::FCurve::read(const QJsonObject
    &json)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-fcurve.html#read

    Parameters
    ----------

    json : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  void Qt3DAnimation::Animation::FCurve::read(const QJsonObject &json)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation9Animation6FCurve4readERK11QJsonObject',
        self._valueOf(json),
    )

  @staticmethod
  def evaluateAtTime(*__, **_) -> Never:
    """
    - Qt's 'float Qt3DAnimation::Animation::FCurve::evaluateAtTime(float
      localTime) const': leans on
      'Qt3DAnimation::Animation::BezierEvaluator::findCubicRoots(float
      const*, float*)', which Qt's source does not mark for use from outside
      Qt and has no code for that could be taken.
    - Qt's 'float Qt3DAnimation::Animation::FCurve::evaluateAtTime(float
      localTime, int lowerBound) const': leans on
      'Qt3DAnimation::Animation::BezierEvaluator::findCubicRoots(float
      const*, float*)', which Qt's source does not mark for use from outside
      Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.FCurve.evaluateAtTime' has no cute "
        "function yet. Qt's 'float "
        "Qt3DAnimation::Animation::FCurve::evaluateAtTime(float localTime) "
        "const': leans on "
        "'Qt3DAnimation::Animation::BezierEvaluator::findCubicRoots(float "
        "const*, float*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken. Qt's 'float "
        "Qt3DAnimation::Animation::FCurve::evaluateAtTime(float localTime, "
        "int lowerBound) const': leans on "
        "'Qt3DAnimation::Animation::BezierEvaluator::findCubicRoots(float "
        "const*, float*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def evaluateAtTimeAsSlerp(*__, **_) -> Never:
    """
    Qt's 'float Qt3DAnimation::Animation::FCurve::evaluateAtTimeAsSlerp(float
    localTime, int lowerBound, float halfTheta, float sinHalfTheta, float
    reverseQ1) const': leans on
    'Qt3DAnimation::Animation::BezierEvaluator::findCubicRoots(float const*,
    float*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.FCurve.evaluateAtTimeAsSlerp' has no cute "
        "function yet. Qt's 'float "
        "Qt3DAnimation::Animation::FCurve::evaluateAtTimeAsSlerp(float "
        "localTime, int lowerBound, float halfTheta, float sinHalfTheta, "
        "float reverseQ1) const': leans on "
        "'Qt3DAnimation::Animation::BezierEvaluator::findCubicRoots(float "
        "const*, float*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")
