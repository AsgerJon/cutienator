"""
Qt3DAnimation::Animation::AnimationCallbackAndValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/animationutils_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::AnimationCallbackAndValue to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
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
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AnimationCallbackAndValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::AnimationCallbackAndValue:
  a plain Python object standing in front of one C++
  Qt3DAnimation::Animation::AnimationCallbackAndValue.

  C++ hands a Qt3DAnimation::Animation::AnimationCallbackAndValue around as a
  copy, so every C++ Qt3DAnimation::Animation::AnimationCallbackAndValue
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::Animation::AnimationCallbackAndValue
  yet. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DAnimation::Animation::AnimationCallbackAndValue that
  Python can read are attributes, 3 in all: 'callback', 'flags', 'value'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::Animation::AnimationCallbackAndValue::
    ~AnimationCallbackAndValue()': the destructor: Python removes its C++
    Qt3DAnimation::Animation::AnimationCallbackAndValue by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::AnimationCallbackAndValue is created at
    the first use, not by
    'Qt3DAnimation::Animation::AnimationCallbackAndValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::AnimationCallbackAndValue
    back gives a copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::AnimationCallbackAndValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::AnimationCallbackAndValue'

  #  Qt's '~Qt3DAnimation::Animation::AnimationCallbackAndValue()'. Naming it
  #  makes this a value class: Python owns every C++
  #  Qt3DAnimation::Animation::AnimationCallbackAndValue behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation9Animation25AnimationCallbackAndValueD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DAnimation::Animation::AnimationCallbackAndValue, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  callback = Field()
  flags = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @callback.GET
  def _getCallback(self) -> Optional[Qt3DAnimation.QAnimationCallback]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::Animation::AnimationCallbackAndValue::callback'.
    """
    #  reads the data member QAnimationCallback *
    #      Qt3DAnimation::Animation::AnimationCallbackAndValue::callback
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation25AnimationCallbackAndValue8ca'
        'llback',
    )
    return Qt3DAnimation.QAnimationCallback._cuteAt(address)

  @flags.GET
  def _getFlags(self) -> Qt3DAnimation.QAnimationCallback.Flags:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::Animation::AnimationCallbackAndValue::flags'.
    """
    #  reads the data member QAnimationCallback::Flags
    #      Qt3DAnimation::Animation::AnimationCallbackAndValue::flags
    return Qt3DAnimation.QAnimationCallback.Flags(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation25AnimationCallbackAndValue5fl'
        'ags',
    ))

  @value.GET
  def _getValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    Qt3DAnimation::Animation::AnimationCallbackAndValue::value' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::Animation::AnimationCallbackAndValue. It
    keeps this object alive while it is held.
    """
    #  reads the data member QVariant
    #      Qt3DAnimation::Animation::AnimationCallbackAndValue::value
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation25AnimationCallbackAndValue5va'
        'lue',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @callback.SET
  def _setCallback(self, value: Qt3DAnimation.QAnimationCallback) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::Animation::AnimationCallbackAndValue::callback'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAnimationCallback, NoneType)):
      raise TypeException(
          'callback', value, Qt3DAnimation.QAnimationCallback, NoneType)
    #  writes the data member QAnimationCallback *
    #      Qt3DAnimation::Animation::AnimationCallbackAndValue::callback
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation25AnimationCallbackAndValue8ca'
        'llback',
        self._addressOf(value),
    )

  @flags.SET
  def _setFlags(self, value: Qt3DAnimation.QAnimationCallback.Flags) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::Animation::AnimationCallbackAndValue::flags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationCallback.Flags):
      raise TypeException(
          'flags', value, Qt3DAnimation.QAnimationCallback.Flags)
    #  writes the data member QAnimationCallback::Flags
    #      Qt3DAnimation::Animation::AnimationCallbackAndValue::flags
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation25AnimationCallbackAndValue5fl'
        'ags',
        value.value,
    )

  @value.SET
  def _setValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    Qt3DAnimation::Animation::AnimationCallbackAndValue::value'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('value', value, QVariant)
    #  writes the data member QVariant
    #      Qt3DAnimation::Animation::AnimationCallbackAndValue::value
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation25AnimationCallbackAndValue5va'
        'lue',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AnimationCallbackAndValue:
    """
    Gives a new Qt3DAnimation::Animation::AnimationCallbackAndValue made by
    Qt's copy constructor: a C++
    Qt3DAnimation::Animation::AnimationCallbackAndValue of its own, which
    Python owns, holding what this one holds.
    """
    return AnimationCallbackAndValue(self)

  def __deepcopy__(self, memo: dict) -> AnimationCallbackAndValue:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::AnimationCallbackAndValue whole."""
    return AnimationCallbackAndValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::AnimationCallbackAndValue::
    AnimationCallbackAndValue()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationcallbackandvalue.html
    """
    #  Qt3DAnimation::Animation::AnimationCallbackAndValue::
    #      AnimationCallbackAndValue()
    self._noteCreation(AnimationCallbackAndValue, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation25AnimationCallbackAndValueC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AnimationCallbackAndValue) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::AnimationCallbackAndValue::
    AnimationCallbackAndValue(const
    Qt3DAnimation::Animation::AnimationCallbackAndValue &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-animationcallbackandvalue.html

    Parameters
    ----------

    other : AnimationCallbackAndValue
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::AnimationCallbackAndValue, which stays
      Python's own.
    """
    #  Qt3DAnimation::Animation::AnimationCallbackAndValue::
    #      AnimationCallbackAndValue(const
    #      Qt3DAnimation::Animation::AnimationCallbackAndValue &other)
    self._noteCreation(AnimationCallbackAndValue, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation25AnimationCallbackAndValueC1ERK'
        'S1_',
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


#  Qt's 'QList<Qt3DAnimation::Animation::AnimationCallbackAndValue>': the
#  list of Qt3DAnimation::Animation::AnimationCallbackAndValue, which
#  'QList[AnimationCallbackAndValue]' gives. It is made here, so that there
#  is one as soon as there can be a
#  Qt3DAnimation::Animation::AnimationCallbackAndValue.
QList.createSpecialization(
    AnimationCallbackAndValue, 'value',
    make='ritual_list_make_Qt3DAnimation__Animation__AnimationCallbackAndValue',
    add='ritual_list_add_Qt3DAnimation__Animation__AnimationCallbackAndValue',
    size='ritual_list_size_Qt3DAnimation__Animation__AnimationCallbackAndValue',
    at='ritual_list_at_Qt3DAnimation__Animation__AnimationCallbackAndValue',
    drop='ritual_list_drop_Qt3DAnimation__Animation__AnimationCallbackAndValue',
)
