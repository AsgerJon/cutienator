"""
Qt3DLogic::Logic::Manager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DLogic/6.12.0/Qt3DLogic/private/manager_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DLogic::Logic::Manager to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DLogic

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Manager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DLogic::Logic::Manager: a plain Python object
  standing in front of one C++ Qt3DLogic::Logic::Manager.

  What exists
  -----------

  Every function of Qt's Qt3DLogic::Logic::Manager that has a ritual and that
  Python can call so far, 8 names in all: 'setLogicAspect', 'setExecutor',
  'logicHandlerManager', 'appendHandler', 'removeHandler', 'hasFrameActions',
  'triggerLogicFrameUpdates', 'setDeltaTime'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's Qt3DLogic::Logic::Manager
  that Python can read are attributes, 4 in all: 'm_logicComponentIds',
  'm_logicAspect', 'm_executor', 'm_dt'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DLogic::Logic::Manager::~Manager()': the destructor: Python
    never removes a C++ Qt3DLogic::Logic::Manager.

  What to expect
  --------------

  - The C++ Qt3DLogic::Logic::Manager is created at the first use, not by
    'Qt3DLogic::Logic::Manager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DLogic::Logic::Manager.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DLogic::Logic::Manager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DLogic::Logic::Manager, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_logicComponentIds = Field()
  m_logicAspect = Field()
  m_executor = Field()
  m_dt = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_logicComponentIds.GET
  def _getM_logicComponentIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DLogic::Logic::Manager::m_logicComponentIds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DLogic::Logic::Manager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DLogic::Logic::Manager::m_logicComponentIds
    address = self.uglySide.call(
        'ritual_get_9Qt3DLogic5Logic7Manager19m_logicComponentIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_logicAspect.GET
  def _getM_logicAspect(self) -> Optional[Qt3DLogic.QLogicAspect]:
    """
    Reads Qt's data member 'Qt3DLogic::QLogicAspect *
    Qt3DLogic::Logic::Manager::m_logicAspect'.
    """
    #  reads the data member QLogicAspect *
    #      Qt3DLogic::Logic::Manager::m_logicAspect
    address = self.uglySide.call(
        'ritual_get_9Qt3DLogic5Logic7Manager13m_logicAspect',
    )
    return Qt3DLogic.QLogicAspect._cuteAt(address)

  @m_executor.GET
  def _getM_executor(self) -> Optional[Qt3DLogic.Logic.Executor]:
    """
    Reads Qt's data member 'Qt3DLogic::Logic::Executor *
    Qt3DLogic::Logic::Manager::m_executor'.
    """
    #  reads the data member Executor * Qt3DLogic::Logic::Manager::m_executor
    address = self.uglySide.call(
        'ritual_get_9Qt3DLogic5Logic7Manager10m_executor',
    )
    return Qt3DLogic.Logic.Executor._cuteAt(address)

  @m_dt.GET
  def _getM_dt(self) -> float:
    """
    Reads Qt's data member 'float Qt3DLogic::Logic::Manager::m_dt'.
    """
    #  reads the data member float Qt3DLogic::Logic::Manager::m_dt
    return self.uglySide.call('ritual_get_9Qt3DLogic5Logic7Manager4m_dt')

  def logicHandlerManager(self) -> Optional[Qt3DLogic.Logic.HandlerManager]:
    """
    Calls Qt's 'HandlerManager
    *Qt3DLogic::Logic::Manager::logicHandlerManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html#logicHandlerManager

    Returns
    -------

    Optional[Qt3DLogic.Logic.HandlerManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  HandlerManager *Qt3DLogic::Logic::Manager::logicHandlerManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DLogic5Logic7Manager19logicHandlerManagerEv',
    )
    return Qt3DLogic.Logic.HandlerManager._cuteAt(address)

  def hasFrameActions(self) -> bool:
    """
    Calls Qt's 'bool Qt3DLogic::Logic::Manager::hasFrameActions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html#hasFrameActions
    """
    #  bool Qt3DLogic::Logic::Manager::hasFrameActions() const
    return self.uglySide.call(
        'ritual_ZNK9Qt3DLogic5Logic7Manager15hasFrameActionsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_logicComponentIds.SET
  def _setM_logicComponentIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DLogic::Logic::Manager::m_logicComponentIds'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException(
          'm_logicComponentIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DLogic::Logic::Manager::m_logicComponentIds
    self.uglySide.call(
        'ritual_set_9Qt3DLogic5Logic7Manager19m_logicComponentIds',
        self._valueOf(value),
    )

  @m_logicAspect.SET
  def _setM_logicAspect(self, value: Qt3DLogic.QLogicAspect) -> None:
    """
    Writes Qt's data member 'Qt3DLogic::QLogicAspect *
    Qt3DLogic::Logic::Manager::m_logicAspect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DLogic.QLogicAspect, NoneType)):
      raise TypeException(
          'm_logicAspect', value, Qt3DLogic.QLogicAspect, NoneType)
    #  writes the data member QLogicAspect *
    #      Qt3DLogic::Logic::Manager::m_logicAspect
    self.uglySide.call(
        'ritual_set_9Qt3DLogic5Logic7Manager13m_logicAspect',
        self._addressOf(value),
    )

  @m_executor.SET
  def _setM_executor(self, value: Qt3DLogic.Logic.Executor) -> None:
    """
    Writes Qt's data member 'Qt3DLogic::Logic::Executor *
    Qt3DLogic::Logic::Manager::m_executor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DLogic.Logic.Executor, NoneType)):
      raise TypeException(
          'm_executor', value, Qt3DLogic.Logic.Executor, NoneType)
    #  writes the data member Executor *
    #      Qt3DLogic::Logic::Manager::m_executor
    self.uglySide.call(
        'ritual_set_9Qt3DLogic5Logic7Manager10m_executor',
        self._addressOf(value),
    )

  @m_dt.SET
  def _setM_dt(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DLogic::Logic::Manager::m_dt'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dt', value, int, float)
    #  writes the data member float Qt3DLogic::Logic::Manager::m_dt
    self.uglySide.call('ritual_set_9Qt3DLogic5Logic7Manager4m_dt', value)

  @overload(WAIT['Qt3DLogic.QLogicAspect'])
  @overload(NoneType)
  def setLogicAspect(
      self,
      logicAspect: Optional[Qt3DLogic.QLogicAspect],
  ) -> None:
    """
    Calls Qt's 'void Qt3DLogic::Logic::Manager::setLogicAspect(QLogicAspect
    *logicAspect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html#setLogicAspect

    Parameters
    ----------

    logicAspect : Optional[Qt3DLogic.QLogicAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DLogic::Logic::Manager::setLogicAspect(QLogicAspect
    #      *logicAspect)
    self.uglySide.call(
        'ritual_ZN9Qt3DLogic5Logic7Manager14setLogicAspectEPNS_12QLogicAspe'
        'ctE',
        self._addressOf(logicAspect),
    )

  @overload(WAIT['Qt3DLogic.Logic.Executor'])
  @overload(NoneType)
  def setExecutor(
      self,
      executor: Optional[Qt3DLogic.Logic.Executor],
  ) -> None:
    """
    Calls Qt's 'void Qt3DLogic::Logic::Manager::setExecutor(Executor
    *executor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html#setExecutor

    Parameters
    ----------

    executor : Optional[Qt3DLogic.Logic.Executor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DLogic::Logic::Manager::setExecutor(Executor *executor)
    self.uglySide.call(
        'ritual_ZN9Qt3DLogic5Logic7Manager11setExecutorEPNS0_8ExecutorE',
        self._addressOf(executor),
    )

  @overload(float)
  def setDeltaTime(self, dt: float) -> None:
    """
    Calls Qt's 'void Qt3DLogic::Logic::Manager::setDeltaTime(float dt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html#setDeltaTime

    Parameters
    ----------

    dt : float
      Passed on as it is.
    """
    #  void Qt3DLogic::Logic::Manager::setDeltaTime(float dt)
    self.uglySide.call(
        'ritual_ZN9Qt3DLogic5Logic7Manager12setDeltaTimeEf', dt,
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
    Notes what was given, for Qt's 'Qt3DLogic::Logic::Manager::Manager()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html#Manager
    """
    #  Qt3DLogic::Logic::Manager::Manager()
    self._noteCreation(Manager, lambda: Rituals.callFrom(
        'Qt3DLogic', 'ritual_ZN9Qt3DLogic5Logic7ManagerC1Ev',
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

  @overload(WAIT['Qt3DLogic.Logic.Handler'])
  @overload(NoneType)
  def appendHandler(
      self,
      handler: Optional[Qt3DLogic.Logic.Handler],
  ) -> None:
    """
    Calls Qt's 'void Qt3DLogic::Logic::Manager::appendHandler(Handler
    *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html#appendHandler

    Parameters
    ----------

    handler : Optional[Qt3DLogic.Logic.Handler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DLogic::Logic::Manager::appendHandler(Handler *handler)
    self.uglySide.call(
        'ritual_ZN9Qt3DLogic5Logic7Manager13appendHandlerEPNS0_7HandlerE',
        self._addressOf(handler),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeHandler(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DLogic::Logic::Manager::removeHandler(Qt3DCore::QNodeId id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html#removeHandler

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DLogic::Logic::Manager::removeHandler(Qt3DCore::QNodeId id)
    self.uglySide.call(
        'ritual_ZN9Qt3DLogic5Logic7Manager13removeHandlerEN8Qt3DCore7QNodeI'
        'dE',
        self._valueOf(id),
    )

  def triggerLogicFrameUpdates(self) -> None:
    """
    Calls Qt's 'void Qt3DLogic::Logic::Manager::triggerLogicFrameUpdates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-manager.html
    """
    #  void Qt3DLogic::Logic::Manager::triggerLogicFrameUpdates()
    self.uglySide.call(
        'ritual_ZN9Qt3DLogic5Logic7Manager24triggerLogicFrameUpdatesEv',
    )
