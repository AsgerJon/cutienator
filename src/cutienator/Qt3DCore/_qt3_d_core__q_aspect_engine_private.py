"""
Qt3DCore::QAspectEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qaspectengine_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::QAspectEnginePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAspectEnginePrivate(QObjectPrivate, Qt3DCore.QAbstractFrontEndNodeManager):
  """
  The cute side of Qt's Qt3DCore::QAspectEnginePrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QAspectEnginePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DCore::QAspectEnginePrivate is built on Qt's QObjectPrivate, and has
  everything that class has. It is built on the cute
  'Qt3DCore::QAbstractFrontEndNodeManager' as well, as Qt's
  Qt3DCore::QAspectEnginePrivate is built on Qt's
  Qt3DCore::QAbstractFrontEndNodeManager too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAspectEnginePrivate that has a ritual and
  that Python can call so far, 12 names in all: 'q_func', 'initialize',
  'shutdown', 'exitSimulationLoop', 'initNodeTree', 'initNode', 'initEntity',
  'addNode', 'removeNode', 'lookupNode', 'lookupNodes', 'get'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QAspectEnginePrivate that Python can read are attributes, 7 in
  all: 'm_factory', 'm_aspectManager', 'm_scene', 'm_root', 'm_aspects',
  'm_initialized', 'm_runMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QAspectEnginePrivate::~QAspectEnginePrivate()': the
    destructor: Python never removes a C++ Qt3DCore::QAspectEnginePrivate.
  - Qt's 'const QAspectEngine *Qt3DCore::QAspectEnginePrivate::q_func()
    const': takes in Python what 'QAspectEngine
    *Qt3DCore::QAspectEnginePrivate::q_func()' takes.
  - Qt's 'writes the data member QSharedPointer<QEntity>
    Qt3DCore::QAspectEnginePrivate::m_root': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DCore::QAspectEnginePrivate is created at the first use, not
    by 'Qt3DCore::QAspectEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QAspectEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QAspectEngine'])
  @overload(NoneType)
  def get(
      engine: Optional[Qt3DCore.QAspectEngine],
  ) -> Optional[QAspectEnginePrivate]:
    """
    Calls Qt's 'QAspectEnginePrivate
    *Qt3DCore::QAspectEnginePrivate::get(QAspectEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#get

    Parameters
    ----------

    engine : Optional[Qt3DCore.QAspectEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAspectEnginePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAspectEnginePrivate
    #      *Qt3DCore::QAspectEnginePrivate::get(QAspectEngine *engine)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate3getEPNS_13QAspectEngineE',
        CuteMixin._addressOf(engine),
    )
    return QAspectEnginePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAspectEnginePrivate'

  #  Qt's Qt3DCore::QAspectEnginePrivate is built on more than one class. The
  #  part of a C++ Qt3DCore::QAspectEnginePrivate that belongs to a class
  #  after the first begins somewhere inside the object, and the ritual named
  #  for that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'Qt3DCore::QAbstractFrontEndNodeManager':
          'ritual_cast_Qt3DCore_QAspectEnginePrivate_Qt3DCore_QAbstractFrontEndNodeManager',
  }

  #  A C++ Qt3DCore::QAspectEnginePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAspectEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QAspectEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_factory = Field()
  m_aspectManager = Field()
  m_scene = Field()
  m_root = Field()
  m_aspects = Field()
  m_initialized = Field()
  m_runMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_factory.GET
  def _getM_factory(self) -> Qt3DCore.QAspectFactory:
    """
    Reads Qt's data member 'Qt3DCore::QAspectFactory
    Qt3DCore::QAspectEnginePrivate::m_factory' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QAspectEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QAspectFactory
    #      Qt3DCore::QAspectEnginePrivate::m_factory
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore20QAspectEnginePrivate9m_factory',
    )
    return Qt3DCore.QAspectFactory._cuteInside(address, self)

  @m_aspectManager.GET
  def _getM_aspectManager(self) -> Optional[Qt3DCore.QAspectManager]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectManager *
    Qt3DCore::QAspectEnginePrivate::m_aspectManager'.
    """
    #  reads the data member QAspectManager *
    #      Qt3DCore::QAspectEnginePrivate::m_aspectManager
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore20QAspectEnginePrivate15m_aspectManager',
    )
    return Qt3DCore.QAspectManager._cuteAt(address)

  @m_scene.GET
  def _getM_scene(self) -> Optional[Qt3DCore.QScene]:
    """
    Reads Qt's data member 'Qt3DCore::QScene *
    Qt3DCore::QAspectEnginePrivate::m_scene'.
    """
    #  reads the data member QScene * Qt3DCore::QAspectEnginePrivate::m_scene
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore20QAspectEnginePrivate7m_scene',
    )
    return Qt3DCore.QScene._cuteAt(address)

  @m_root.GET
  def _getM_root(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'QSharedPointer<Qt3DCore::QEntity>
    Qt3DCore::QAspectEnginePrivate::m_root'.
    """
    #  reads the data member QSharedPointer<QEntity>
    #      Qt3DCore::QAspectEnginePrivate::m_root
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore20QAspectEnginePrivate6m_root',
    )
    return Qt3DCore.QEntity._cuteShared(
        address,
        'Qt3DCore',
        'Qt3DCore_QAspectEnginePrivate__qsp_Qt3DCore_QEntity')

  @m_aspects.GET
  def _getM_aspects(self) -> QList[Qt3DCore.QAbstractAspect]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QAbstractAspect *>
    Qt3DCore::QAspectEnginePrivate::m_aspects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QAspectEnginePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QAbstractAspect *>
    #      Qt3DCore::QAspectEnginePrivate::m_aspects
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore20QAspectEnginePrivate9m_aspects',
    )
    return QList[Qt3DCore.QAbstractAspect]._cuteInside(address, self)

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QAspectEnginePrivate::m_initialized'.
    """
    #  reads the data member bool
    #      Qt3DCore::QAspectEnginePrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QAspectEnginePrivate13m_initialized',
    )

  @m_runMode.GET
  def _getM_runMode(self) -> Qt3DCore.QAspectEngine.RunMode:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine::RunMode
    Qt3DCore::QAspectEnginePrivate::m_runMode'.
    """
    #  reads the data member QAspectEngine::RunMode
    #      Qt3DCore::QAspectEnginePrivate::m_runMode
    return Qt3DCore.QAspectEngine.RunMode(self.uglySide.call(
        'ritual_get_8Qt3DCore20QAspectEnginePrivate9m_runMode',
    ))

  @overload(WAIT['Qt3DCore.QNodeId'])
  def lookupNode(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QNode]:
    """
    Calls Qt's 'QNode *Qt3DCore::QAspectEnginePrivate::lookupNode(QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#lookupNode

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
    #  QNode *Qt3DCore::QAspectEnginePrivate::lookupNode(QNodeId id) const
    ritual = (
        'ritual_ZNK8Qt3DCore20QAspectEnginePrivate10lookupNodeENS_7QNodeIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK8Qt3DCore20QAspectEnginePrivate10lookupNodeENS_7QN'
          'odeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QNode._cuteAt(address)

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def lookupNodes(
      self,
      ids: QList[Qt3DCore.QNodeId],
  ) -> QList[Qt3DCore.QNode]:
    """
    Calls Qt's 'QList<QNode *>
    Qt3DCore::QAspectEnginePrivate::lookupNodes(const QList<QNodeId> &ids)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#lookupNodes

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
    #  QList<QNode *> Qt3DCore::QAspectEnginePrivate::lookupNodes(const
    #      QList<QNodeId> &ids) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore20QAspectEnginePrivate11lookupNodesERK5QListINS'
        '_7QNodeIdEE',
        self._valueOf(ids),
    )
    return QList[Qt3DCore.QNode]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_factory.SET
  def _setM_factory(self, value: Qt3DCore.QAspectFactory) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectFactory
    Qt3DCore::QAspectEnginePrivate::m_factory'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QAspectFactory):
      raise TypeException('m_factory', value, Qt3DCore.QAspectFactory)
    #  writes the data member QAspectFactory
    #      Qt3DCore::QAspectEnginePrivate::m_factory
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QAspectEnginePrivate9m_factory',
        self._valueOf(value),
    )

  @m_aspectManager.SET
  def _setM_aspectManager(self, value: Qt3DCore.QAspectManager) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectManager *
    Qt3DCore::QAspectEnginePrivate::m_aspectManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectManager, NoneType)):
      raise TypeException(
          'm_aspectManager', value, Qt3DCore.QAspectManager, NoneType)
    #  writes the data member QAspectManager *
    #      Qt3DCore::QAspectEnginePrivate::m_aspectManager
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QAspectEnginePrivate15m_aspectManager',
        self._addressOf(value),
    )

  @m_scene.SET
  def _setM_scene(self, value: Qt3DCore.QScene) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QScene *
    Qt3DCore::QAspectEnginePrivate::m_scene'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QScene, NoneType)):
      raise TypeException('m_scene', value, Qt3DCore.QScene, NoneType)
    #  writes the data member QScene *
    #      Qt3DCore::QAspectEnginePrivate::m_scene
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QAspectEnginePrivate7m_scene',
        self._addressOf(value),
    )

  @m_aspects.SET
  def _setM_aspects(self, value: QList[Qt3DCore.QAbstractAspect]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QAbstractAspect *>
    Qt3DCore::QAspectEnginePrivate::m_aspects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QAbstractAspect](value)
    if not isinstance(value, QList[Qt3DCore.QAbstractAspect]):
      raise TypeException(
          'm_aspects', value, QList[Qt3DCore.QAbstractAspect])
    #  writes the data member QList<QAbstractAspect *>
    #      Qt3DCore::QAspectEnginePrivate::m_aspects
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QAspectEnginePrivate9m_aspects',
        self._valueOf(value),
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QAspectEnginePrivate::m_initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QAspectEnginePrivate::m_initialized
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QAspectEnginePrivate13m_initialized', value,
    )

  @m_runMode.SET
  def _setM_runMode(self, value: Qt3DCore.QAspectEngine.RunMode) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine::RunMode
    Qt3DCore::QAspectEnginePrivate::m_runMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QAspectEngine.RunMode):
      raise TypeException('m_runMode', value, Qt3DCore.QAspectEngine.RunMode)
    #  writes the data member QAspectEngine::RunMode
    #      Qt3DCore::QAspectEnginePrivate::m_runMode
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QAspectEnginePrivate9m_runMode', value.value,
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
    'Qt3DCore::QAspectEnginePrivate::QAspectEnginePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html
    """
    #  Qt3DCore::QAspectEnginePrivate::QAspectEnginePrivate()
    self._noteCreation(QAspectEnginePrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore20QAspectEnginePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Calls Qt's 'QAspectEngine *Qt3DCore::QAspectEnginePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QAspectEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAspectEngine *Qt3DCore::QAspectEnginePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate6q_funcEv',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  def initialize(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEnginePrivate::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#initialize
    """
    #  void Qt3DCore::QAspectEnginePrivate::initialize()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate10initializeEv',
    )

  def shutdown(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEnginePrivate::shutdown()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#shutdown
    """
    #  void Qt3DCore::QAspectEnginePrivate::shutdown()
    self.uglySide.call('ritual_ZN8Qt3DCore20QAspectEnginePrivate8shutdownEv')

  def exitSimulationLoop(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEnginePrivate::exitSimulationLoop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html
    """
    #  void Qt3DCore::QAspectEnginePrivate::exitSimulationLoop()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate18exitSimulationLoopEv',
    )

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def initNodeTree(self, node: Optional[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEnginePrivate::initNodeTree(QNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#initNodeTree

    Parameters
    ----------

    node : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectEnginePrivate::initNodeTree(QNode *node)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate12initNodeTreeEPNS_5QNodeE',
        self._addressOf(node),
    )

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def initNode(self, node: Optional[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEnginePrivate::initNode(QNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#initNode

    Parameters
    ----------

    node : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectEnginePrivate::initNode(QNode *node)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate8initNodeEPNS_5QNodeE',
        self._addressOf(node),
    )

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def initEntity(self, entity: Optional[Qt3DCore.QEntity]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEnginePrivate::initEntity(QEntity
    *entity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#initEntity

    Parameters
    ----------

    entity : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectEnginePrivate::initEntity(QEntity *entity)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate10initEntityEPNS_7QEntityE',
        self._addressOf(entity),
    )

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def addNode(self, node: Optional[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEnginePrivate::addNode(QNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#addNode

    Parameters
    ----------

    node : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectEnginePrivate::addNode(QNode *node)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate7addNodeEPNS_5QNodeE',
        self._addressOf(node),
    )

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def removeNode(self, node: Optional[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEnginePrivate::removeNode(QNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengineprivate.html#removeNode

    Parameters
    ----------

    node : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QAspectEnginePrivate::removeNode(QNode *node)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore20QAspectEnginePrivate10removeNodeEPNS_5QNodeE',
        self._addressOf(node),
    )
