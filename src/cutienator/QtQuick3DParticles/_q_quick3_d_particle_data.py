"""
QQuick3DParticleData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticledata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QQuick3DParticleData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DParticleData: a plain Python object standing
  in front of one C++ QQuick3DParticleData.

  C++ hands a QQuick3DParticleData around as a copy, so every C++
  QQuick3DParticleData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuick3DParticleData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQuick3DParticleData
  that Python can read are attributes, 13 in all: 'startPosition',
  'startVelocity', 'surfaceNormal', 'startRotation', 'startRotationVelocity',
  'startColor', 'startTime', 'lifetime', 'startSize', 'endSize',
  'animationTime', 'index', 'reversed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DParticleData::~QQuick3DParticleData()': the destructor:
    Python removes its C++ QQuick3DParticleData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuick3DParticleData is created at the first use, not by
    'QQuick3DParticleData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DParticleData back gives a copy the ritual
    made for Python, in a new cute QQuick3DParticleData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleData'

  #  Qt's '~QQuick3DParticleData()'. Naming it makes this a value class:
  #  Python owns every C++ QQuick3DParticleData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQuick3DParticleDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  startPosition = Field()
  startVelocity = Field()
  surfaceNormal = Field()
  startRotation = Field()
  startRotationVelocity = Field()
  startColor = Field()
  startTime = Field()
  lifetime = Field()
  startSize = Field()
  endSize = Field()
  animationTime = Field()
  index = Field()
  reversed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startPosition.GET
  def _getStartPosition(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DParticleData::startPosition' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuick3DParticleData::startPosition
    address = self.uglySide.call(
        'ritual_get_20QQuick3DParticleData13startPosition',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @startVelocity.GET
  def _getStartVelocity(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DParticleData::startVelocity' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuick3DParticleData::startVelocity
    address = self.uglySide.call(
        'ritual_get_20QQuick3DParticleData13startVelocity',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @surfaceNormal.GET
  def _getSurfaceNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QQuick3DParticleData::surfaceNormal' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector3D QQuick3DParticleData::surfaceNormal
    address = self.uglySide.call(
        'ritual_get_20QQuick3DParticleData13surfaceNormal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @startRotation.GET
  def _getStartRotation(self) -> Vector3b:
    """
    Reads Qt's data member 'Vector3b QQuick3DParticleData::startRotation' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleData. It keeps this object alive
    while it is held.
    """
    #  reads the data member Vector3b QQuick3DParticleData::startRotation
    address = self.uglySide.call(
        'ritual_get_20QQuick3DParticleData13startRotation',
    )
    from . import Vector3b
    return Vector3b._cuteInside(address, self)

  @startRotationVelocity.GET
  def _getStartRotationVelocity(self) -> Vector3b:
    """
    Reads Qt's data member 'Vector3b
    QQuick3DParticleData::startRotationVelocity' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleData. It keeps this object alive while it is held.
    """
    #  reads the data member Vector3b
    #      QQuick3DParticleData::startRotationVelocity
    address = self.uglySide.call(
        'ritual_get_20QQuick3DParticleData21startRotationVelocity',
    )
    from . import Vector3b
    return Vector3b._cuteInside(address, self)

  @startColor.GET
  def _getStartColor(self) -> Color4ub:
    """
    Reads Qt's data member 'Color4ub QQuick3DParticleData::startColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DParticleData. It keeps this object alive
    while it is held.
    """
    #  reads the data member Color4ub QQuick3DParticleData::startColor
    address = self.uglySide.call(
        'ritual_get_20QQuick3DParticleData10startColor',
    )
    from . import Color4ub
    return Color4ub._cuteInside(address, self)

  @startTime.GET
  def _getStartTime(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleData::startTime'.
    """
    #  reads the data member float QQuick3DParticleData::startTime
    return self.uglySide.call('ritual_get_20QQuick3DParticleData9startTime')

  @lifetime.GET
  def _getLifetime(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleData::lifetime'.
    """
    #  reads the data member float QQuick3DParticleData::lifetime
    return self.uglySide.call('ritual_get_20QQuick3DParticleData8lifetime')

  @startSize.GET
  def _getStartSize(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleData::startSize'.
    """
    #  reads the data member float QQuick3DParticleData::startSize
    return self.uglySide.call('ritual_get_20QQuick3DParticleData9startSize')

  @endSize.GET
  def _getEndSize(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleData::endSize'.
    """
    #  reads the data member float QQuick3DParticleData::endSize
    return self.uglySide.call('ritual_get_20QQuick3DParticleData7endSize')

  @animationTime.GET
  def _getAnimationTime(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleData::animationTime'.
    """
    #  reads the data member float QQuick3DParticleData::animationTime
    return self.uglySide.call(
        'ritual_get_20QQuick3DParticleData13animationTime',
    )

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DParticleData::index'.
    """
    #  reads the data member int QQuick3DParticleData::index
    return self.uglySide.call('ritual_get_20QQuick3DParticleData5index')

  @reversed.GET
  def _getReversed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DParticleData::reversed'.
    """
    #  reads the data member bool QQuick3DParticleData::reversed
    return self.uglySide.call('ritual_get_20QQuick3DParticleData8reversed')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startPosition.SET
  def _setStartPosition(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DParticleData::startPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('startPosition', value, QVector3D)
    #  writes the data member QVector3D QQuick3DParticleData::startPosition
    self.uglySide.call(
        'ritual_set_20QQuick3DParticleData13startPosition',
        self._valueOf(value),
    )

  @startVelocity.SET
  def _setStartVelocity(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DParticleData::startVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('startVelocity', value, QVector3D)
    #  writes the data member QVector3D QQuick3DParticleData::startVelocity
    self.uglySide.call(
        'ritual_set_20QQuick3DParticleData13startVelocity',
        self._valueOf(value),
    )

  @surfaceNormal.SET
  def _setSurfaceNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QQuick3DParticleData::surfaceNormal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('surfaceNormal', value, QVector3D)
    #  writes the data member QVector3D QQuick3DParticleData::surfaceNormal
    self.uglySide.call(
        'ritual_set_20QQuick3DParticleData13surfaceNormal',
        self._valueOf(value),
    )

  @startRotation.SET
  def _setStartRotation(self, value: Vector3b) -> None:
    """
    Writes Qt's data member 'Vector3b QQuick3DParticleData::startRotation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Vector3b
    if not isinstance(value, Vector3b):
      raise TypeException('startRotation', value, Vector3b)
    #  writes the data member Vector3b QQuick3DParticleData::startRotation
    self.uglySide.call(
        'ritual_set_20QQuick3DParticleData13startRotation',
        self._valueOf(value),
    )

  @startRotationVelocity.SET
  def _setStartRotationVelocity(self, value: Vector3b) -> None:
    """
    Writes Qt's data member 'Vector3b
    QQuick3DParticleData::startRotationVelocity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import Vector3b
    if not isinstance(value, Vector3b):
      raise TypeException('startRotationVelocity', value, Vector3b)
    #  writes the data member Vector3b
    #      QQuick3DParticleData::startRotationVelocity
    self.uglySide.call(
        'ritual_set_20QQuick3DParticleData21startRotationVelocity',
        self._valueOf(value),
    )

  @startColor.SET
  def _setStartColor(self, value: Color4ub) -> None:
    """
    Writes Qt's data member 'Color4ub QQuick3DParticleData::startColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Color4ub
    if not isinstance(value, Color4ub):
      raise TypeException('startColor', value, Color4ub)
    #  writes the data member Color4ub QQuick3DParticleData::startColor
    self.uglySide.call(
        'ritual_set_20QQuick3DParticleData10startColor',
        self._valueOf(value),
    )

  @startTime.SET
  def _setStartTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleData::startTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('startTime', value, int, float)
    #  writes the data member float QQuick3DParticleData::startTime
    self.uglySide.call('ritual_set_20QQuick3DParticleData9startTime', value)

  @lifetime.SET
  def _setLifetime(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleData::lifetime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lifetime', value, int, float)
    #  writes the data member float QQuick3DParticleData::lifetime
    self.uglySide.call('ritual_set_20QQuick3DParticleData8lifetime', value)

  @startSize.SET
  def _setStartSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleData::startSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('startSize', value, int, float)
    #  writes the data member float QQuick3DParticleData::startSize
    self.uglySide.call('ritual_set_20QQuick3DParticleData9startSize', value)

  @endSize.SET
  def _setEndSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleData::endSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('endSize', value, int, float)
    #  writes the data member float QQuick3DParticleData::endSize
    self.uglySide.call('ritual_set_20QQuick3DParticleData7endSize', value)

  @animationTime.SET
  def _setAnimationTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleData::animationTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('animationTime', value, int, float)
    #  writes the data member float QQuick3DParticleData::animationTime
    self.uglySide.call(
        'ritual_set_20QQuick3DParticleData13animationTime', value,
    )

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DParticleData::index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QQuick3DParticleData::index
    self.uglySide.call('ritual_set_20QQuick3DParticleData5index', value)

  @reversed.SET
  def _setReversed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DParticleData::reversed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reversed', value, bool)
    #  writes the data member bool QQuick3DParticleData::reversed
    self.uglySide.call('ritual_set_20QQuick3DParticleData8reversed', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DParticleData:
    """
    Gives a new QQuick3DParticleData made by Qt's copy constructor: a C++
    QQuick3DParticleData of its own, which Python owns, holding what this one
    holds.
    """
    return QQuick3DParticleData(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DParticleData:
    """As '__copy__': C++ copies a QQuick3DParticleData whole."""
    return QQuick3DParticleData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleData::QQuick3DParticleData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticledata.html#QQuick3DParticleData
    """
    #  QQuick3DParticleData::QQuick3DParticleData()
    self._noteCreation(QQuick3DParticleData, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN20QQuick3DParticleDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DParticleData) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleData::QQuick3DParticleData(const QQuick3DParticleData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticledata.html#QQuick3DParticleData

    Parameters
    ----------

    other : QQuick3DParticleData
      Passed on as a value: Qt reads the C++ QQuick3DParticleData, which
      stays Python's own.
    """
    #  QQuick3DParticleData::QQuick3DParticleData(const QQuick3DParticleData
    #      &other)
    self._noteCreation(QQuick3DParticleData, lambda: Rituals.callFrom(
        'QtQuick3DParticles', 'ritual_ZN20QQuick3DParticleDataC1ERKS_',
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


#  Qt's 'QList<QQuick3DParticleData>': the list of QQuick3DParticleData,
#  which 'QList[QQuick3DParticleData]' gives. It is made here, so that there
#  is one as soon as there can be a QQuick3DParticleData.
QList.createSpecialization(
    QQuick3DParticleData, 'value',
    make='ritual_list_make_QQuick3DParticleData',
    add='ritual_list_add_QQuick3DParticleData',
    size='ritual_list_size_QQuick3DParticleData',
    at='ritual_list_at_QQuick3DParticleData',
    drop='ritual_list_drop_QQuick3DParticleData',
)
