"""
Qt3DRender::Render::SkeletonData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/skeletondata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::SkeletonData to be private: it declares the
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
from ..QtCore import QList, QStringList


class SkeletonData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::SkeletonData: a plain Python
  object standing in front of one C++ Qt3DRender::Render::SkeletonData.

  C++ hands a Qt3DRender::Render::SkeletonData around as a copy, so every C++
  Qt3DRender::Render::SkeletonData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::SkeletonData that has a ritual
  and that Python can call so far, 1 name in all: 'reserve'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::SkeletonData that Python can read are attributes, 3 in
  all: 'joints', 'localPoses', 'jointNames'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::SkeletonData::~SkeletonData()': the destructor:
    Python removes its C++ Qt3DRender::Render::SkeletonData by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::SkeletonData is created at the first use, not
    by 'Qt3DRender::Render::SkeletonData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::SkeletonData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::SkeletonData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::SkeletonData'

  #  Qt's '~Qt3DRender::Render::SkeletonData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::SkeletonData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render12SkeletonDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::SkeletonData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  joints = Field()
  localPoses = Field()
  jointNames = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @joints.GET
  def _getJoints(self) -> QList[Qt3DRender.Render.JointInfo]:
    """
    Reads Qt's data member 'QVector<Qt3DRender::Render::JointInfo>
    Qt3DRender::Render::SkeletonData::joints' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Render::SkeletonData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<JointInfo>
    #      Qt3DRender::Render::SkeletonData::joints
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12SkeletonData6joints',
    )
    return QList[Qt3DRender.Render.JointInfo]._cuteInside(address, self)

  @localPoses.GET
  def _getLocalPoses(self) -> QList[Qt3DCore.Sqt]:
    """
    Reads Qt's data member 'QVector<Qt3DCore::Sqt>
    Qt3DRender::Render::SkeletonData::localPoses' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::SkeletonData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<Qt3DCore::Sqt>
    #      Qt3DRender::Render::SkeletonData::localPoses
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12SkeletonData10localPoses',
    )
    return QList[Qt3DCore.Sqt]._cuteInside(address, self)

  @jointNames.GET
  def _getJointNames(self) -> QStringList:
    """
    Reads Qt's data member 'QVector<QString>
    Qt3DRender::Render::SkeletonData::jointNames' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::SkeletonData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<QString>
    #      Qt3DRender::Render::SkeletonData::jointNames
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12SkeletonData10jointNames',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @joints.SET
  def _setJoints(self, value: QList[Qt3DRender.Render.JointInfo]) -> None:
    """
    Writes Qt's data member 'QVector<Qt3DRender::Render::JointInfo>
    Qt3DRender::Render::SkeletonData::joints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.Render.JointInfo](value)
    if not isinstance(value, QList[Qt3DRender.Render.JointInfo]):
      raise TypeException(
          'joints', value, QList[Qt3DRender.Render.JointInfo])
    #  writes the data member QVector<JointInfo>
    #      Qt3DRender::Render::SkeletonData::joints
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12SkeletonData6joints',
        self._valueOf(value),
    )

  @localPoses.SET
  def _setLocalPoses(self, value: QList[Qt3DCore.Sqt]) -> None:
    """
    Writes Qt's data member 'QVector<Qt3DCore::Sqt>
    Qt3DRender::Render::SkeletonData::localPoses'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.Sqt](value)
    if not isinstance(value, QList[Qt3DCore.Sqt]):
      raise TypeException('localPoses', value, QList[Qt3DCore.Sqt])
    #  writes the data member QVector<Qt3DCore::Sqt>
    #      Qt3DRender::Render::SkeletonData::localPoses
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12SkeletonData10localPoses',
        self._valueOf(value),
    )

  @jointNames.SET
  def _setJointNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QVector<QString>
    Qt3DRender::Render::SkeletonData::jointNames'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('jointNames', value, QStringList)
    #  writes the data member QVector<QString>
    #      Qt3DRender::Render::SkeletonData::jointNames
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12SkeletonData10jointNames',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SkeletonData:
    """
    Gives a new Qt3DRender::Render::SkeletonData made by Qt's copy
    constructor: a C++ Qt3DRender::Render::SkeletonData of its own, which
    Python owns, holding what this one holds.
    """
    return SkeletonData(self)

  def __deepcopy__(self, memo: dict) -> SkeletonData:
    """As '__copy__': C++ copies a Qt3DRender::Render::SkeletonData whole."""
    return SkeletonData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::SkeletonData::SkeletonData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeletondata.html#SkeletonData
    """
    #  Qt3DRender::Render::SkeletonData::SkeletonData()
    self._noteCreation(SkeletonData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12SkeletonDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SkeletonData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::SkeletonData::SkeletonData(const
    Qt3DRender::Render::SkeletonData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeletondata.html#SkeletonData

    Parameters
    ----------

    other : SkeletonData
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::SkeletonData, which stays Python's own.
    """
    #  Qt3DRender::Render::SkeletonData::SkeletonData(const
    #      Qt3DRender::Render::SkeletonData &other)
    self._noteCreation(SkeletonData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12SkeletonDataC1ERKS1_',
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

  @overload(int)
  def reserve(self, size: int) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::SkeletonData::reserve(int size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeletondata.html#reserve

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void Qt3DRender::Render::SkeletonData::reserve(int size)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12SkeletonData7reserveEi', size,
    )
