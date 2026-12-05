"""
QQuick3DParticleEmitBurstData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleEmitBurstData to be private: it declares the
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


class QQuick3DParticleEmitBurstData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DParticleEmitBurstData: a plain Python object
  standing in front of one C++ QQuick3DParticleEmitBurstData.

  C++ hands a QQuick3DParticleEmitBurstData around as a copy, so every C++
  QQuick3DParticleEmitBurstData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuick3DParticleEmitBurstData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuick3DParticleEmitBurstData that Python can read are attributes, 4 in
  all: 'amount', 'time', 'duration', 'position'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DParticleEmitBurstData::~QQuick3DParticleEmitBurstData()':
    the destructor: Python removes its C++ QQuick3DParticleEmitBurstData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuick3DParticleEmitBurstData is created at the first use, not by
    'QQuick3DParticleEmitBurstData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DParticleEmitBurstData back gives a copy the
    ritual made for Python, in a new cute QQuick3DParticleEmitBurstData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleEmitBurstData'

  #  Qt's '~QQuick3DParticleEmitBurstData()'. Naming it makes this a value
  #  class: Python owns every C++ QQuick3DParticleEmitBurstData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QQuick3DParticleEmitBurstDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleEmitBurstData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  amount = Field()
  time = Field()
  duration = Field()
  position = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @amount.GET
  def _getAmount(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitBurstData::amount'.
    """
    #  reads the data member int QQuick3DParticleEmitBurstData::amount
    return self.uglySide.call(
        'ritual_get_29QQuick3DParticleEmitBurstData6amount',
    )

  @time.GET
  def _getTime(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitBurstData::time'.
    """
    #  reads the data member int QQuick3DParticleEmitBurstData::time
    return self.uglySide.call(
        'ritual_get_29QQuick3DParticleEmitBurstData4time',
    )

  @duration.GET
  def _getDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleEmitBurstData::duration'.
    """
    #  reads the data member int QQuick3DParticleEmitBurstData::duration
    return self.uglySide.call(
        'ritual_get_29QQuick3DParticleEmitBurstData8duration',
    )

  @position.GET
  def _getPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QQuick3DParticleEmitBurstData::position' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleEmitBurstData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      QQuick3DParticleEmitBurstData::position
    address = self.uglySide.call(
        'ritual_get_29QQuick3DParticleEmitBurstData8position',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @amount.SET
  def _setAmount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitBurstData::amount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('amount', value, int)
    #  writes the data member int QQuick3DParticleEmitBurstData::amount
    self.uglySide.call(
        'ritual_set_29QQuick3DParticleEmitBurstData6amount', value,
    )

  @time.SET
  def _setTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitBurstData::time'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('time', value, int)
    #  writes the data member int QQuick3DParticleEmitBurstData::time
    self.uglySide.call(
        'ritual_set_29QQuick3DParticleEmitBurstData4time', value,
    )

  @duration.SET
  def _setDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleEmitBurstData::duration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('duration', value, int)
    #  writes the data member int QQuick3DParticleEmitBurstData::duration
    self.uglySide.call(
        'ritual_set_29QQuick3DParticleEmitBurstData8duration', value,
    )

  @position.SET
  def _setPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QQuick3DParticleEmitBurstData::position'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('position', value, QVector3D)
    #  writes the data member QVector3D
    #      QQuick3DParticleEmitBurstData::position
    self.uglySide.call(
        'ritual_set_29QQuick3DParticleEmitBurstData8position',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DParticleEmitBurstData:
    """
    Gives a new QQuick3DParticleEmitBurstData made by Qt's copy constructor:
    a C++ QQuick3DParticleEmitBurstData of its own, which Python owns,
    holding what this one holds.
    """
    return QQuick3DParticleEmitBurstData(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DParticleEmitBurstData:
    """As '__copy__': C++ copies a QQuick3DParticleEmitBurstData whole."""
    return QQuick3DParticleEmitBurstData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleEmitBurstData::QQuick3DParticleEmitBurstData()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburstdata.html
    """
    #  QQuick3DParticleEmitBurstData::QQuick3DParticleEmitBurstData()
    self._noteCreation(
        QQuick3DParticleEmitBurstData, lambda: Rituals.callFrom(
            'QtQuick3DParticles',
            'ritual_ZN29QQuick3DParticleEmitBurstDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuick3DParticleEmitBurstData) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleEmitBurstData::QQuick3DParticleEmitBurstData(const
    QQuick3DParticleEmitBurstData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticleemitburstdata.html

    Parameters
    ----------

    other : QQuick3DParticleEmitBurstData
      Passed on as a value: Qt reads the C++ QQuick3DParticleEmitBurstData,
      which stays Python's own.
    """
    #  QQuick3DParticleEmitBurstData::QQuick3DParticleEmitBurstData(const
    #      QQuick3DParticleEmitBurstData &other)
    self._noteCreation(
        QQuick3DParticleEmitBurstData, lambda: Rituals.callFrom(
            'QtQuick3DParticles',
            'ritual_ZN29QQuick3DParticleEmitBurstDataC1ERKS_',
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


#  Qt's 'QList<QQuick3DParticleEmitBurstData>': the list of
#  QQuick3DParticleEmitBurstData, which
#  'QList[QQuick3DParticleEmitBurstData]' gives. It is made here, so that
#  there is one as soon as there can be a QQuick3DParticleEmitBurstData.
QList.createSpecialization(
    QQuick3DParticleEmitBurstData, 'value',
    make='ritual_list_make_QQuick3DParticleEmitBurstData',
    add='ritual_list_add_QQuick3DParticleEmitBurstData',
    size='ritual_list_size_QQuick3DParticleEmitBurstData',
    at='ritual_list_at_QQuick3DParticleEmitBurstData',
    drop='ritual_list_drop_QQuick3DParticleEmitBurstData',
)
