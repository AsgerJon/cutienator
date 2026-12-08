"""
Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class HierarchicalEntityPicker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's
  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker: a plain Python
  object standing in front of one C++
  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker.

  C++ hands a Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker
  around as a copy, so every C++
  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's
  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker that has a
  ritual and that Python can call so far, 3 names in all:
  'setLayerFilterIds', 'setLayerIds', 'collectHits'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker that Python can
  read are attributes, 5 in all: 'm_ray', 'm_objectPickersRequired',
  'm_layerFilterIds', 'm_layerIds', 'm_layerFilterMode'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HitList
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::hits()
    const': gives a type Python has no way to take yet.
  - Qt's 'const std::vector<Entity *>
    &Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::entities()
    const': gives 'std::vector<Qt3DRender::Render::Entity *>', which has no
    cute class yet.
  - Qt's 'QHash<Qt3DCore::QNodeId, int>
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    entityToPriorityTable() const': gives a type Python has no way to take
    yet.
  - Qt's 'Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    ~HierarchicalEntityPicker()': the destructor: Python removes its C++
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker is
    created at the first use, not by
    'Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker.
  - Each name of Qt's
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker that has no
    cute function yet, 'entities', 'entityToPriorityTable', 'hits', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker'

  #  Qt's '~Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker()'.
  #  Naming it makes this a value class: Python owns every C++
  #  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPickerD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_ray = Field()
  m_objectPickersRequired = Field()
  m_layerFilterIds = Field()
  m_layerIds = Field()
  m_layerFilterMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ray.GET
  def _getM_ray(self) -> Qt3DRender.RayCasting.QRay3D:
    """
    Reads Qt's data member 'Qt3DRender::RayCasting::QRay3D
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_ray' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker. It keeps this
    object alive while it is held.
    """
    #  reads the data member RayCasting::QRay3D
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_ray
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker5m_ray',
    )
    return Qt3DRender.RayCasting.QRay3D._cuteInside(address, self)

  @m_objectPickersRequired.GET
  def _getM_objectPickersRequired(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_objectPickersRequired'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      m_objectPickersRequired
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker23m_objectPickersRequired',
    )

  @m_layerFilterIds.GET
  def _getM_layerFilterIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_layerFilterIds'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      m_layerFilterIds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker16m_layerFilterIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_layerIds.GET
  def _getM_layerIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_layerIds'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      m_layerIds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker10m_layerIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_layerFilterMode.GET
  def _getM_layerFilterMode(
      self,
  ) -> Qt3DRender.QAbstractRayCaster.FilterMode:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractRayCaster::FilterMode
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_layerFilterMode'.
    """
    #  reads the data member QAbstractRayCaster::FilterMode
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      m_layerFilterMode
    return Qt3DRender.QAbstractRayCaster.FilterMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker17m_layerFilterMode',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ray.SET
  def _setM_ray(self, value: Qt3DRender.RayCasting.QRay3D) -> None:
    """
    Writes Qt's data member 'Qt3DRender::RayCasting::QRay3D
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_ray'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.RayCasting.QRay3D):
      raise TypeException('m_ray', value, Qt3DRender.RayCasting.QRay3D)
    #  writes the data member RayCasting::QRay3D
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_ray
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker5m_ray',
        self._valueOf(value),
    )

  @m_objectPickersRequired.SET
  def _setM_objectPickersRequired(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_objectPickersRequired'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_objectPickersRequired', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      m_objectPickersRequired
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker23m_objectPickersRequired',
        value,
    )

  @m_layerFilterIds.SET
  def _setM_layerFilterIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_layerFilterIds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_layerFilterIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      m_layerFilterIds
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker16m_layerFilterIds',
        self._valueOf(value),
    )

  @m_layerIds.SET
  def _setM_layerIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_layerIds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_layerIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      m_layerIds
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker10m_layerIds',
        self._valueOf(value),
    )

  @m_layerFilterMode.SET
  def _setM_layerFilterMode(
      self,
      value: Qt3DRender.QAbstractRayCaster.FilterMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractRayCaster::FilterMode
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::m_layerFilterMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractRayCaster.FilterMode):
      raise TypeException(
          'm_layerFilterMode', value, Qt3DRender.QAbstractRayCaster.FilterMode)
    #  writes the data member QAbstractRayCaster::FilterMode
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      m_layerFilterMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils24HierarchicalEntityPi'
        'cker17m_layerFilterMode',
        value.value,
    )

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def setLayerFilterIds(
      self,
      layerFilterIds: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    setLayerFilterIds(const Qt3DCore::QNodeIdVector &layerFilterIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-hierarchicalentitypicker.html

    Parameters
    ----------

    layerFilterIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      setLayerFilterIds(const Qt3DCore::QNodeIdVector &layerFilterIds)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPick'
        'er17setLayerFilterIdsERK5QListIN8Qt3DCore7QNodeIdEE',
        self._valueOf(layerFilterIds),
    )

  @overload(
      QList[WAIT['Qt3DCore.QNodeId']],
      Qt3DRender.QAbstractRayCaster.FilterMode,
  )
  def setLayerIds(
      self,
      layerIds: QList[Qt3DCore.QNodeId],
      mode: Qt3DRender.QAbstractRayCaster.FilterMode,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::setLayerIds(
    const Qt3DCore::QNodeIdVector &layerIds, QAbstractRayCaster::FilterMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-hierarchicalentitypicker.html

    Parameters
    ----------

    layerIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    mode : Qt3DRender.QAbstractRayCaster.FilterMode
      Passed on as its number.
    """
    #  void Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      setLayerIds(const Qt3DCore::QNodeIdVector &layerIds,
    #      QAbstractRayCaster::FilterMode mode)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPick'
        'er11setLayerIdsERK5QListIN8Qt3DCore7QNodeIdEENS_18QAbstractRayCast'
        'er10FilterModeE',
        self._valueOf(layerIds), mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> HierarchicalEntityPicker:
    """
    Gives a new Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker
    made by Qt's copy constructor: a C++
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker of its own,
    which Python owns, holding what this one holds.
    """
    return HierarchicalEntityPicker(self)

  def __deepcopy__(self, memo: dict) -> HierarchicalEntityPicker:
    """As '__copy__': C++ copies a Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker whole."""
    return HierarchicalEntityPicker(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'])
  @overload(WAIT['Qt3DRender.RayCasting.QRay3D'], bool)
  def __init__(
      self,
      ray: Qt3DRender.RayCasting.QRay3D,
      requireObjectPicker: bool = True,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    HierarchicalEntityPicker(const RayCasting::QRay3D &ray, bool
    requireObjectPicker)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-hierarchicalentitypicker.html

    Parameters
    ----------

    ray : Qt3DRender.RayCasting.QRay3D
      Passed on as a value: Qt reads the C++ Qt3DRender::RayCasting::QRay3D,
      which stays Python's own.

    requireObjectPicker : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      HierarchicalEntityPicker(const RayCasting::QRay3D &ray, bool
    #      requireObjectPicker)
    self._noteCreation(HierarchicalEntityPicker, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPick'
        'erC1ERKNS_10RayCasting6QRay3DEb',
        self._valueOf(ray), requireObjectPicker,
    ))

  @overload(THIS)
  def __init__(self, other: HierarchicalEntityPicker) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    HierarchicalEntityPicker(const
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-hierarchicalentitypicker.html

    Parameters
    ----------

    other : HierarchicalEntityPicker
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker, which stays
      Python's own.
    """
    #  Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      HierarchicalEntityPicker(const
    #      Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker &other)
    self._noteCreation(HierarchicalEntityPicker, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPick'
        'erC1ERKS2_',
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

  @overload(
      WAIT['Qt3DRender.Render.NodeManagers'],
      WAIT['Qt3DRender.Render.Entity'],
  )
  @overload(WAIT['Qt3DRender.Render.NodeManagers'], NoneType)
  @overload(NoneType, WAIT['Qt3DRender.Render.Entity'])
  @overload(NoneType, NoneType)
  def collectHits(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
      root: Optional[Qt3DRender.Render.Entity],
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::collectHits(
    NodeManagers *manager, Entity *root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-hierarchicalentitypicker.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    root : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    #      collectHits(NodeManagers *manager, Entity *root)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render12PickingUtils24HierarchicalEntityPick'
        'er11collectHitsEPNS0_12NodeManagersEPNS0_6EntityE',
        self._addressOf(manager), self._addressOf(root),
    )

  @staticmethod
  def entities(*__, **_) -> Never:
    """
    Qt's 'const std::vector<Entity *>
    &Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::entities()
    const': gives 'std::vector<Qt3DRender::Render::Entity *>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.PickingUtils.HierarchicalEntityPicker.entities' "
        "has no cute function yet. Qt's 'const std::vector<Entity *> "
        "&Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::entiti"
        "es() const': gives 'std::vector<Qt3DRender::Render::Entity *>', "
        "which has no cute class yet.")

  @staticmethod
  def entityToPriorityTable(*__, **_) -> Never:
    """
    Qt's 'QHash<Qt3DCore::QNodeId, int>
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::
    entityToPriorityTable() const': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.PickingUtils.HierarchicalEntityPicker.entityToPr"
        "iorityTable' has no cute function yet. Qt's "
        "'QHash<Qt3DCore::QNodeId, int> "
        "Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::entityT"
        "oPriorityTable() const': gives a type Python has no way to take "
        "yet.")

  @staticmethod
  def hits(*__, **_) -> Never:
    """
    Qt's 'HitList
    Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::hits()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.PickingUtils.HierarchicalEntityPicker.hits' has "
        "no cute function yet. Qt's 'HitList "
        "Qt3DRender::Render::PickingUtils::HierarchicalEntityPicker::hits() "
        "const': gives a type Python has no way to take yet.")
