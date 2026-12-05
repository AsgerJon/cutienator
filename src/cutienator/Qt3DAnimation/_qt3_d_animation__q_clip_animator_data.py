"""
Qt3DAnimation::QClipAnimatorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qclipanimator_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QClipAnimatorData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DAnimation


class QClipAnimatorData(Qt3DAnimation.QAbstractClipAnimatorData):
  """
  The cute side of Qt's Qt3DAnimation::QClipAnimatorData: a plain Python
  object standing in front of one C++ Qt3DAnimation::QClipAnimatorData.

  It is built on the cute 'Qt3DAnimation::QAbstractClipAnimatorData', as Qt's
  Qt3DAnimation::QClipAnimatorData is built on Qt's
  Qt3DAnimation::QAbstractClipAnimatorData, and has everything that class
  has.

  C++ hands a Qt3DAnimation::QClipAnimatorData around as a copy, so every C++
  Qt3DAnimation::QClipAnimatorData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QClipAnimatorData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QClipAnimatorData that Python can read are attributes, 1 in
  all: 'clipId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QClipAnimatorData::~QClipAnimatorData()': the
    destructor: Python removes its C++ Qt3DAnimation::QClipAnimatorData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QClipAnimatorData is created at the first use, not
    by 'Qt3DAnimation::QClipAnimatorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QClipAnimatorData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::QClipAnimatorData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QClipAnimatorData'

  #  Qt's '~Qt3DAnimation::QClipAnimatorData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DAnimation::QClipAnimatorData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation17QClipAnimatorDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QClipAnimatorData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  clipId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipId.GET
  def _getClipId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QClipAnimatorData::clipId' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DAnimation::QClipAnimatorData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QClipAnimatorData::clipId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation17QClipAnimatorData6clipId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipId.SET
  def _setClipId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QClipAnimatorData::clipId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('clipId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QClipAnimatorData::clipId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation17QClipAnimatorData6clipId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QClipAnimatorData:
    """
    Gives a new Qt3DAnimation::QClipAnimatorData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QClipAnimatorData of its own, which
    Python owns, holding what this one holds.
    """
    return QClipAnimatorData(self)

  def __deepcopy__(self, memo: dict) -> QClipAnimatorData:
    """As '__copy__': C++ copies a Qt3DAnimation::QClipAnimatorData whole."""
    return QClipAnimatorData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QClipAnimatorData::QClipAnimatorData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qclipanimatordata.html
    """
    #  Qt3DAnimation::QClipAnimatorData::QClipAnimatorData()
    self._noteCreation(QClipAnimatorData, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation17QClipAnimatorDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QClipAnimatorData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QClipAnimatorData::QClipAnimatorData(const
    Qt3DAnimation::QClipAnimatorData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qclipanimatordata.html

    Parameters
    ----------

    other : QClipAnimatorData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QClipAnimatorData, which stays Python's own.
    """
    #  Qt3DAnimation::QClipAnimatorData::QClipAnimatorData(const
    #      Qt3DAnimation::QClipAnimatorData &other)
    self._noteCreation(QClipAnimatorData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation17QClipAnimatorDataC1ERKS0_',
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
