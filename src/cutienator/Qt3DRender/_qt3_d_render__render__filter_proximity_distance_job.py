"""
Qt3DRender::Render::FilterProximityDistanceJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/filterproximitydistancejob_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::FilterProximityDistanceJob to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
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
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FilterProximityDistanceJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DRender::Render::FilterProximityDistanceJob: a
  plain Python object standing in front of one C++
  Qt3DRender::Render::FilterProximityDistanceJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DRender::Render::FilterProximityDistanceJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::FilterProximityDistanceJob that
  has a ritual and that Python can call so far, 6 names in all: 'setManager',
  'setProximityFilterIds', 'hasProximityFilter', 'run', 'isRequired',
  'selectAllEntities'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's Qt3DRender::Render::FilterProximityDistanceJob
  that Python can read are attributes, 4 in all: 'm_manager',
  'm_proximityFilterIds', 'm_targetEntity', 'm_distanceThresholdSquared'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::FilterProximityDistanceJob::
    ~FilterProximityDistanceJob()': the destructor: Python never removes a
    C++ Qt3DRender::Render::FilterProximityDistanceJob.
  - Qt's 'const std::vector<Entity *>
    &Qt3DRender::Render::FilterProximityDistanceJob::filteredEntities()
    const': gives 'std::vector<Qt3DRender::Render::Entity *>', which has no
    cute class yet.
  - Qt's 'void
    Qt3DRender::Render::FilterProximityDistanceJob::filterEntities(const
    std::vector<Entity *> &entitiesToFilter)': names
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::FilterProximityDistanceJob is created at the
    first use, not by 'Qt3DRender::Render::FilterProximityDistanceJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::Render::FilterProximityDistanceJob.
  - Each name of Qt's Qt3DRender::Render::FilterProximityDistanceJob that has
    no cute function yet, 'filterEntities', 'filteredEntities', holds a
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
  __qt_class__ = 'Qt3DRender::Render::FilterProximityDistanceJob'

  #  A C++ Qt3DRender::Render::FilterProximityDistanceJob Python makes is of
  #  a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_FilterProximityDistanceJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::FilterProximityDistanceJob,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_manager = Field()
  m_proximityFilterIds = Field()
  m_targetEntity = Field()
  m_distanceThresholdSquared = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::FilterProximityDistanceJob::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::FilterProximityDistanceJob::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render26FilterProximityDistanceJob9m_manag'
        'er',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_proximityFilterIds.GET
  def _getM_proximityFilterIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::FilterProximityDistanceJob::m_proximityFilterIds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::FilterProximityDistanceJob.
    It keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::FilterProximityDistanceJob::
    #      m_proximityFilterIds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render26FilterProximityDistanceJob20m_prox'
        'imityFilterIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_targetEntity.GET
  def _getM_targetEntity(self) -> Optional[Qt3DRender.Render.Entity]:
    """
    Reads Qt's data member 'Qt3DRender::Render::Entity *
    Qt3DRender::Render::FilterProximityDistanceJob::m_targetEntity'.
    """
    #  reads the data member Entity *
    #      Qt3DRender::Render::FilterProximityDistanceJob::m_targetEntity
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render26FilterProximityDistanceJob14m_targ'
        'etEntity',
    )
    return Qt3DRender.Render.Entity._cuteAt(address)

  @m_distanceThresholdSquared.GET
  def _getM_distanceThresholdSquared(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::Render::FilterProximityDistanceJob::m_distanceThresholdSquared'.
    """
    #  reads the data member float
    #      Qt3DRender::Render::FilterProximityDistanceJob::
    #      m_distanceThresholdSquared
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render26FilterProximityDistanceJob26m_dist'
        'anceThresholdSquared',
    )

  def hasProximityFilter(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::FilterProximityDistanceJob::hasProximityFilter()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterproximitydistancejob.html
    """
    #  bool Qt3DRender::Render::FilterProximityDistanceJob::
    #      hasProximityFilter() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render26FilterProximityDistanceJob18hasProx'
        'imityFilterEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::FilterProximityDistanceJob::m_manager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::FilterProximityDistanceJob::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render26FilterProximityDistanceJob9m_manag'
        'er',
        self._addressOf(value),
    )

  @m_proximityFilterIds.SET
  def _setM_proximityFilterIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::FilterProximityDistanceJob::m_proximityFilterIds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_proximityFilterIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::FilterProximityDistanceJob::
    #      m_proximityFilterIds
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render26FilterProximityDistanceJob20m_prox'
        'imityFilterIds',
        self._valueOf(value),
    )

  @m_targetEntity.SET
  def _setM_targetEntity(self, value: Qt3DRender.Render.Entity) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::Entity *
    Qt3DRender::Render::FilterProximityDistanceJob::m_targetEntity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.Entity, NoneType)):
      raise TypeException(
          'm_targetEntity', value, Qt3DRender.Render.Entity, NoneType)
    #  writes the data member Entity *
    #      Qt3DRender::Render::FilterProximityDistanceJob::m_targetEntity
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render26FilterProximityDistanceJob14m_targ'
        'etEntity',
        self._addressOf(value),
    )

  @m_distanceThresholdSquared.SET
  def _setM_distanceThresholdSquared(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::Render::FilterProximityDistanceJob::m_distanceThresholdSquared'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distanceThresholdSquared', value, int, float)
    #  writes the data member float
    #      Qt3DRender::Render::FilterProximityDistanceJob::
    #      m_distanceThresholdSquared
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render26FilterProximityDistanceJob26m_dist'
        'anceThresholdSquared',
        value,
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setManager(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterProximityDistanceJob::setManager(NodeManagers
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterproximitydistancejob.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::FilterProximityDistanceJob::setManager(
    #      NodeManagers *manager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render26FilterProximityDistanceJob10setManag'
        'erEPNS0_12NodeManagersE',
        self._addressOf(manager),
    )

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def setProximityFilterIds(
      self,
      proximityFilterIds: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterProximityDistanceJob::setProximityFilterIds(
    const Qt3DCore::QNodeIdVector &proximityFilterIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterproximitydistancejob.html

    Parameters
    ----------

    proximityFilterIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::FilterProximityDistanceJob::
    #      setProximityFilterIds(const Qt3DCore::QNodeIdVector
    #      &proximityFilterIds)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render26FilterProximityDistanceJob21setProxi'
        'mityFilterIdsERK5QListIN8Qt3DCore7QNodeIdEE',
        self._valueOf(proximityFilterIds),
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
    'Qt3DRender::Render::FilterProximityDistanceJob::
    FilterProximityDistanceJob()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterproximitydistancejob.html
    """
    #  Qt3DRender::Render::FilterProximityDistanceJob::
    #      FilterProximityDistanceJob()
    self._noteCreation(FilterProximityDistanceJob, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render26FilterProximityDistanceJobC1Ev',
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

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::FilterProximityDistanceJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterproximitydistancejob.html
    """
    #  void Qt3DRender::Render::FilterProximityDistanceJob::run()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render26FilterProximityDistanceJob3runEv',
    )

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::FilterProximityDistanceJob::isRequired()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterproximitydistancejob.html
    """
    #  bool Qt3DRender::Render::FilterProximityDistanceJob::isRequired()
    ritual = (
        'ritual_ZN10Qt3DRender6Render26FilterProximityDistanceJob10isRequir'
        'edEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render26FilterProximityDistanceJob10is'
          'RequiredEv')
    return self.uglySide.call(ritual)

  def selectAllEntities(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterProximityDistanceJob::selectAllEntities()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterproximitydistancejob.html
    """
    #  void
    #      Qt3DRender::Render::FilterProximityDistanceJob::selectAllEntities(
    #      )
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render26FilterProximityDistanceJob17selectAl'
        'lEntitiesEv',
    )

  @staticmethod
  def filterEntities(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DRender::Render::FilterProximityDistanceJob::filterEntities(const
    std::vector<Entity *> &entitiesToFilter)': names
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.FilterProximityDistanceJob.filterEntities' has "
        "no cute function yet. Qt's 'void "
        "Qt3DRender::Render::FilterProximityDistanceJob::filterEntities(cons"
        "t std::vector<Entity *> &entitiesToFilter)': names "
        "'std::vector<Qt3DRender::Render::Entity *>', which has no cute "
        "class yet.")

  @staticmethod
  def filteredEntities(*__, **_) -> Never:
    """
    Qt's 'const std::vector<Entity *>
    &Qt3DRender::Render::FilterProximityDistanceJob::filteredEntities()
    const': gives 'std::vector<Qt3DRender::Render::Entity *>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.FilterProximityDistanceJob.filteredEntities' "
        "has no cute function yet. Qt's 'const std::vector<Entity *> "
        "&Qt3DRender::Render::FilterProximityDistanceJob::filteredEntities()"
        " const': gives 'std::vector<Qt3DRender::Render::Entity *>', which "
        "has no cute class yet.")
