"""
Qt3DCore::QChangeArbiter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qchangearbiter_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::QChangeArbiter to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QChangeArbiter(QObject):
  """
  The cute side of Qt's Qt3DCore::QChangeArbiter: a plain Python object
  standing in front of one C++ Qt3DCore::QChangeArbiter.

  It is built on the cute 'QObject', as Qt's Qt3DCore::QChangeArbiter is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QChangeArbiter that has a ritual and that
  Python can call so far, 10 names in all: 'metaObject', 'tr',
  'addDirtyFrontEndNode', 'addDirtyEntityComponentNodes',
  'removeDirtyFrontEndNode', 'takeDirtyFrontEndNodes',
  'takeDirtyEntityComponentNodes', 'setScene', 'scene', 'receivedChange'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QChangeArbiter that Python can read are attributes, 3 in all:
  'm_scene', 'm_dirtyFrontEndNodes', 'm_dirtyEntityComponentNodeChanges'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::QChangeArbiter::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int Qt3DCore::QChangeArbiter::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DCore::QChangeArbiter::~QChangeArbiter()': the destructor:
    Python never removes a C++ Qt3DCore::QChangeArbiter.

  What has no ritual
  ------------------

  2 of the 16 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::QChangeArbiter is created at the first use, not by
    'Qt3DCore::QChangeArbiter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QChangeArbiter.
  - Qt tells when it has removed the C++ Qt3DCore::QChangeArbiter. Every call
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
    Calls Qt's 'QString Qt3DCore::QChangeArbiter::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html#tr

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
    #  QString Qt3DCore::QChangeArbiter::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore14QChangeArbiter2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QChangeArbiter'
  #  The signals Qt declares in Qt3DCore::QChangeArbiter, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('receivedChange',)

  #  A C++ Qt3DCore::QChangeArbiter Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QChangeArbiter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QChangeArbiter, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_scene = Field()
  m_dirtyFrontEndNodes = Field()
  m_dirtyEntityComponentNodeChanges = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scene.GET
  def _getM_scene(self) -> Optional[Qt3DCore.QScene]:
    """
    Reads Qt's data member 'Qt3DCore::QScene *
    Qt3DCore::QChangeArbiter::m_scene'.
    """
    #  reads the data member QScene * Qt3DCore::QChangeArbiter::m_scene
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QChangeArbiter7m_scene',
    )
    return Qt3DCore.QScene._cuteAt(address)

  @m_dirtyFrontEndNodes.GET
  def _getM_dirtyFrontEndNodes(self) -> QList[Qt3DCore.QNode]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNode *>
    Qt3DCore::QChangeArbiter::m_dirtyFrontEndNodes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::QChangeArbiter. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QNode *>
    #      Qt3DCore::QChangeArbiter::m_dirtyFrontEndNodes
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QChangeArbiter20m_dirtyFrontEndNodes',
    )
    return QList[Qt3DCore.QNode]._cuteInside(address, self)

  @m_dirtyEntityComponentNodeChanges.GET
  def _getM_dirtyEntityComponentNodeChanges(
      self,
  ) -> QList[Qt3DCore.ComponentRelationshipChange]:
    """
    Reads Qt's data member 'QList<Qt3DCore::ComponentRelationshipChange>
    Qt3DCore::QChangeArbiter::m_dirtyEntityComponentNodeChanges' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DCore::QChangeArbiter. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<ComponentRelationshipChange>
    #      Qt3DCore::QChangeArbiter::m_dirtyEntityComponentNodeChanges
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14QChangeArbiter33m_dirtyEntityComponentNodeCh'
        'anges',
    )
    return QList[Qt3DCore.ComponentRelationshipChange]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DCore::QChangeArbiter::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DCore::QChangeArbiter::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QChangeArbiter10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def scene(self) -> Optional[Qt3DCore.QScene]:
    """
    Calls Qt's 'QScene *Qt3DCore::QChangeArbiter::scene() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html#scene

    Returns
    -------

    Optional[Qt3DCore.QScene]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScene *Qt3DCore::QChangeArbiter::scene() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore14QChangeArbiter5sceneEv',
    )
    return Qt3DCore.QScene._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scene.SET
  def _setM_scene(self, value: Qt3DCore.QScene) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QScene *
    Qt3DCore::QChangeArbiter::m_scene'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QScene, NoneType)):
      raise TypeException('m_scene', value, Qt3DCore.QScene, NoneType)
    #  writes the data member QScene * Qt3DCore::QChangeArbiter::m_scene
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QChangeArbiter7m_scene',
        self._addressOf(value),
    )

  @m_dirtyFrontEndNodes.SET
  def _setM_dirtyFrontEndNodes(self, value: QList[Qt3DCore.QNode]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNode *>
    Qt3DCore::QChangeArbiter::m_dirtyFrontEndNodes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNode](value)
    if not isinstance(value, QList[Qt3DCore.QNode]):
      raise TypeException(
          'm_dirtyFrontEndNodes', value, QList[Qt3DCore.QNode])
    #  writes the data member QList<QNode *>
    #      Qt3DCore::QChangeArbiter::m_dirtyFrontEndNodes
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QChangeArbiter20m_dirtyFrontEndNodes',
        self._valueOf(value),
    )

  @m_dirtyEntityComponentNodeChanges.SET
  def _setM_dirtyEntityComponentNodeChanges(
      self,
      value: QList[Qt3DCore.ComponentRelationshipChange],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::ComponentRelationshipChange>
    Qt3DCore::QChangeArbiter::m_dirtyEntityComponentNodeChanges'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.ComponentRelationshipChange](value)
    if not isinstance(value, QList[Qt3DCore.ComponentRelationshipChange]):
      raise TypeException(
          'm_dirtyEntityComponentNodeChanges', value, QList[Qt3DCore.ComponentRelationshipChange])
    #  writes the data member QList<ComponentRelationshipChange>
    #      Qt3DCore::QChangeArbiter::m_dirtyEntityComponentNodeChanges
    self.uglySide.call(
        'ritual_set_8Qt3DCore14QChangeArbiter33m_dirtyEntityComponentNodeCh'
        'anges',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DCore.QScene'])
  @overload(NoneType)
  def setScene(self, scene: Optional[Qt3DCore.QScene]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QChangeArbiter::setScene(Qt3DCore::QScene
    *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html#setScene

    Parameters
    ----------

    scene : Optional[Qt3DCore.QScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QChangeArbiter::setScene(Qt3DCore::QScene *scene)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QChangeArbiter8setSceneEPNS_6QSceneE',
        self._addressOf(scene),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QChangeArbiter::QChangeArbiter(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html#QChangeArbiter

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::QChangeArbiter::QChangeArbiter(QObject *parent)
    self._noteCreation(QChangeArbiter, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore14QChangeArbiterC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def addDirtyFrontEndNode(self, node: Optional[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QChangeArbiter::addDirtyFrontEndNode(QNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html#addDirtyFrontEndNode

    Parameters
    ----------

    node : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QChangeArbiter::addDirtyFrontEndNode(QNode *node)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QChangeArbiter20addDirtyFrontEndNodeEPNS_5QNod'
        'eE',
        self._addressOf(node),
    )

  @overload(
      WAIT['Qt3DCore.QEntity'], WAIT['Qt3DCore.QComponent'],
      Qt3DCore.ComponentRelationshipChange.RelationShip,
  )
  @overload(
      WAIT['Qt3DCore.QEntity'], NoneType,
      Qt3DCore.ComponentRelationshipChange.RelationShip,
  )
  @overload(
      NoneType, WAIT['Qt3DCore.QComponent'],
      Qt3DCore.ComponentRelationshipChange.RelationShip,
  )
  @overload(
      NoneType, NoneType, Qt3DCore.ComponentRelationshipChange.RelationShip,
  )
  def addDirtyEntityComponentNodes(
      self,
      entity: Optional[Qt3DCore.QEntity],
      component: Optional[Qt3DCore.QComponent],
      change: Qt3DCore.ComponentRelationshipChange.RelationShip,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QChangeArbiter::addDirtyEntityComponentNodes(QEntity *entity,
    QComponent *component, ComponentRelationshipChange::RelationShip
    change)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html

    Parameters
    ----------

    entity : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    component : Optional[Qt3DCore.QComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : Qt3DCore.ComponentRelationshipChange.RelationShip
      Passed on as its number.
    """
    #  void Qt3DCore::QChangeArbiter::addDirtyEntityComponentNodes(QEntity
    #      *entity, QComponent *component,
    #      ComponentRelationshipChange::RelationShip change)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QChangeArbiter28addDirtyEntityComponentNodesEP'
        'NS_7QEntityEPNS_10QComponentENS_27ComponentRelationshipChange12Rel'
        'ationShipE',
        self._addressOf(entity), self._addressOf(component), change.value,
    )

  @overload(WAIT['Qt3DCore.QNode'])
  @overload(NoneType)
  def removeDirtyFrontEndNode(self, node: Optional[Qt3DCore.QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QChangeArbiter::removeDirtyFrontEndNode(QNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html

    Parameters
    ----------

    node : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QChangeArbiter::removeDirtyFrontEndNode(QNode *node)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QChangeArbiter23removeDirtyFrontEndNodeEPNS_5Q'
        'NodeE',
        self._addressOf(node),
    )

  def takeDirtyFrontEndNodes(self) -> QList[Qt3DCore.QNode]:
    """
    Calls Qt's 'QList<QNode *>
    Qt3DCore::QChangeArbiter::takeDirtyFrontEndNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html

    Returns
    -------

    QList[Qt3DCore.QNode]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QNode *> Qt3DCore::QChangeArbiter::takeDirtyFrontEndNodes()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore14QChangeArbiter22takeDirtyFrontEndNodesEv',
    )
    return QList[Qt3DCore.QNode]._cuteOwning(address)

  def takeDirtyEntityComponentNodes(
      self,
  ) -> QList[Qt3DCore.ComponentRelationshipChange]:
    """
    Calls Qt's 'QList<ComponentRelationshipChange>
    Qt3DCore::QChangeArbiter::takeDirtyEntityComponentNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html

    Returns
    -------

    QList[Qt3DCore.ComponentRelationshipChange]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<ComponentRelationshipChange>
    #      Qt3DCore::QChangeArbiter::takeDirtyEntityComponentNodes()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore14QChangeArbiter29takeDirtyEntityComponentNodesE'
        'v',
    )
    return QList[Qt3DCore.ComponentRelationshipChange]._cuteOwning(address)

  def receivedChange(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QChangeArbiter::receivedChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qchangearbiter.html#receivedChange
    """
    #  void Qt3DCore::QChangeArbiter::receivedChange()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore14QChangeArbiter14receivedChangeEv',
    )
