"""
Qt3DRender::Render::JointInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/skeletondata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::JointInfo to be private: it declares the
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class JointInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::JointInfo: a plain Python object
  standing in front of one C++ Qt3DRender::Render::JointInfo.

  C++ hands a Qt3DRender::Render::JointInfo around as a copy, so every C++
  Qt3DRender::Render::JointInfo behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::JointInfo yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::JointInfo that Python can read are attributes, 3 in
  all: 'inverseBindPose', 'globalPose', 'parentIndex'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::JointInfo::~JointInfo()': the destructor:
    Python removes its C++ Qt3DRender::Render::JointInfo by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::JointInfo is created at the first use, not by
    'Qt3DRender::Render::JointInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::JointInfo back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::Render::JointInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::JointInfo'

  #  Qt's '~Qt3DRender::Render::JointInfo()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::JointInfo behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render9JointInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::JointInfo, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  inverseBindPose = Field()
  globalPose = Field()
  parentIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inverseBindPose.GET
  def _getInverseBindPose(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    Qt3DRender::Render::JointInfo::inverseBindPose' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::JointInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMatrix4x4
    #      Qt3DRender::Render::JointInfo::inverseBindPose
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9JointInfo15inverseBindPose',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @globalPose.GET
  def _getGlobalPose(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    Qt3DRender::Render::JointInfo::globalPose' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Render::JointInfo. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMatrix4x4
    #      Qt3DRender::Render::JointInfo::globalPose
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9JointInfo10globalPose',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @parentIndex.GET
  def _getParentIndex(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::Render::JointInfo::parentIndex'.
    """
    #  reads the data member int Qt3DRender::Render::JointInfo::parentIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9JointInfo11parentIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inverseBindPose.SET
  def _setInverseBindPose(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DRender::Render::JointInfo::inverseBindPose'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('inverseBindPose', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DRender::Render::JointInfo::inverseBindPose
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9JointInfo15inverseBindPose',
        self._valueOf(value),
    )

  @globalPose.SET
  def _setGlobalPose(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DRender::Render::JointInfo::globalPose'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('globalPose', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DRender::Render::JointInfo::globalPose
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9JointInfo10globalPose',
        self._valueOf(value),
    )

  @parentIndex.SET
  def _setParentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::Render::JointInfo::parentIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('parentIndex', value, int)
    #  writes the data member int Qt3DRender::Render::JointInfo::parentIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9JointInfo11parentIndex', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> JointInfo:
    """
    Gives a new Qt3DRender::Render::JointInfo made by Qt's copy constructor:
    a C++ Qt3DRender::Render::JointInfo of its own, which Python owns,
    holding what this one holds.
    """
    return JointInfo(self)

  def __deepcopy__(self, memo: dict) -> JointInfo:
    """As '__copy__': C++ copies a Qt3DRender::Render::JointInfo whole."""
    return JointInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::JointInfo::JointInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-jointinfo.html#JointInfo
    """
    #  Qt3DRender::Render::JointInfo::JointInfo()
    self._noteCreation(JointInfo, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9JointInfoC1Ev',
    ))

  @overload(WAIT['Qt3DRender.Render.Joint'], int)
  @overload(NoneType, int)
  def __init__(
      self,
      joint: Optional[Qt3DRender.Render.Joint],
      parentJointIndex: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::JointInfo::JointInfo(Joint *joint, int
    parentJointIndex)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-jointinfo.html#JointInfo

    Parameters
    ----------

    joint : Optional[Qt3DRender.Render.Joint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parentJointIndex : int
      Passed on as it is.
    """
    #  Qt3DRender::Render::JointInfo::JointInfo(Joint *joint, int
    #      parentJointIndex)
    self._noteCreation(JointInfo, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render9JointInfoC1EPNS0_5JointEi',
        self._addressOf(joint), parentJointIndex,
    ))

  @overload(THIS)
  def __init__(self, other: JointInfo) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::JointInfo::JointInfo(const
    Qt3DRender::Render::JointInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-jointinfo.html#JointInfo

    Parameters
    ----------

    other : JointInfo
      Passed on as a value: Qt reads the C++ Qt3DRender::Render::JointInfo,
      which stays Python's own.
    """
    #  Qt3DRender::Render::JointInfo::JointInfo(const
    #      Qt3DRender::Render::JointInfo &other)
    self._noteCreation(JointInfo, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9JointInfoC1ERKS1_',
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


#  Qt's 'QList<Qt3DRender::Render::JointInfo>': the list of
#  Qt3DRender::Render::JointInfo, which 'QList[JointInfo]' gives. It is made
#  here, so that there is one as soon as there can be a
#  Qt3DRender::Render::JointInfo.
QList.createSpecialization(
    JointInfo, 'value',
    make='ritual_list_make_Qt3DRender__Render__JointInfo',
    add='ritual_list_add_Qt3DRender__Render__JointInfo',
    size='ritual_list_size_Qt3DRender__Render__JointInfo',
    at='ritual_list_at_Qt3DRender__Render__JointInfo',
    drop='ritual_list_drop_Qt3DRender__Render__JointInfo',
)
