"""
Qt3DAnimation::Animation::Keyframe binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/keyframe_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::Keyframe to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DAnimation


class Keyframe(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::Keyframe: a plain Python
  object standing in front of one C++ Qt3DAnimation::Animation::Keyframe.

  C++ hands a Qt3DAnimation::Animation::Keyframe around as a copy, so every
  C++ Qt3DAnimation::Animation::Keyframe behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::Animation::Keyframe that has a ritual
  and that Python can call so far, 1 name in all: '__eq__'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::Animation::Keyframe that Python can read are attributes, 4
  in all: 'value', 'leftControlPoint', 'rightControlPoint', 'interpolation';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::Keyframe::~Keyframe()': the destructor:
    Python removes its C++ Qt3DAnimation::Animation::Keyframe by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::Keyframe is created at the first use,
    not by 'Qt3DAnimation::Animation::Keyframe(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::Keyframe back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::Keyframe.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::Keyframe'

  #  Qt's '~Qt3DAnimation::Animation::Keyframe()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::Animation::Keyframe
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation9Animation8KeyframeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::Keyframe, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  value = Field()
  leftControlPoint = Field()
  rightControlPoint = Field()
  interpolation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> float:
    """
    Reads Qt's data member 'float Qt3DAnimation::Animation::Keyframe::value'.
    """
    #  reads the data member float Qt3DAnimation::Animation::Keyframe::value
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation8Keyframe5value',
    )

  @leftControlPoint.GET
  def _getLeftControlPoint(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D
    Qt3DAnimation::Animation::Keyframe::leftControlPoint' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::Keyframe. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector2D
    #      Qt3DAnimation::Animation::Keyframe::leftControlPoint
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation8Keyframe16leftControlPoint',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @rightControlPoint.GET
  def _getRightControlPoint(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D
    Qt3DAnimation::Animation::Keyframe::rightControlPoint' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::Animation::Keyframe. It keeps this object alive while
    it is held.
    """
    #  reads the data member QVector2D
    #      Qt3DAnimation::Animation::Keyframe::rightControlPoint
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation8Keyframe17rightControlPoint',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @interpolation.GET
  def _getInterpolation(self) -> Qt3DAnimation.QKeyFrame.InterpolationType:
    """
    Reads Qt's data member 'Qt3DAnimation::QKeyFrame::InterpolationType
    Qt3DAnimation::Animation::Keyframe::interpolation'.
    """
    #  reads the data member QKeyFrame::InterpolationType
    #      Qt3DAnimation::Animation::Keyframe::interpolation
    return Qt3DAnimation.QKeyFrame.InterpolationType(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation8Keyframe13interpolation',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::Animation::Keyframe::value'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('value', value, int, float)
    #  writes the data member float Qt3DAnimation::Animation::Keyframe::value
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation8Keyframe5value', value,
    )

  @leftControlPoint.SET
  def _setLeftControlPoint(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    Qt3DAnimation::Animation::Keyframe::leftControlPoint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('leftControlPoint', value, QVector2D)
    #  writes the data member QVector2D
    #      Qt3DAnimation::Animation::Keyframe::leftControlPoint
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation8Keyframe16leftControlPoint',
        self._valueOf(value),
    )

  @rightControlPoint.SET
  def _setRightControlPoint(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    Qt3DAnimation::Animation::Keyframe::rightControlPoint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('rightControlPoint', value, QVector2D)
    #  writes the data member QVector2D
    #      Qt3DAnimation::Animation::Keyframe::rightControlPoint
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation8Keyframe17rightControlPoint',
        self._valueOf(value),
    )

  @interpolation.SET
  def _setInterpolation(
      self,
      value: Qt3DAnimation.QKeyFrame.InterpolationType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QKeyFrame::InterpolationType
    Qt3DAnimation::Animation::Keyframe::interpolation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QKeyFrame.InterpolationType):
      raise TypeException(
          'interpolation', value, Qt3DAnimation.QKeyFrame.InterpolationType)
    #  writes the data member QKeyFrame::InterpolationType
    #      Qt3DAnimation::Animation::Keyframe::interpolation
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation8Keyframe13interpolation',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Keyframe:
    """
    Gives a new Qt3DAnimation::Animation::Keyframe made by Qt's copy
    constructor: a C++ Qt3DAnimation::Animation::Keyframe of its own, which
    Python owns, holding what this one holds.
    """
    return Keyframe(self)

  def __deepcopy__(self, memo: dict) -> Keyframe:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::Keyframe whole."""
    return Keyframe(self)

  @overload(THIS)
  def __eq__(self, rhs: Keyframe) -> bool:
    """
    Calls Qt's 'bool Qt3DAnimation::Animation::Keyframe::operator==(const
    Keyframe &rhs) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-keyframe.html#operator==

    Parameters
    ----------

    rhs : Keyframe
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::Keyframe, which stays Python's own.
    """
    #  bool Qt3DAnimation::Animation::Keyframe::operator==(const Keyframe
    #      &rhs) const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation9Animation8KeyframeeqERKS1_',
        self._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::Keyframe::Keyframe()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-keyframe.html#Keyframe
    """
    #  Qt3DAnimation::Animation::Keyframe::Keyframe()
    self._noteCreation(Keyframe, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation9Animation8KeyframeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Keyframe) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::Keyframe::Keyframe(const
    Qt3DAnimation::Animation::Keyframe &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-keyframe.html#Keyframe

    Parameters
    ----------

    other : Keyframe
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::Keyframe, which stays Python's own.
    """
    #  Qt3DAnimation::Animation::Keyframe::Keyframe(const
    #      Qt3DAnimation::Animation::Keyframe &other)
    self._noteCreation(Keyframe, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation8KeyframeC1ERKS1_',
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


#  Qt's 'QList<Qt3DAnimation::Animation::Keyframe>': the list of
#  Qt3DAnimation::Animation::Keyframe, which 'QList[Keyframe]' gives. It is
#  made here, so that there is one as soon as there can be a
#  Qt3DAnimation::Animation::Keyframe.
QList.createSpecialization(
    Keyframe, 'value',
    make='ritual_list_make_Qt3DAnimation__Animation__Keyframe',
    add='ritual_list_add_Qt3DAnimation__Animation__Keyframe',
    size='ritual_list_size_Qt3DAnimation__Animation__Keyframe',
    at='ritual_list_at_Qt3DAnimation__Animation__Keyframe',
    drop='ritual_list_drop_Qt3DAnimation__Animation__Keyframe',
)
