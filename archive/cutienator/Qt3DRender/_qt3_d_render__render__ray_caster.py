"""
Qt3DRender::Render::RayCaster binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/raycaster_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::RayCaster to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint
  from ..QtGui import QVector3D

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RayCaster(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::RayCaster: a plain Python object
  standing in front of one C++ Qt3DRender::Render::RayCaster.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::RayCaster is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RayCaster that has a ritual and
  that Python can call so far, 11 names in all: 'type', 'runMode', 'origin',
  'direction', 'length', 'position', 'layerIds', 'filterMode',
  'syncFromFrontEnd', 'cleanup', 'notifyJob'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::RayCaster that Python can read are attributes, 8 in
  all: 'm_type', 'm_runMode', 'm_origin', 'm_direction', 'm_length',
  'm_position', 'm_layerIds', 'm_filterMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::RayCaster::~RayCaster()': the destructor:
    Python never removes a C++ Qt3DRender::Render::RayCaster.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RayCaster is created at the first use, not by
    'Qt3DRender::Render::RayCaster(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::RayCaster.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RayCaster'

  #  A C++ Qt3DRender::Render::RayCaster Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_RayCaster'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::RayCaster, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_type = Field()
  m_runMode = Field()
  m_origin = Field()
  m_direction = Field()
  m_length = Field()
  m_position = Field()
  m_layerIds = Field()
  m_filterMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Qt3DRender.QAbstractRayCasterPrivate.RayCasterType:
    """
    Reads Qt's data member
    'Qt3DRender::QAbstractRayCasterPrivate::RayCasterType
    Qt3DRender::Render::RayCaster::m_type'.
    """
    #  reads the data member QAbstractRayCasterPrivate::RayCasterType
    #      Qt3DRender::Render::RayCaster::m_type
    return Qt3DRender.QAbstractRayCasterPrivate.RayCasterType(
        self.uglySide.call('ritual_get_10Qt3DRender6Render9RayCaster6m_type'))

  @m_runMode.GET
  def _getM_runMode(self) -> Qt3DRender.QAbstractRayCaster.RunMode:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractRayCaster::RunMode
    Qt3DRender::Render::RayCaster::m_runMode'.
    """
    #  reads the data member QAbstractRayCaster::RunMode
    #      Qt3DRender::Render::RayCaster::m_runMode
    return Qt3DRender.QAbstractRayCaster.RunMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9RayCaster9m_runMode',
    ))

  @m_origin.GET
  def _getM_origin(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::Render::RayCaster::m_origin' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Render::RayCaster. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::Render::RayCaster::m_origin
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9RayCaster8m_origin',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_direction.GET
  def _getM_direction(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::Render::RayCaster::m_direction' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::RayCaster. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::Render::RayCaster::m_direction
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9RayCaster11m_direction',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_length.GET
  def _getM_length(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::Render::RayCaster::m_length'.
    """
    #  reads the data member float Qt3DRender::Render::RayCaster::m_length
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9RayCaster8m_length',
    )

  @m_position.GET
  def _getM_position(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint Qt3DRender::Render::RayCaster::m_position'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::RayCaster. It keeps this
    object alive while it is held.
    """
    #  reads the data member QPoint Qt3DRender::Render::RayCaster::m_position
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9RayCaster10m_position',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_layerIds.GET
  def _getM_layerIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::RayCaster::m_layerIds' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Render::RayCaster. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::RayCaster::m_layerIds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9RayCaster10m_layerIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_filterMode.GET
  def _getM_filterMode(self) -> Qt3DRender.QAbstractRayCaster.FilterMode:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractRayCaster::FilterMode
    Qt3DRender::Render::RayCaster::m_filterMode'.
    """
    #  reads the data member QAbstractRayCaster::FilterMode
    #      Qt3DRender::Render::RayCaster::m_filterMode
    return Qt3DRender.QAbstractRayCaster.FilterMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9RayCaster12m_filterMode',
    ))

  def type(self) -> Qt3DRender.QAbstractRayCasterPrivate.RayCasterType:
    """
    Calls Qt's 'QAbstractRayCasterPrivate::RayCasterType
    Qt3DRender::Render::RayCaster::type() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#type

    Returns
    -------

    Qt3DRender.QAbstractRayCasterPrivate.RayCasterType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QAbstractRayCasterPrivate.RayCasterType(number)' gives.
    """
    #  QAbstractRayCasterPrivate::RayCasterType
    #      Qt3DRender::Render::RayCaster::type() const
    return Qt3DRender.QAbstractRayCasterPrivate.RayCasterType(
        self.uglySide.call('ritual_ZNK10Qt3DRender6Render9RayCaster4typeEv'))

  def runMode(self) -> Qt3DRender.QAbstractRayCaster.RunMode:
    """
    Calls Qt's 'QAbstractRayCaster::RunMode
    Qt3DRender::Render::RayCaster::runMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#runMode

    Returns
    -------

    Qt3DRender.QAbstractRayCaster.RunMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QAbstractRayCaster.RunMode(number)' gives.
    """
    #  QAbstractRayCaster::RunMode Qt3DRender::Render::RayCaster::runMode()
    #      const
    return Qt3DRender.QAbstractRayCaster.RunMode(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9RayCaster7runModeEv',
    ))

  def origin(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D Qt3DRender::Render::RayCaster::origin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#origin

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Qt3DRender::Render::RayCaster::origin() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9RayCaster6originEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def direction(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D Qt3DRender::Render::RayCaster::direction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#direction

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Qt3DRender::Render::RayCaster::direction() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9RayCaster9directionEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def length(self) -> float:
    """
    Calls Qt's 'float Qt3DRender::Render::RayCaster::length() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#length
    """
    #  float Qt3DRender::Render::RayCaster::length() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9RayCaster6lengthEv',
    )

  def position(self) -> QPoint:
    """
    Calls Qt's 'QPoint Qt3DRender::Render::RayCaster::position() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#position

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint Qt3DRender::Render::RayCaster::position() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9RayCaster8positionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def layerIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::RayCaster::layerIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#layerIds

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  Qt3DCore::QNodeIdVector Qt3DRender::Render::RayCaster::layerIds()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9RayCaster8layerIdsEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def filterMode(self) -> Qt3DRender.QAbstractRayCaster.FilterMode:
    """
    Calls Qt's 'QAbstractRayCaster::FilterMode
    Qt3DRender::Render::RayCaster::filterMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#filterMode

    Returns
    -------

    Qt3DRender.QAbstractRayCaster.FilterMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QAbstractRayCaster.FilterMode(number)' gives.
    """
    #  QAbstractRayCaster::FilterMode
    #      Qt3DRender::Render::RayCaster::filterMode() const
    return Qt3DRender.QAbstractRayCaster.FilterMode(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9RayCaster10filterModeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(
      self,
      value: Qt3DRender.QAbstractRayCasterPrivate.RayCasterType,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QAbstractRayCasterPrivate::RayCasterType
    Qt3DRender::Render::RayCaster::m_type'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractRayCasterPrivate.RayCasterType):
      raise TypeException(
          'm_type', value, Qt3DRender.QAbstractRayCasterPrivate.RayCasterType)
    #  writes the data member QAbstractRayCasterPrivate::RayCasterType
    #      Qt3DRender::Render::RayCaster::m_type
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9RayCaster6m_type', value.value,
    )

  @m_runMode.SET
  def _setM_runMode(
      self,
      value: Qt3DRender.QAbstractRayCaster.RunMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractRayCaster::RunMode
    Qt3DRender::Render::RayCaster::m_runMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractRayCaster.RunMode):
      raise TypeException(
          'm_runMode', value, Qt3DRender.QAbstractRayCaster.RunMode)
    #  writes the data member QAbstractRayCaster::RunMode
    #      Qt3DRender::Render::RayCaster::m_runMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9RayCaster9m_runMode', value.value,
    )

  @m_origin.SET
  def _setM_origin(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::Render::RayCaster::m_origin'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_origin', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::Render::RayCaster::m_origin
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9RayCaster8m_origin',
        self._valueOf(value),
    )

  @m_direction.SET
  def _setM_direction(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::Render::RayCaster::m_direction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_direction', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::Render::RayCaster::m_direction
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9RayCaster11m_direction',
        self._valueOf(value),
    )

  @m_length.SET
  def _setM_length(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DRender::Render::RayCaster::m_length'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_length', value, int, float)
    #  writes the data member float Qt3DRender::Render::RayCaster::m_length
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9RayCaster8m_length', value,
    )

  @m_position.SET
  def _setM_position(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    Qt3DRender::Render::RayCaster::m_position'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_position', value, QPoint)
    #  writes the data member QPoint
    #      Qt3DRender::Render::RayCaster::m_position
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9RayCaster10m_position',
        self._valueOf(value),
    )

  @m_layerIds.SET
  def _setM_layerIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::RayCaster::m_layerIds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_layerIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::RayCaster::m_layerIds
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9RayCaster10m_layerIds',
        self._valueOf(value),
    )

  @m_filterMode.SET
  def _setM_filterMode(
      self,
      value: Qt3DRender.QAbstractRayCaster.FilterMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractRayCaster::FilterMode
    Qt3DRender::Render::RayCaster::m_filterMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractRayCaster.FilterMode):
      raise TypeException(
          'm_filterMode', value, Qt3DRender.QAbstractRayCaster.FilterMode)
    #  writes the data member QAbstractRayCaster::FilterMode
    #      Qt3DRender::Render::RayCaster::m_filterMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9RayCaster12m_filterMode',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::RayCaster::RayCaster()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#RayCaster
    """
    #  Qt3DRender::Render::RayCaster::RayCaster()
    self._noteCreation(RayCaster, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9RayCasterC1Ev',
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

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::RayCaster::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::RayCaster::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render9RayCaster16syncFromFrontEndEPKN8Qt3DC'
        'ore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render9RayCaster16syncFromFrontEndEPKN'
          '8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::RayCaster::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#cleanup
    """
    #  void Qt3DRender::Render::RayCaster::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render9RayCaster7cleanupEv')

  def notifyJob(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::RayCaster::notifyJob()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-raycaster.html#notifyJob
    """
    #  void Qt3DRender::Render::RayCaster::notifyJob()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render9RayCaster9notifyJobEv')
