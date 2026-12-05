"""
Qt3DRender::Render::FilterLayerEntityJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/filterlayerentityjob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::FilterLayerEntityJob to be private: it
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


class FilterLayerEntityJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DRender::Render::FilterLayerEntityJob: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::FilterLayerEntityJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DRender::Render::FilterLayerEntityJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::FilterLayerEntityJob that has a
  ritual and that Python can call so far, 11 names in all: 'setManager',
  'setLayerFilters', 'hasLayerFilter', 'layerFilters', 'run',
  'filterAcceptAnyMatchingLayers', 'filterAcceptAllMatchingLayers',
  'filterDiscardAnyMatchingLayers', 'filterDiscardAllMatchingLayers',
  'filterLayerAndEntity', 'selectAllEntities'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::FilterLayerEntityJob that Python can read are
  attributes, 2 in all: 'm_manager', 'm_layerFilterIds'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'std::vector<Entity *>
    &Qt3DRender::Render::FilterLayerEntityJob::filteredEntities()': gives
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.
  - Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::filterEntityAgainstLayers(
    Entity *entity, const Qt3DCore::QNodeIdVector &layerIds, const
    QLayerFilter::FilterMode filterMode)': takes a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::FilterLayerEntityJob is created at the first
    use, not by 'Qt3DRender::Render::FilterLayerEntityJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::FilterLayerEntityJob.
  - Each name of Qt's Qt3DRender::Render::FilterLayerEntityJob that has no
    cute function yet, 'filterEntityAgainstLayers', 'filteredEntities', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::FilterLayerEntityJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::FilterLayerEntityJob, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_manager = Field()
  m_layerFilterIds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::FilterLayerEntityJob::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::FilterLayerEntityJob::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render20FilterLayerEntityJob9m_manager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_layerFilterIds.GET
  def _getM_layerFilterIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::FilterLayerEntityJob::m_layerFilterIds' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DRender::Render::FilterLayerEntityJob. It keeps this
    object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::FilterLayerEntityJob::m_layerFilterIds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render20FilterLayerEntityJob16m_layerFilte'
        'rIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  def hasLayerFilter(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::FilterLayerEntityJob::hasLayerFilter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html
    """
    #  bool Qt3DRender::Render::FilterLayerEntityJob::hasLayerFilter() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render20FilterLayerEntityJob14hasLayerFilte'
        'rEv',
    )

  def layerFilters(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::FilterLayerEntityJob::layerFilters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::FilterLayerEntityJob::layerFilters() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render20FilterLayerEntityJob12layerFiltersE'
        'v',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::FilterLayerEntityJob::m_manager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::FilterLayerEntityJob::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render20FilterLayerEntityJob9m_manager',
        self._addressOf(value),
    )

  @m_layerFilterIds.SET
  def _setM_layerFilterIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::FilterLayerEntityJob::m_layerFilterIds'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_layerFilterIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::FilterLayerEntityJob::m_layerFilterIds
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render20FilterLayerEntityJob16m_layerFilte'
        'rIds',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setManager(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::setManager(NodeManagers
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::setManager(NodeManagers
    #      *manager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob10setManagerEPNS'
        '0_12NodeManagersE',
        self._addressOf(manager),
    )

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def setLayerFilters(self, layerIds: QList[Qt3DCore.QNodeId]) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::setLayerFilters(const
    Qt3DCore::QNodeIdVector &layerIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html

    Parameters
    ----------

    layerIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::setLayerFilters(const
    #      Qt3DCore::QNodeIdVector &layerIds)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob15setLayerFilter'
        'sERK5QListIN8Qt3DCore7QNodeIdEE',
        self._valueOf(layerIds),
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
    'Qt3DRender::Render::FilterLayerEntityJob::FilterLayerEntityJob()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html
    """
    #  Qt3DRender::Render::FilterLayerEntityJob::FilterLayerEntityJob()
    self._noteCreation(FilterLayerEntityJob, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJobC1Ev',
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
    Calls Qt's 'void Qt3DRender::Render::FilterLayerEntityJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html#run
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::run()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob3runEv',
    )

  @overload(
      WAIT['Qt3DRender.Render.Entity'], QList[WAIT['Qt3DCore.QNodeId']],
  )
  @overload(NoneType, QList[WAIT['Qt3DCore.QNodeId']])
  def filterAcceptAnyMatchingLayers(
      self,
      entity: Optional[Qt3DRender.Render.Entity],
      layerIds: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::filterAcceptAnyMatchingLayers(
    Entity *entity, const Qt3DCore::QNodeIdVector &layerIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html

    Parameters
    ----------

    entity : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    layerIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::
    #      filterAcceptAnyMatchingLayers(Entity *entity, const
    #      Qt3DCore::QNodeIdVector &layerIds)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob29filterAcceptAn'
        'yMatchingLayersEPNS0_6EntityERK5QListIN8Qt3DCore7QNodeIdEE',
        self._addressOf(entity), self._valueOf(layerIds),
    )

  @overload(
      WAIT['Qt3DRender.Render.Entity'], QList[WAIT['Qt3DCore.QNodeId']],
  )
  @overload(NoneType, QList[WAIT['Qt3DCore.QNodeId']])
  def filterAcceptAllMatchingLayers(
      self,
      entity: Optional[Qt3DRender.Render.Entity],
      layerIds: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::filterAcceptAllMatchingLayers(
    Entity *entity, const Qt3DCore::QNodeIdVector &layerIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html

    Parameters
    ----------

    entity : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    layerIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::
    #      filterAcceptAllMatchingLayers(Entity *entity, const
    #      Qt3DCore::QNodeIdVector &layerIds)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob29filterAcceptAl'
        'lMatchingLayersEPNS0_6EntityERK5QListIN8Qt3DCore7QNodeIdEE',
        self._addressOf(entity), self._valueOf(layerIds),
    )

  @overload(
      WAIT['Qt3DRender.Render.Entity'], QList[WAIT['Qt3DCore.QNodeId']],
  )
  @overload(NoneType, QList[WAIT['Qt3DCore.QNodeId']])
  def filterDiscardAnyMatchingLayers(
      self,
      entity: Optional[Qt3DRender.Render.Entity],
      layerIds: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::filterDiscardAnyMatchingLayers(
    Entity *entity, const Qt3DCore::QNodeIdVector &layerIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html

    Parameters
    ----------

    entity : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    layerIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::
    #      filterDiscardAnyMatchingLayers(Entity *entity, const
    #      Qt3DCore::QNodeIdVector &layerIds)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob30filterDiscardA'
        'nyMatchingLayersEPNS0_6EntityERK5QListIN8Qt3DCore7QNodeIdEE',
        self._addressOf(entity), self._valueOf(layerIds),
    )

  @overload(
      WAIT['Qt3DRender.Render.Entity'], QList[WAIT['Qt3DCore.QNodeId']],
  )
  @overload(NoneType, QList[WAIT['Qt3DCore.QNodeId']])
  def filterDiscardAllMatchingLayers(
      self,
      entity: Optional[Qt3DRender.Render.Entity],
      layerIds: QList[Qt3DCore.QNodeId],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::filterDiscardAllMatchingLayers(
    Entity *entity, const Qt3DCore::QNodeIdVector &layerIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html

    Parameters
    ----------

    entity : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    layerIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::
    #      filterDiscardAllMatchingLayers(Entity *entity, const
    #      Qt3DCore::QNodeIdVector &layerIds)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob30filterDiscardA'
        'llMatchingLayersEPNS0_6EntityERK5QListIN8Qt3DCore7QNodeIdEE',
        self._addressOf(entity), self._valueOf(layerIds),
    )

  def filterLayerAndEntity(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::filterLayerAndEntity()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::filterLayerAndEntity()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob20filterLayerAnd'
        'EntityEv',
    )

  def selectAllEntities(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::selectAllEntities()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-filterlayerentityjob.html
    """
    #  void Qt3DRender::Render::FilterLayerEntityJob::selectAllEntities()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render20FilterLayerEntityJob17selectAllEntit'
        'iesEv',
    )

  @staticmethod
  def filterEntityAgainstLayers(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DRender::Render::FilterLayerEntityJob::filterEntityAgainstLayers(
    Entity *entity, const Qt3DCore::QNodeIdVector &layerIds, const
    QLayerFilter::FilterMode filterMode)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.FilterLayerEntityJob.filterEntityAgainstLayers' "
        "has no cute function yet. Qt's 'void "
        "Qt3DRender::Render::FilterLayerEntityJob::filterEntityAgainstLayers"
        "(Entity *entity, const Qt3DCore::QNodeIdVector &layerIds, const "
        "QLayerFilter::FilterMode filterMode)': takes a type Python has no "
        "way to hand over yet.")

  @staticmethod
  def filteredEntities(*__, **_) -> Never:
    """
    Qt's 'std::vector<Entity *>
    &Qt3DRender::Render::FilterLayerEntityJob::filteredEntities()': gives
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.FilterLayerEntityJob.filteredEntities' has no "
        "cute function yet. Qt's 'std::vector<Entity *> "
        "&Qt3DRender::Render::FilterLayerEntityJob::filteredEntities()': "
        "gives 'std::vector<Qt3DRender::Render::Entity *>', which has no "
        "cute class yet.")
