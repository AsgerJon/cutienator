"""
Qt3DCore::QJointData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qjoint_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Qt3DCore::QJointData to be private: it declares the class in a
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
from ..QtCore import QList


class QJointData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QJointData: a plain Python object standing
  in front of one C++ Qt3DCore::QJointData.

  C++ hands a Qt3DCore::QJointData around as a copy, so every C++
  Qt3DCore::QJointData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::QJointData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's Qt3DCore::QJointData
  that Python can read are attributes, 6 in all: 'inverseBindMatrix',
  'childJointIds', 'rotation', 'translation', 'scale', 'name'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QJointData::~QJointData()': the destructor: Python
    removes its C++ Qt3DCore::QJointData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::QJointData is created at the first use, not by
    'Qt3DCore::QJointData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QJointData back gives a copy the ritual
    made for Python, in a new cute Qt3DCore::QJointData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QJointData'

  #  Qt's '~Qt3DCore::QJointData()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DCore::QJointData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore10QJointDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QJointData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  inverseBindMatrix = Field()
  childJointIds = Field()
  rotation = Field()
  translation = Field()
  scale = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inverseBindMatrix.GET
  def _getInverseBindMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    Qt3DCore::QJointData::inverseBindMatrix' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QJointData. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      Qt3DCore::QJointData::inverseBindMatrix
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore10QJointData17inverseBindMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @childJointIds.GET
  def _getChildJointIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DCore::QJointData::childJointIds' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DCore::QJointData. It keeps this object alive while it is held.
    """
    #  reads the data member QNodeIdVector
    #      Qt3DCore::QJointData::childJointIds
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore10QJointData13childJointIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @rotation.GET
  def _getRotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion Qt3DCore::QJointData::rotation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QJointData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQuaternion Qt3DCore::QJointData::rotation
    address = self.uglySide.call('ritual_get_8Qt3DCore10QJointData8rotation')
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @translation.GET
  def _getTranslation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::QJointData::translation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QJointData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D Qt3DCore::QJointData::translation
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore10QJointData11translation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @scale.GET
  def _getScale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::QJointData::scale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DCore::QJointData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D Qt3DCore::QJointData::scale
    address = self.uglySide.call('ritual_get_8Qt3DCore10QJointData5scale')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DCore::QJointData::name'.
    """
    #  reads the data member QString Qt3DCore::QJointData::name
    return self.uglySide.call('ritual_get_8Qt3DCore10QJointData4name')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inverseBindMatrix.SET
  def _setInverseBindMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DCore::QJointData::inverseBindMatrix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('inverseBindMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DCore::QJointData::inverseBindMatrix
    self.uglySide.call(
        'ritual_set_8Qt3DCore10QJointData17inverseBindMatrix',
        self._valueOf(value),
    )

  @childJointIds.SET
  def _setChildJointIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DCore::QJointData::childJointIds'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('childJointIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QNodeIdVector
    #      Qt3DCore::QJointData::childJointIds
    self.uglySide.call(
        'ritual_set_8Qt3DCore10QJointData13childJointIds',
        self._valueOf(value),
    )

  @rotation.SET
  def _setRotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion Qt3DCore::QJointData::rotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('rotation', value, QQuaternion)
    #  writes the data member QQuaternion Qt3DCore::QJointData::rotation
    self.uglySide.call(
        'ritual_set_8Qt3DCore10QJointData8rotation', self._valueOf(value),
    )

  @translation.SET
  def _setTranslation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Qt3DCore::QJointData::translation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('translation', value, QVector3D)
    #  writes the data member QVector3D Qt3DCore::QJointData::translation
    self.uglySide.call(
        'ritual_set_8Qt3DCore10QJointData11translation',
        self._valueOf(value),
    )

  @scale.SET
  def _setScale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Qt3DCore::QJointData::scale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('scale', value, QVector3D)
    #  writes the data member QVector3D Qt3DCore::QJointData::scale
    self.uglySide.call(
        'ritual_set_8Qt3DCore10QJointData5scale', self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DCore::QJointData::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString Qt3DCore::QJointData::name
    self.uglySide.call('ritual_set_8Qt3DCore10QJointData4name', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QJointData:
    """
    Gives a new Qt3DCore::QJointData made by Qt's copy constructor: a C++
    Qt3DCore::QJointData of its own, which Python owns, holding what this one
    holds.
    """
    return QJointData(self)

  def __deepcopy__(self, memo: dict) -> QJointData:
    """As '__copy__': C++ copies a Qt3DCore::QJointData whole."""
    return QJointData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QJointData::QJointData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qjointdata.html#QJointData
    """
    #  Qt3DCore::QJointData::QJointData()
    self._noteCreation(QJointData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore10QJointDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QJointData) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QJointData::QJointData(const
    Qt3DCore::QJointData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qjointdata.html#QJointData

    Parameters
    ----------

    other : QJointData
      Passed on as a value: Qt reads the C++ Qt3DCore::QJointData, which
      stays Python's own.
    """
    #  Qt3DCore::QJointData::QJointData(const Qt3DCore::QJointData &other)
    self._noteCreation(QJointData, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore10QJointDataC1ERKS0_',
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
