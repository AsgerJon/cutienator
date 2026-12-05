"""
Qt3DCore::QSkeletonData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qskeleton_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QSkeletonData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class QSkeletonData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QSkeletonData: a plain Python object
  standing in front of one C++ Qt3DCore::QSkeletonData.

  C++ hands a Qt3DCore::QSkeletonData around as a copy, so every C++
  Qt3DCore::QSkeletonData behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::QSkeletonData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::QSkeletonData that Python can read are attributes, 1 in all:
  'rootJointId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QSkeletonData::~QSkeletonData()': the destructor: Python
    removes its C++ Qt3DCore::QSkeletonData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ Qt3DCore::QSkeletonData is created at the first use, not by
    'Qt3DCore::QSkeletonData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QSkeletonData back gives a copy the ritual
    made for Python, in a new cute Qt3DCore::QSkeletonData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QSkeletonData'

  #  Qt's '~Qt3DCore::QSkeletonData()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DCore::QSkeletonData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore13QSkeletonDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QSkeletonData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rootJointId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rootJointId.GET
  def _getRootJointId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DCore::QSkeletonData::rootJointId' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DCore::QSkeletonData. It keeps this object alive while it is held.
    """
    #  reads the data member QNodeId Qt3DCore::QSkeletonData::rootJointId
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore13QSkeletonData11rootJointId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rootJointId.SET
  def _setRootJointId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DCore::QSkeletonData::rootJointId'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('rootJointId', value, Qt3DCore.QNodeId)
    #  writes the data member QNodeId Qt3DCore::QSkeletonData::rootJointId
    self.uglySide.call(
        'ritual_set_8Qt3DCore13QSkeletonData11rootJointId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSkeletonData:
    """
    Gives a new Qt3DCore::QSkeletonData made by Qt's copy constructor: a C++
    Qt3DCore::QSkeletonData of its own, which Python owns, holding what this
    one holds.
    """
    return QSkeletonData(self)

  def __deepcopy__(self, memo: dict) -> QSkeletonData:
    """As '__copy__': C++ copies a Qt3DCore::QSkeletonData whole."""
    return QSkeletonData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QSkeletonData::QSkeletonData()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletondata.html#QSkeletonData
    """
    #  Qt3DCore::QSkeletonData::QSkeletonData()
    self._noteCreation(QSkeletonData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore13QSkeletonDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSkeletonData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QSkeletonData::QSkeletonData(const Qt3DCore::QSkeletonData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletondata.html#QSkeletonData

    Parameters
    ----------

    other : QSkeletonData
      Passed on as a value: Qt reads the C++ Qt3DCore::QSkeletonData, which
      stays Python's own.
    """
    #  Qt3DCore::QSkeletonData::QSkeletonData(const Qt3DCore::QSkeletonData
    #      &other)
    self._noteCreation(QSkeletonData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore13QSkeletonDataC1ERKS0_',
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
