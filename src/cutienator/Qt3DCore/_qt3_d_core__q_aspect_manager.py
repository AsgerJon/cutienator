"""
Qt3DCore::QAspectManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qaspectmanager_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::QAspectManager to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QObject
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAspectManager(QObject, Qt3DCore.QAbstractFrontEndNodeManager):
  """
  The cute side of Qt's Qt3DCore::QAspectManager: a plain Python object
  standing in front of one C++ Qt3DCore::QAspectManager.

  It is built on the cute 'QObject', as Qt's Qt3DCore::QAspectManager is
  built on Qt's QObject, and has everything that class has. It is built on
  the cute 'Qt3DCore::QAbstractFrontEndNodeManager' as well, as Qt's
  Qt3DCore::QAspectManager is built on Qt's
  Qt3DCore::QAbstractFrontEndNodeManager too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAspectManager that has a ritual and that
  Python can call so far, 28 names in all: 'metaObject', 'tr', 'engine',
  'scheduler', 'setRunMode', 'enterSimulationLoop', 'exitSimulationLoop',
  'isShuttingDown', 'initialize', 'shutdown', 'processFrame',
  'setRootEntity', 'addNodes', 'removeNodes', 'registerAspect',
  'unregisterAspect', 'aspects', 'aspect', 'jobManager', 'changeArbiter',
  'serviceLocator', 'setPostConstructorInit', 'lookupNode', 'lookupNodes',
  'scene', 'jobsInLastFrame', 'dumpJobsOnNextFrame', 'requestNextFrame'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QAspectManager that Python can read are attributes, 13 in all:
  'm_engine', 'm_aspects', 'm_root', 'm_data', 'm_scheduler', 'm_jobManager',
  'm_changeArbiter', 'm_simulationLoopRunning', 'm_driveMode',
  'm_nodeTreeChanges', 'm_postConstructorInit', 'm_jobsInLastFrame',
  'm_dumpJobs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::QAspectManager::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int Qt3DCore::QAspectManager::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DCore::QAspectManager::~QAspectManager()': the destructor:
    Python never removes a C++ Qt3DCore::QAspectManager.

  What has no ritual
  ------------------

  2 of the 35 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::QAspectManager is created at the first use, not by
    'Qt3DCore::QAspectManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QAspectManager.
  - Qt tells when it has removed the C++ Qt3DCore::QAspectManager. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString Qt3DCore::QAspectManager::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DCore::QAspectManager::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore14QAspectManager2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAspectManager'

  #  Qt's Qt3DCore::QAspectManager is built on more than one class. The part
  #  of a C++ Qt3DCore::QAspectManager that belongs to a class after the
  #  first begins somewhere inside the object, and the ritual named for that
  #  class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'Qt3DCore::QAbstractFrontEndNodeManager':
          'ritual_cast_Qt3DCore_QAspectManager_Qt3DCore_QAbstractFrontEndNodeManager',
  }

  #  A C++ Qt3DCore::QAspectManager Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAspectManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QAspectManager, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_engine = Field()
  m_aspects = Field()
  m_root = Field()
  m_data = Field()
  m_scheduler = Field()
  m_jobManager = Field()
  m_changeArbiter = Field()
  m_simulationLoopRunning = Field()
  m_driveMode = Field()
  m_nodeTreeChanges = Field()
  m_postConstructorInit = Field()
  m_jobsInLastFrame = Field()
  m_dumpJobs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.GET
  def _getM_engine(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DCore::QAspectManager::m_engine'.
    """
    #  reads the data member QAspectEngine *
    #      Qt3DCore::QAspectManager::m_engine
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager8m_engine',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  @m_aspects.GET
  def _getM_aspects(self) -> QList[Qt3DCore.QAbstractAspect]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QAbstractAspect *>
    Qt3DCore::QAspectManager::m_aspects' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Qt3DCore::QAspectManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAspect *>
    #      Qt3DCore::QAspectManager::m_aspects
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager9m_aspects',
    )
    return QList[Qt3DCore.QAbstractAspect]._cuteInside(address, self)

  @m_root.GET
  def _getM_root(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::QAspectManager::m_root'.
    """
    #  reads the data member QEntity * Qt3DCore::QAspectManager::m_root
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager6m_root',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @m_data.GET
  def _getM_data(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap Qt3DCore::QAspectManager::m_data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QAspectManager. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariantMap Qt3DCore::QAspectManager::m_data
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager6m_data',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @m_scheduler.GET
  def _getM_scheduler(self) -> Optional[Qt3DCore.QScheduler]:
    """
    Reads Qt's data member 'Qt3DCore::QScheduler *
    Qt3DCore::QAspectManager::m_scheduler'.
    """
    #  reads the data member QScheduler *
    #      Qt3DCore::QAspectManager::m_scheduler
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager11m_scheduler',
    )
    return Qt3DCore.QScheduler._cuteAt(address)

  @m_jobManager.GET
  def _getM_jobManager(self) -> Optional[Qt3DCore.QAbstractAspectJobManager]:
    """
    Reads Qt's data member 'Qt3DCore::QAbstractAspectJobManager *
    Qt3DCore::QAspectManager::m_jobManager'.
    """
    #  reads the data member QAbstractAspectJobManager *
    #      Qt3DCore::QAspectManager::m_jobManager
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager12m_jobManager',
    )
    return Qt3DCore.QAbstractAspectJobManager._cuteAt(address)

  @m_changeArbiter.GET
  def _getM_changeArbiter(self) -> Optional[Qt3DCore.QChangeArbiter]:
    """
    Reads Qt's data member 'Qt3DCore::QChangeArbiter *
    Qt3DCore::QAspectManager::m_changeArbiter'.
    """
    #  reads the data member QChangeArbiter *
    #      Qt3DCore::QAspectManager::m_changeArbiter
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager15m_changeArbiter',
    )
    return Qt3DCore.QChangeArbiter._cuteAt(address)

  @m_simulationLoopRunning.GET
  def _getM_simulationLoopRunning(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QAspectManager::m_simulationLoopRunning'.
    """
    #  reads the data member bool
    #      Qt3DCore::QAspectManager::m_simulationLoopRunning
    return self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager23m_simulationLoopRunning',
    )

  @m_driveMode.GET
  def _getM_driveMode(self) -> Qt3DCore.QAspectEngine.RunMode:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine::RunMode
    Qt3DCore::QAspectManager::m_driveMode'.
    """
    #  reads the data member QAspectEngine::RunMode
    #      Qt3DCore::QAspectManager::m_driveMode
    return Qt3DCore.QAspectEngine.RunMode(self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager11m_driveMode',
    ))

  @m_nodeTreeChanges.GET
  def _getM_nodeTreeChanges(self) -> QList[Qt3DCore.NodeTreeChange]:
    """
    Reads Qt's data member 'QList<Qt3DCore::NodeTreeChange>
    Qt3DCore::QAspectManager::m_nodeTreeChanges' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::QAspectManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<NodeTreeChange>
    #      Qt3DCore::QAspectManager::m_nodeTreeChanges
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager17m_nodeTreeChanges',
    )
    return QList[Qt3DCore.NodeTreeChange]._cuteInside(address, self)

  @m_postConstructorInit.GET
  def _getM_postConstructorInit(
      self,
  ) -> Optional[Qt3DCore.NodePostConstructorInit]:
    """
    Reads Qt's data member 'Qt3DCore::NodePostConstructorInit *
    Qt3DCore::QAspectManager::m_postConstructorInit'.
    """
    #  reads the data member NodePostConstructorInit *
    #      Qt3DCore::QAspectManager::m_postConstructorInit
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager21m_postConstructorInit',
    )
    return Qt3DCore.NodePostConstructorInit._cuteAt(address)

  @m_jobsInLastFrame.GET
  def _getM_jobsInLastFrame(self) -> int:
    """
    Reads Qt's data member 'int Qt3DCore::QAspectManager::m_jobsInLastFrame'.
    """
    #  reads the data member int Qt3DCore::QAspectManager::m_jobsInLastFrame
    return self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager17m_jobsInLastFrame',
    )

  @m_dumpJobs.GET
  def _getM_dumpJobs(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::QAspectManager::m_dumpJobs'.
    """
    #  reads the data member bool Qt3DCore::QAspectManager::m_dumpJobs
    return self.uglySide.call(
        'ritual_get_8Qt3DCore14QAspectManager10m_dumpJobs',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DCore::QAspectManager::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DCore::QAspectManager::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def engine(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Calls Qt's 'QAspectEngine *Qt3DCore::QAspectManager::engine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#engine

    Returns
    -------

    Optional[Qt3DCore.QAspectEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAspectEngine *Qt3DCore::QAspectManager::engine() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager6engineEv',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  def scheduler(self) -> Optional[Qt3DCore.QScheduler]:
    """
    Calls Qt's 'QScheduler *Qt3DCore::QAspectManager::scheduler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#scheduler

    Returns
    -------

    Optional[Qt3DCore.QScheduler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScheduler *Qt3DCore::QAspectManager::scheduler() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager9schedulerEv',
    )
    return Qt3DCore.QScheduler._cuteAt(address)

  def isShuttingDown(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::QAspectManager::isShuttingDown() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#isShuttingDown
    """
    #  bool Qt3DCore::QAspectManager::isShuttingDown() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager14isShuttingDownEv',
    )

  def aspects(self) -> QList[Qt3DCore.QAbstractAspect]:
    """
    Calls Qt's 'const QList<QAbstractAspect *>
    &Qt3DCore::QAspectManager::aspects() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#aspects

    Returns
    -------

    QList[Qt3DCore.QAbstractAspect]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QAbstractAspect *> &Qt3DCore::QAspectManager::aspects()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager7aspectsEv',
    )
    return QList[Qt3DCore.QAbstractAspect]._cuteOwning(address)

  @overload(str)
  def aspect(self, name: str) -> Optional[Qt3DCore.QAbstractAspect]:
    """
    Calls Qt's 'QAbstractAspect *Qt3DCore::QAspectManager::aspect(const
    QString &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#aspect

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[Qt3DCore.QAbstractAspect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAspect *Qt3DCore::QAspectManager::aspect(const QString &name)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager6aspectERK7QString', name,
    )
    return Qt3DCore.QAbstractAspect._cuteAt(address)

  @overload(QMetaObject)
  @overload(NoneType)
  def aspect(
      self,
      metaType: Optional[QMetaObject],
  ) -> Optional[Qt3DCore.QAbstractAspect]:
    """
    Calls Qt's 'QAbstractAspect *Qt3DCore::QAspectManager::aspect(const
    QMetaObject *metaType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#aspect

    Parameters
    ----------

    metaType : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[Qt3DCore.QAbstractAspect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAspect *Qt3DCore::QAspectManager::aspect(const QMetaObject
    #      *metaType) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager6aspectEPK11QMetaObject',
        self._addressOf(metaType, 'QMetaObject'),
    )
    return Qt3DCore.QAbstractAspect._cuteAt(address)

  def jobManager(self) -> Optional[Qt3DCore.QAbstractAspectJobManager]:
    """
    Calls Qt's 'QAbstractAspectJobManager
    *Qt3DCore::QAspectManager::jobManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#jobManager

    Returns
    -------

    Optional[Qt3DCore.QAbstractAspectJobManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAspectJobManager *Qt3DCore::QAspectManager::jobManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager10jobManagerEv',
    )
    return Qt3DCore.QAbstractAspectJobManager._cuteAt(address)

  def changeArbiter(self) -> Optional[Qt3DCore.QChangeArbiter]:
    """
    Calls Qt's 'QChangeArbiter *Qt3DCore::QAspectManager::changeArbiter()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#changeArbiter

    Returns
    -------

    Optional[Qt3DCore.QChangeArbiter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QChangeArbiter *Qt3DCore::QAspectManager::changeArbiter() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager13changeArbiterEv',
    )
    return Qt3DCore.QChangeArbiter._cuteAt(address)

  def serviceLocator(self) -> Optional[Qt3DCore.QServiceLocator]:
    """
    Calls Qt's 'QServiceLocator *Qt3DCore::QAspectManager::serviceLocator()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#serviceLocator

    Returns
    -------

    Optional[Qt3DCore.QServiceLocator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QServiceLocator *Qt3DCore::QAspectManager::serviceLocator() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager14serviceLocatorEv',
    )
    return Qt3DCore.QServiceLocator._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def lookupNode(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QNode]:
    """
    Calls Qt's 'QNode *Qt3DCore::QAspectManager::lookupNode(QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#lookupNode

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNode *Qt3DCore::QAspectManager::lookupNode(QNodeId id) const
    ritual = 'ritual_ZNK8Qt3DCore14QAspectManager10lookupNodeENS_7QNodeIdE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8Qt3DCore14QAspectManager10lookupNodeENS_7QNodeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QNode._cuteAt(address)

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def lookupNodes(
      self,
      ids: QList[Qt3DCore.QNodeId],
  ) -> QList[Qt3DCore.QNode]:
    """
    Calls Qt's 'QList<QNode *> Qt3DCore::QAspectManager::lookupNodes(const
    QList<QNodeId> &ids) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#lookupNodes

    Parameters
    ----------

    ids : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[Qt3DCore.QNode]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QNode *> Qt3DCore::QAspectManager::lookupNodes(const
    #      QList<QNodeId> &ids) const
    ritual = (
        'ritual_ZNK8Qt3DCore14QAspectManager11lookupNodesERK5QListINS_7QNod'
        'eIdEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8Qt3DCore14QAspectManager11lookupNodesERK5QListINS'
          '_7QNodeIdEE')
    address = self.uglySide.call(ritual, self._valueOf(ids))
    return QList[Qt3DCore.QNode]._cuteOwning(address)

  def scene(self) -> Optional[Qt3DCore.QScene]:
    """
    Calls Qt's 'QScene *Qt3DCore::QAspectManager::scene() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#scene

    Returns
    -------

    Optional[Qt3DCore.QScene]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScene *Qt3DCore::QAspectManager::scene() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager5sceneEv',
    )
    return Qt3DCore.QScene._cuteAt(address)

  def jobsInLastFrame(self) -> int:
    """
    Calls Qt's 'int Qt3DCore::QAspectManager::jobsInLastFrame() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#jobsInLastFrame
    """
    #  int Qt3DCore::QAspectManager::jobsInLastFrame() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QAspectManager15jobsInLastFrameEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_engine.SET
  def _setM_engine(self, value: Qt3DCore.QAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DCore::QAspectManager::m_engine'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectEngine, NoneType)):
      raise TypeException(
          'm_engine', value, Qt3DCore.QAspectEngine, NoneType)
    #  writes the data member QAspectEngine *
    #      Qt3DCore::QAspectManager::m_engine
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager8m_engine',
        self._addressOf(value),
    )

  @m_aspects.SET
  def _setM_aspects(self, value: QList[Qt3DCore.QAbstractAspect]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QAbstractAspect *>
    Qt3DCore::QAspectManager::m_aspects'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QAbstractAspect](value)
    if not isinstance(value, QList[Qt3DCore.QAbstractAspect]):
      raise TypeException(
          'm_aspects', value, QList[Qt3DCore.QAbstractAspect])
    #  writes the data member QList<QAbstractAspect *>
    #      Qt3DCore::QAspectManager::m_aspects
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager9m_aspects',
        self._valueOf(value),
    )

  @m_root.SET
  def _setM_root(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DCore::QAspectManager::m_root'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_root', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member QEntity * Qt3DCore::QAspectManager::m_root
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager6m_root',
        self._addressOf(value),
    )

  @m_data.SET
  def _setM_data(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap Qt3DCore::QAspectManager::m_data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('m_data', value, QMap[str, QVariant])
    #  writes the data member QVariantMap Qt3DCore::QAspectManager::m_data
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager6m_data', self._valueOf(value),
    )

  @m_scheduler.SET
  def _setM_scheduler(self, value: Qt3DCore.QScheduler) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QScheduler *
    Qt3DCore::QAspectManager::m_scheduler'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QScheduler, NoneType)):
      raise TypeException(
          'm_scheduler', value, Qt3DCore.QScheduler, NoneType)
    #  writes the data member QScheduler *
    #      Qt3DCore::QAspectManager::m_scheduler
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager11m_scheduler',
        self._addressOf(value),
    )

  @m_jobManager.SET
  def _setM_jobManager(
      self,
      value: Qt3DCore.QAbstractAspectJobManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAbstractAspectJobManager *
    Qt3DCore::QAspectManager::m_jobManager'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAbstractAspectJobManager, NoneType)):
      raise TypeException(
          'm_jobManager', value, Qt3DCore.QAbstractAspectJobManager, NoneType)
    #  writes the data member QAbstractAspectJobManager *
    #      Qt3DCore::QAspectManager::m_jobManager
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager12m_jobManager',
        self._addressOf(value),
    )

  @m_changeArbiter.SET
  def _setM_changeArbiter(self, value: Qt3DCore.QChangeArbiter) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QChangeArbiter *
    Qt3DCore::QAspectManager::m_changeArbiter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QChangeArbiter, NoneType)):
      raise TypeException(
          'm_changeArbiter', value, Qt3DCore.QChangeArbiter, NoneType)
    #  writes the data member QChangeArbiter *
    #      Qt3DCore::QAspectManager::m_changeArbiter
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager15m_changeArbiter',
        self._addressOf(value),
    )

  @m_simulationLoopRunning.SET
  def _setM_simulationLoopRunning(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QAspectManager::m_simulationLoopRunning'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_simulationLoopRunning', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QAspectManager::m_simulationLoopRunning
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager23m_simulationLoopRunning',
        value,
    )

  @m_driveMode.SET
  def _setM_driveMode(self, value: Qt3DCore.QAspectEngine.RunMode) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine::RunMode
    Qt3DCore::QAspectManager::m_driveMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QAspectEngine.RunMode):
      raise TypeException(
          'm_driveMode', value, Qt3DCore.QAspectEngine.RunMode)
    #  writes the data member QAspectEngine::RunMode
    #      Qt3DCore::QAspectManager::m_driveMode
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager11m_driveMode', value.value,
    )

  @m_nodeTreeChanges.SET
  def _setM_nodeTreeChanges(
      self,
      value: QList[Qt3DCore.NodeTreeChange],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::NodeTreeChange>
    Qt3DCore::QAspectManager::m_nodeTreeChanges'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.NodeTreeChange](value)
    if not isinstance(value, QList[Qt3DCore.NodeTreeChange]):
      raise TypeException(
          'm_nodeTreeChanges', value, QList[Qt3DCore.NodeTreeChange])
    #  writes the data member QList<NodeTreeChange>
    #      Qt3DCore::QAspectManager::m_nodeTreeChanges
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager17m_nodeTreeChanges',
        self._valueOf(value),
    )

  @m_postConstructorInit.SET
  def _setM_postConstructorInit(
      self,
      value: Qt3DCore.NodePostConstructorInit,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::NodePostConstructorInit *
    Qt3DCore::QAspectManager::m_postConstructorInit'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.NodePostConstructorInit, NoneType)):
      raise TypeException(
          'm_postConstructorInit', value, Qt3DCore.NodePostConstructorInit, NoneType)
    #  writes the data member NodePostConstructorInit *
    #      Qt3DCore::QAspectManager::m_postConstructorInit
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager21m_postConstructorInit',
        self._addressOf(value),
    )

  @m_jobsInLastFrame.SET
  def _setM_jobsInLastFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QAspectManager::m_jobsInLastFrame'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_jobsInLastFrame', value, int)
    #  writes the data member int Qt3DCore::QAspectManager::m_jobsInLastFrame
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager17m_jobsInLastFrame', value,
    )

  @m_dumpJobs.SET
  def _setM_dumpJobs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DCore::QAspectManager::m_dumpJobs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dumpJobs', value, bool)
    #  writes the data member bool Qt3DCore::QAspectManager::m_dumpJobs
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QAspectManager10m_dumpJobs', value,
    )

  @overload(Qt3DCore.QAspectEngine.RunMode)
  def setRunMode(self, mode: Qt3DCore.QAspectEngine.RunMode) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAspectManager::setRunMode(QAspectEngine::RunMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#setRunMode

    Parameters
    ----------

    mode : Qt3DCore.QAspectEngine.RunMode
      Passed on as its number.
    """
    #  void Qt3DCore::QAspectManager::setRunMode(QAspectEngine::RunMode mode)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager10setRunModeENS_13QAspectEngine7'
        'RunModeE',
        mode.value,
    )

  @overload(WAIT['Qt3DCore.QEntity'], QList[WAIT['Qt3DCore.QNode']])
  @overload(NoneType, QList[WAIT['Qt3DCore.QNode']])
  def setRootEntity(
      self,
      root: Optional[Qt3DCore.QEntity],
      nodes: QList[Qt3DCore.QNode],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAspectManager::setRootEntity(Qt3DCore::QEntity *root, const
    QList<QNode *> &nodes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#setRootEntity

    Parameters
    ----------

    root : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    nodes : QList[Qt3DCore.QNode]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DCore::QAspectManager::setRootEntity(Qt3DCore::QEntity *root,
    #      const QList<QNode *> &nodes)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager13setRootEntityEPNS_7QEntityERK5'
        'QListIPNS_5QNodeEE',
        self._addressOf(root), self._valueOf(nodes),
    )

  @overload(WAIT['Qt3DCore.NodePostConstructorInit'])
  @overload(NoneType)
  def setPostConstructorInit(
      self,
      postConstructorInit: Optional[Qt3DCore.NodePostConstructorInit],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAspectManager::setPostConstructorInit(NodePostConstructorInit
    *postConstructorInit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html

    Parameters
    ----------

    postConstructorInit : Optional[Qt3DCore.NodePostConstructorInit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectManager::setPostConstructorInit(
    #      NodePostConstructorInit *postConstructorInit)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager22setPostConstructorInitEPNS_23N'
        'odePostConstructorInitE',
        self._addressOf(postConstructorInit),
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
  @overload(WAIT['Qt3DCore.QAspectEngine'])
  @overload(NoneType)
  def __init__(
      self,
      parent: Optional[Qt3DCore.QAspectEngine] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QAspectManager::QAspectManager(QAspectEngine *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#QAspectManager

    Parameters
    ----------

    parent : Optional[Qt3DCore.QAspectEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::QAspectManager::QAspectManager(QAspectEngine *parent)
    self._noteCreation(QAspectManager, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore14QAspectManagerC1EPNS_13QAspectEngineE',
        self._addressOf(parent)))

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

  def enterSimulationLoop(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::enterSimulationLoop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#enterSimulationLoop
    """
    #  void Qt3DCore::QAspectManager::enterSimulationLoop()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager19enterSimulationLoopEv',
    )

  def exitSimulationLoop(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::exitSimulationLoop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#exitSimulationLoop
    """
    #  void Qt3DCore::QAspectManager::exitSimulationLoop()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager18exitSimulationLoopEv',
    )

  def initialize(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#initialize
    """
    #  void Qt3DCore::QAspectManager::initialize()
    self.uglySide.call('ritual_ZN8Qt3DCore14QAspectManager10initializeEv')

  def shutdown(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::shutdown()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#shutdown
    """
    #  void Qt3DCore::QAspectManager::shutdown()
    self.uglySide.call('ritual_ZN8Qt3DCore14QAspectManager8shutdownEv')

  def processFrame(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::processFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#processFrame
    """
    #  void Qt3DCore::QAspectManager::processFrame()
    self.uglySide.call('ritual_ZN8Qt3DCore14QAspectManager12processFrameEv')

  @overload(QList[WAIT['Qt3DCore.QNode']])
  def addNodes(self, nodes: QList[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::addNodes(const QList<QNode *>
    &nodes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#addNodes

    Parameters
    ----------

    nodes : QList[Qt3DCore.QNode]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DCore::QAspectManager::addNodes(const QList<QNode *> &nodes)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager8addNodesERK5QListIPNS_5QNodeEE',
        self._valueOf(nodes),
    )

  @overload(QList[WAIT['Qt3DCore.QNode']])
  def removeNodes(self, nodes: QList[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::removeNodes(const QList<QNode
    *> &nodes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#removeNodes

    Parameters
    ----------

    nodes : QList[Qt3DCore.QNode]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DCore::QAspectManager::removeNodes(const QList<QNode *>
    #      &nodes)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager11removeNodesERK5QListIPNS_5QNod'
        'eEE',
        self._valueOf(nodes),
    )

  @overload(WAIT['Qt3DCore.QAbstractAspect'])
  @overload(NoneType)
  def registerAspect(
      self,
      aspect: Optional[Qt3DCore.QAbstractAspect],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAspectManager::registerAspect(Qt3DCore::QAbstractAspect
    *aspect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#registerAspect

    Parameters
    ----------

    aspect : Optional[Qt3DCore.QAbstractAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      Qt3DCore::QAspectManager::registerAspect(Qt3DCore::QAbstractAspect
    #      *aspect)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager14registerAspectEPNS_15QAbstract'
        'AspectE',
        self._addressOf(aspect),
    )

  @overload(WAIT['Qt3DCore.QAbstractAspect'])
  @overload(NoneType)
  def unregisterAspect(
      self,
      aspect: Optional[Qt3DCore.QAbstractAspect],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAspectManager::unregisterAspect(Qt3DCore::QAbstractAspect
    *aspect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#unregisterAspect

    Parameters
    ----------

    aspect : Optional[Qt3DCore.QAbstractAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectManager::unregisterAspect(Qt3DCore::
    #      QAbstractAspect *aspect)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager16unregisterAspectEPNS_15QAbstra'
        'ctAspectE',
        self._addressOf(aspect),
    )

  def dumpJobsOnNextFrame(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::dumpJobsOnNextFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#dumpJobsOnNextFrame
    """
    #  void Qt3DCore::QAspectManager::dumpJobsOnNextFrame()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager19dumpJobsOnNextFrameEv',
    )

  def requestNextFrame(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectManager::requestNextFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectmanager.html#requestNextFrame
    """
    #  void Qt3DCore::QAspectManager::requestNextFrame()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QAspectManager16requestNextFrameEv',
    )
