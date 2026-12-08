"""
Qt3DAnimation::QBlendedClipAnimatorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qblendedclipanimator_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QBlendedClipAnimatorData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DAnimation


class QBlendedClipAnimatorData(Qt3DAnimation.QAbstractClipAnimatorData):
  """
  The cute side of Qt's Qt3DAnimation::QBlendedClipAnimatorData: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QBlendedClipAnimatorData.

  It is built on the cute 'Qt3DAnimation::QAbstractClipAnimatorData', as Qt's
  Qt3DAnimation::QBlendedClipAnimatorData is built on Qt's
  Qt3DAnimation::QAbstractClipAnimatorData, and has everything that class
  has.

  C++ hands a Qt3DAnimation::QBlendedClipAnimatorData around as a copy, so
  every C++ Qt3DAnimation::QBlendedClipAnimatorData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QBlendedClipAnimatorData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QBlendedClipAnimatorData that Python can read are
  attributes, 1 in all: 'blendTreeRootId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DAnimation::QBlendedClipAnimatorData::~QBlendedClipAnimatorData()':
    the destructor: Python removes its C++
    Qt3DAnimation::QBlendedClipAnimatorData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QBlendedClipAnimatorData is created at the first
    use, not by 'Qt3DAnimation::QBlendedClipAnimatorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QBlendedClipAnimatorData back gives a
    copy the ritual made for Python, in a new cute
    Qt3DAnimation::QBlendedClipAnimatorData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QBlendedClipAnimatorData'

  #  Qt's '~Qt3DAnimation::QBlendedClipAnimatorData()'. Naming it makes this
  #  a value class: Python owns every C++
  #  Qt3DAnimation::QBlendedClipAnimatorData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation24QBlendedClipAnimatorDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QBlendedClipAnimatorData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  blendTreeRootId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @blendTreeRootId.GET
  def _getBlendTreeRootId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QBlendedClipAnimatorData::blendTreeRootId' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QBlendedClipAnimatorData. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QBlendedClipAnimatorData::blendTreeRootId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation24QBlendedClipAnimatorData15blendTreeRoo'
        'tId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @blendTreeRootId.SET
  def _setBlendTreeRootId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QBlendedClipAnimatorData::blendTreeRootId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('blendTreeRootId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QBlendedClipAnimatorData::blendTreeRootId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation24QBlendedClipAnimatorData15blendTreeRoo'
        'tId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBlendedClipAnimatorData:
    """
    Gives a new Qt3DAnimation::QBlendedClipAnimatorData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QBlendedClipAnimatorData of its own,
    which Python owns, holding what this one holds.
    """
    return QBlendedClipAnimatorData(self)

  def __deepcopy__(self, memo: dict) -> QBlendedClipAnimatorData:
    """As '__copy__': C++ copies a Qt3DAnimation::QBlendedClipAnimatorData whole."""
    return QBlendedClipAnimatorData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QBlendedClipAnimatorData::QBlendedClipAnimatorData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qblendedclipanimatordata.html
    """
    #  Qt3DAnimation::QBlendedClipAnimatorData::QBlendedClipAnimatorData()
    self._noteCreation(QBlendedClipAnimatorData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation24QBlendedClipAnimatorDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBlendedClipAnimatorData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QBlendedClipAnimatorData::QBlendedClipAnimatorData(const
    Qt3DAnimation::QBlendedClipAnimatorData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qblendedclipanimatordata.html

    Parameters
    ----------

    other : QBlendedClipAnimatorData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QBlendedClipAnimatorData, which stays Python's own.
    """
    #  Qt3DAnimation::QBlendedClipAnimatorData::QBlendedClipAnimatorData(
    #      const Qt3DAnimation::QBlendedClipAnimatorData &other)
    self._noteCreation(QBlendedClipAnimatorData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation24QBlendedClipAnimatorDataC1ERKS0_',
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
