"""
Qt3DAnimation::QAnimationClipChangeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationclip_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAnimationClipChangeData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class QAnimationClipChangeData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QAnimationClipChangeData: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAnimationClipChangeData.

  C++ hands a Qt3DAnimation::QAnimationClipChangeData around as a copy, so
  every C++ Qt3DAnimation::QAnimationClipChangeData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QAnimationClipChangeData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QAnimationClipChangeData that Python can read are
  attributes, 1 in all: 'clipData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::QAnimationClipChangeData::~QAnimationClipChangeData()':
    the destructor: Python removes its C++
    Qt3DAnimation::QAnimationClipChangeData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAnimationClipChangeData is created at the first
    use, not by 'Qt3DAnimation::QAnimationClipChangeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QAnimationClipChangeData back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::QAnimationClipChangeData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAnimationClipChangeData'

  #  Qt's '~Qt3DAnimation::QAnimationClipChangeData()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DAnimation::QAnimationClipChangeData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation24QAnimationClipChangeDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAnimationClipChangeData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  clipData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipData.GET
  def _getClipData(self) -> Qt3DAnimation.QAnimationClipData:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationClipData
    Qt3DAnimation::QAnimationClipChangeData::clipData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QAnimationClipChangeData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QAnimationClipData
    #      Qt3DAnimation::QAnimationClipChangeData::clipData
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation24QAnimationClipChangeData8clipData',
    )
    return Qt3DAnimation.QAnimationClipData._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipData.SET
  def _setClipData(self, value: Qt3DAnimation.QAnimationClipData) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationClipData
    Qt3DAnimation::QAnimationClipChangeData::clipData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationClipData):
      raise TypeException(
          'clipData', value, Qt3DAnimation.QAnimationClipData)
    #  writes the data member QAnimationClipData
    #      Qt3DAnimation::QAnimationClipChangeData::clipData
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation24QAnimationClipChangeData8clipData',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAnimationClipChangeData:
    """
    Gives a new Qt3DAnimation::QAnimationClipChangeData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QAnimationClipChangeData of its own,
    which Python owns, holding what this one holds.
    """
    return QAnimationClipChangeData(self)

  def __deepcopy__(self, memo: dict) -> QAnimationClipChangeData:
    """As '__copy__': C++ copies a Qt3DAnimation::QAnimationClipChangeData whole."""
    return QAnimationClipChangeData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAnimationClipChangeData::QAnimationClipChangeData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipchangedata.html
    """
    #  Qt3DAnimation::QAnimationClipChangeData::QAnimationClipChangeData()
    self._noteCreation(QAnimationClipChangeData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation24QAnimationClipChangeDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAnimationClipChangeData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAnimationClipChangeData::QAnimationClipChangeData(const
    Qt3DAnimation::QAnimationClipChangeData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipchangedata.html

    Parameters
    ----------

    other : QAnimationClipChangeData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QAnimationClipChangeData, which stays Python's own.
    """
    #  Qt3DAnimation::QAnimationClipChangeData::QAnimationClipChangeData(
    #      const Qt3DAnimation::QAnimationClipChangeData &other)
    self._noteCreation(QAnimationClipChangeData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation24QAnimationClipChangeDataC1ERKS0_',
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
