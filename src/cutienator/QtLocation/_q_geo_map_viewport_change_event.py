"""
QGeoMapViewportChangeEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapitembase_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGeoMapViewportChangeEvent to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGeoMapViewportChangeEvent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoMapViewportChangeEvent: a plain Python object
  standing in front of one C++ QGeoMapViewportChangeEvent.

  C++ hands a QGeoMapViewportChangeEvent around as a copy, so every C++
  QGeoMapViewportChangeEvent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QGeoMapViewportChangeEvent yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGeoMapViewportChangeEvent that Python can read are attributes, 8 in all:
  'cameraData', 'mapSize', 'zoomLevelChanged', 'centerChanged',
  'mapSizeChanged', 'tiltChanged', 'bearingChanged', 'rollChanged'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoMapViewportChangeEvent::~QGeoMapViewportChangeEvent()': the
    destructor: Python removes its C++ QGeoMapViewportChangeEvent by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QGeoMapViewportChangeEvent is created at the first use, not by
    'QGeoMapViewportChangeEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoMapViewportChangeEvent back gives a copy the
    ritual made for Python, in a new cute QGeoMapViewportChangeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMapViewportChangeEvent'

  #  Qt's '~QGeoMapViewportChangeEvent()'. Naming it makes this a value
  #  class: Python owns every C++ QGeoMapViewportChangeEvent behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QGeoMapViewportChangeEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoMapViewportChangeEvent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  cameraData = Field()
  mapSize = Field()
  zoomLevelChanged = Field()
  centerChanged = Field()
  mapSizeChanged = Field()
  tiltChanged = Field()
  bearingChanged = Field()
  rollChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cameraData.GET
  def _getCameraData(self) -> QGeoCameraData:
    """
    Reads Qt's data member 'QGeoCameraData
    QGeoMapViewportChangeEvent::cameraData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoMapViewportChangeEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QGeoCameraData
    #      QGeoMapViewportChangeEvent::cameraData
    address = self.uglySide.call(
        'ritual_get_26QGeoMapViewportChangeEvent10cameraData',
    )
    from . import QGeoCameraData
    return QGeoCameraData._cuteInside(address, self)

  @mapSize.GET
  def _getMapSize(self) -> QSizeF:
    """
    Reads Qt's data member 'QSizeF QGeoMapViewportChangeEvent::mapSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapViewportChangeEvent. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSizeF QGeoMapViewportChangeEvent::mapSize
    address = self.uglySide.call(
        'ritual_get_26QGeoMapViewportChangeEvent7mapSize',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteInside(address, self)

  @zoomLevelChanged.GET
  def _getZoomLevelChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGeoMapViewportChangeEvent::zoomLevelChanged'.
    """
    #  reads the data member bool
    #      QGeoMapViewportChangeEvent::zoomLevelChanged
    return self.uglySide.call(
        'ritual_get_26QGeoMapViewportChangeEvent16zoomLevelChanged',
    )

  @centerChanged.GET
  def _getCenterChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapViewportChangeEvent::centerChanged'.
    """
    #  reads the data member bool QGeoMapViewportChangeEvent::centerChanged
    return self.uglySide.call(
        'ritual_get_26QGeoMapViewportChangeEvent13centerChanged',
    )

  @mapSizeChanged.GET
  def _getMapSizeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapViewportChangeEvent::mapSizeChanged'.
    """
    #  reads the data member bool QGeoMapViewportChangeEvent::mapSizeChanged
    return self.uglySide.call(
        'ritual_get_26QGeoMapViewportChangeEvent14mapSizeChanged',
    )

  @tiltChanged.GET
  def _getTiltChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapViewportChangeEvent::tiltChanged'.
    """
    #  reads the data member bool QGeoMapViewportChangeEvent::tiltChanged
    return self.uglySide.call(
        'ritual_get_26QGeoMapViewportChangeEvent11tiltChanged',
    )

  @bearingChanged.GET
  def _getBearingChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapViewportChangeEvent::bearingChanged'.
    """
    #  reads the data member bool QGeoMapViewportChangeEvent::bearingChanged
    return self.uglySide.call(
        'ritual_get_26QGeoMapViewportChangeEvent14bearingChanged',
    )

  @rollChanged.GET
  def _getRollChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapViewportChangeEvent::rollChanged'.
    """
    #  reads the data member bool QGeoMapViewportChangeEvent::rollChanged
    return self.uglySide.call(
        'ritual_get_26QGeoMapViewportChangeEvent11rollChanged',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cameraData.SET
  def _setCameraData(self, value: QGeoCameraData) -> None:
    """
    Writes Qt's data member 'QGeoCameraData
    QGeoMapViewportChangeEvent::cameraData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGeoCameraData
    if not isinstance(value, QGeoCameraData):
      raise TypeException('cameraData', value, QGeoCameraData)
    #  writes the data member QGeoCameraData
    #      QGeoMapViewportChangeEvent::cameraData
    self.uglySide.call(
        'ritual_set_26QGeoMapViewportChangeEvent10cameraData',
        self._valueOf(value),
    )

  @mapSize.SET
  def _setMapSize(self, value: QSizeF) -> None:
    """
    Writes Qt's data member 'QSizeF QGeoMapViewportChangeEvent::mapSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSizeF
    if not isinstance(value, QSizeF):
      raise TypeException('mapSize', value, QSizeF)
    #  writes the data member QSizeF QGeoMapViewportChangeEvent::mapSize
    self.uglySide.call(
        'ritual_set_26QGeoMapViewportChangeEvent7mapSize',
        self._valueOf(value),
    )

  @zoomLevelChanged.SET
  def _setZoomLevelChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGeoMapViewportChangeEvent::zoomLevelChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('zoomLevelChanged', value, bool)
    #  writes the data member bool
    #      QGeoMapViewportChangeEvent::zoomLevelChanged
    self.uglySide.call(
        'ritual_set_26QGeoMapViewportChangeEvent16zoomLevelChanged', value,
    )

  @centerChanged.SET
  def _setCenterChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapViewportChangeEvent::centerChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('centerChanged', value, bool)
    #  writes the data member bool QGeoMapViewportChangeEvent::centerChanged
    self.uglySide.call(
        'ritual_set_26QGeoMapViewportChangeEvent13centerChanged', value,
    )

  @mapSizeChanged.SET
  def _setMapSizeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGeoMapViewportChangeEvent::mapSizeChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mapSizeChanged', value, bool)
    #  writes the data member bool QGeoMapViewportChangeEvent::mapSizeChanged
    self.uglySide.call(
        'ritual_set_26QGeoMapViewportChangeEvent14mapSizeChanged', value,
    )

  @tiltChanged.SET
  def _setTiltChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapViewportChangeEvent::tiltChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tiltChanged', value, bool)
    #  writes the data member bool QGeoMapViewportChangeEvent::tiltChanged
    self.uglySide.call(
        'ritual_set_26QGeoMapViewportChangeEvent11tiltChanged', value,
    )

  @bearingChanged.SET
  def _setBearingChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGeoMapViewportChangeEvent::bearingChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('bearingChanged', value, bool)
    #  writes the data member bool QGeoMapViewportChangeEvent::bearingChanged
    self.uglySide.call(
        'ritual_set_26QGeoMapViewportChangeEvent14bearingChanged', value,
    )

  @rollChanged.SET
  def _setRollChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapViewportChangeEvent::rollChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rollChanged', value, bool)
    #  writes the data member bool QGeoMapViewportChangeEvent::rollChanged
    self.uglySide.call(
        'ritual_set_26QGeoMapViewportChangeEvent11rollChanged', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoMapViewportChangeEvent:
    """
    Gives a new QGeoMapViewportChangeEvent made by Qt's copy constructor: a
    C++ QGeoMapViewportChangeEvent of its own, which Python owns, holding
    what this one holds.
    """
    return QGeoMapViewportChangeEvent(self)

  def __deepcopy__(self, memo: dict) -> QGeoMapViewportChangeEvent:
    """As '__copy__': C++ copies a QGeoMapViewportChangeEvent whole."""
    return QGeoMapViewportChangeEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoMapViewportChangeEvent::QGeoMapViewportChangeEvent()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapviewportchangeevent.html
    """
    #  QGeoMapViewportChangeEvent::QGeoMapViewportChangeEvent()
    self._noteCreation(QGeoMapViewportChangeEvent, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QGeoMapViewportChangeEventC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoMapViewportChangeEvent) -> None:
    """
    Notes what was given, for Qt's
    'QGeoMapViewportChangeEvent::QGeoMapViewportChangeEvent(const
    QGeoMapViewportChangeEvent &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapviewportchangeevent.html

    Parameters
    ----------

    other : QGeoMapViewportChangeEvent
      Passed on as a value: Qt reads the C++ QGeoMapViewportChangeEvent,
      which stays Python's own.
    """
    #  QGeoMapViewportChangeEvent::QGeoMapViewportChangeEvent(const
    #      QGeoMapViewportChangeEvent &other)
    self._noteCreation(QGeoMapViewportChangeEvent, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QGeoMapViewportChangeEventC1ERKS_',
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
