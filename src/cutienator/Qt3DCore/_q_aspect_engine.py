"""
Qt3DCore::QAspectEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qaspectengine.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', 'rootEntity', written by hand on 2026-12-22, and
#  'setRootEntity', '_letRootsGo', written by hand on 2026-12-22, and
#  '_shareAlone', written by hand on 2026-12-22, and 'unregisterAspect',
#  '_beforeLosing', written by hand on 2026-12-24, and 'processFrame',
#  written by hand on 2026-12-24, and 'aspects', 'aspect', '_refuseHad',
#  'registerAspect', written by hand on 2026-12-24, and 'setRootEntity',
#  written by hand on 2026-12-24, and '__init__', '_learnAspects', written by
#  hand on 2026-12-26 (the ledger's P358), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from .. import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional

  from ..QtCore import QMetaObject, QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAspectEngine(QObject):
  """
  The cute side of Qt's Qt3DCore::QAspectEngine: a plain Python object
  standing in front of one C++ Qt3DCore::QAspectEngine.

  It is built on the cute 'QObject', as Qt's Qt3DCore::QAspectEngine is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAspectEngine that has a ritual and that
  Python can call so far, 14 names in all: 'metaObject', 'tr',
  'setRootEntity', 'rootEntity', 'setRunMode', 'runMode', 'registerAspect',
  'unregisterAspect', 'aspects', 'aspect', 'executeCommand', 'processFrame',
  'lookupNode', 'lookupNodes'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::QAspectEngine::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Qt3DCore::QAspectEngine::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DCore::QAspectEngine::~QAspectEngine()': the destructor: Python
    never removes a C++ Qt3DCore::QAspectEngine.

  What has no ritual
  ------------------

  4 of the 24 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ Qt3DCore::QAspectEngine is created by
    'Qt3DCore::QAspectEngine(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ Qt3DCore::QAspectEngine.
  - Qt tells when it has removed the C++ Qt3DCore::QAspectEngine. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.

  Written by hand on 2026-12-22 (the ledger's P215): the root entity outlives
  the engine where the program still holds it. As the engine goes, the entity
  leaves its scene and is the program's again, to hand to another engine. In
  C++ the program lets go of every QEntityPtr first, and ends where it does
  not. An engine Qt made, as that of a QQmlAspectEngine, goes with nobody
  asked, and takes its root entity with it.
  """

  #  The enums Qt writes inside Qt3DCore::QAspectEngine, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class RunMode(CuteNum):
    """
    The enum 'Qt3DCore::QAspectEngine::RunMode' of Qt, with the 2 names Qt
    gives in it.
    """

    Manual = Kee[int](0)
    Automatic = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _letRootsGo(address: int) -> None:
    """
    The engine at an address has gone, and its root entities are out of its
    scene. Each cute object it held is held by the program alone again, and
    goes where the program names it no more. Written by hand on 2026-12-22
    (the ledger's P215).
    """
    for ugly in [*QAspectEngine.__roots_given__.pop(address, ())]:
      if not ugly.isGone() and not ugly.hasParent():
        ugly._endKeeping()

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
    Calls Qt's 'QString Qt3DCore::QAspectEngine::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#tr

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
    #  QString Qt3DCore::QAspectEngine::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore13QAspectEngine2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAspectEngine'

  #  A C++ Qt3DCore::QAspectEngine Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAspectEngine'

  #  Fallback Variables

  #  Private Variables
  #  The Uglies of the root entities given to each engine that is there, by
  #  the address of the engine; see '_letRootsGo'.
  __roots_given__: Dict[int, Any] = dict()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DCore::QAspectEngine::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DCore::QAspectEngine::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore13QAspectEngine10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def rootEntity(self) -> Optional[Qt3DCore.QEntity]:
    """
    Calls Qt's 'QEntityPtr Qt3DCore::QAspectEngine::rootEntity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#rootEntity

    Returns
    -------

    Optional[Qt3DCore.QEntity]
      The cute object the QSharedPointer<Qt3DCore::QEntity> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none. The root entity of an
      engine Qt made, as that of a QQmlAspectEngine, goes with the engine,
      and no copy is held.
    """
    #  QEntityPtr Qt3DCore::QAspectEngine::rootEntity() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore13QAspectEngine10rootEntityEv',
    )
    tag = 'Qt3DCore_QAspectEngine__qsp_Qt3DCore_QEntity'
    if self.uglySide.isOurs():
      return Qt3DCore.QEntity._cuteShared(address, 'Qt3DCore', tag)
    root = Rituals.callFrom('Qt3DCore', 'ritual_get_%s' % tag, address)
    Rituals.callFrom('Qt3DCore', 'ritual_drop_%s' % tag, address)
    return Qt3DCore.QEntity._cuteAt(root)

  def runMode(self) -> RunMode:
    """
    Calls Qt's 'RunMode Qt3DCore::QAspectEngine::runMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#runMode

    Returns
    -------

    RunMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RunMode(number)' gives.
    """
    #  RunMode Qt3DCore::QAspectEngine::runMode() const
    return QAspectEngine.RunMode(self.uglySide.call(
        'ritual_ZNK8Qt3DCore13QAspectEngine7runModeEv',
    ))

  def aspects(self) -> QList[Qt3DCore.QAbstractAspect]:
    """
    Calls Qt's 'QList<QAbstractAspect *> Qt3DCore::QAspectEngine::aspects()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#aspects

    Returns
    -------

    QList[Qt3DCore.QAbstractAspect]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstractAspect *> Qt3DCore::QAspectEngine::aspects() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore13QAspectEngine7aspectsEv',
    )
    given = QList[Qt3DCore.QAbstractAspect]._cuteOwning(address)
    for aspect in given:
      self._keptByQt(aspect, 'its QAspectEngine', handed=True)
    return given

  @overload(str)
  def aspect(self, name: str) -> Optional[Qt3DCore.QAbstractAspect]:
    """
    Calls Qt's 'QAbstractAspect *Qt3DCore::QAspectEngine::aspect(const
    QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#aspect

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
    #  QAbstractAspect *Qt3DCore::QAspectEngine::aspect(const QString &name)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore13QAspectEngine6aspectERK7QString', name,
    )
    return self._keptByQt(
        Qt3DCore.QAbstractAspect._cuteAt(address), 'its QAspectEngine', True)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def lookupNode(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QNode]:
    """
    Calls Qt's 'QNode *Qt3DCore::QAspectEngine::lookupNode(QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#lookupNode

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
    #  QNode *Qt3DCore::QAspectEngine::lookupNode(QNodeId id) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore13QAspectEngine10lookupNodeENS_7QNodeIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QNode._cuteAt(address)

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def lookupNodes(
      self,
      ids: QList[Qt3DCore.QNodeId],
  ) -> QList[Qt3DCore.QNode]:
    """
    Calls Qt's 'QList<QNode *> Qt3DCore::QAspectEngine::lookupNodes(const
    QList<QNodeId> &ids) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#lookupNodes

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
    #  QList<QNode *> Qt3DCore::QAspectEngine::lookupNodes(const
    #      QList<QNodeId> &ids) const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore13QAspectEngine11lookupNodesERK5QListINS_7QNode'
        'IdEE',
        self._valueOf(ids),
    )
    return QList[Qt3DCore.QNode]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def setRootEntity(self, root: Optional[Qt3DCore.QEntity]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEngine::setRootEntity(QEntityPtr
    root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#setRootEntity

    Parameters
    ----------

    root : Optional[Qt3DCore.QEntity]
      Passed on as a QSharedPointer<Qt3DCore::QEntity> Qt shares the object
      by: the one the object holds, or, for an object Python owned alone, a
      first one, which takes the object over. None is passed on as no object.
      The engine holds the cute object too, from here on until it goes. An
      engine Qt made holds the one shared pointer there is; see
      '_shareAlone'.

    Raises
    ------

    TypeError
      Another engine or a parent has the entity.

    RuntimeError
      The engine draws, and cannot: see 'QRenderAspect._beforeScene'. Or a
      QRenderAspect was taken out of it before; see 'unregisterAspect'.
    """
    if root is not None:
      mode = QAspectEngine.runMode(self)
      self._lookAtScene(root, mode == QAspectEngine.RunMode.Automatic)
      if self.__lost_drawing__:
        infoSpec = """A QRenderAspect was taken out of this engine, which Qt
        cannot give a scene any more: it goes on using what went with the
        aspect. Make another QAspectEngine."""
        raise RuntimeError(' '.join(infoSpec.split()))
    tag = 'Qt3DCore_QAspectEngine__qsp_Qt3DCore_QEntity'
    alone = root is not None and not self.uglySide.isOurs()
    if alone and QAspectEngine.rootEntity(self) is root:
      return
    if alone:
      shared = self._shareAlone(root, tag)
    else:
      shared = self._sharedOf(root, 'Qt3DCore', tag)
    try:
      #  void Qt3DCore::QAspectEngine::setRootEntity(QEntityPtr root)
      self.uglySide.call(
          'ritual_ZN8Qt3DCore13QAspectEngine13setRootEntityE14QShared'
          'PointerINS_7QEntityEE', shared,
      )
    finally:
      if alone:
        Rituals.callFrom('Qt3DCore', 'ritual_drop_%s' % tag, shared)
    #  The skeletons of its armatures are to be in it; by hand on 2026-12-24
    #  (the ledger's P277), see 'cute_skeletons.cpp'.
    Rituals.callFrom('Qt3DCore', 'ritual_cute_scene_given')
    if root is not None:
      root.uglySide.keepCuteSide()
      address, given = self.uglySide.getAddress(), self.__roots_given__
      if address not in given:
        given[address] = weakref.WeakSet()
        self._tellEnd(QAspectEngine._letRootsGo, address)
      given[address].add(root.uglySide)

  @overload(RunMode)
  def setRunMode(self, mode: RunMode) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEngine::setRunMode(RunMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#setRunMode

    Parameters
    ----------

    mode : RunMode
      Passed on as its number.
    """
    #  void Qt3DCore::QAspectEngine::setRunMode(RunMode mode)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore13QAspectEngine10setRunModeENS0_7RunModeE',
        mode.value,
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
    Calls Qt's 'Qt3DCore::QAspectEngine::QAspectEngine(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#QAspectEngine

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    QAspectEngine._learnAspects()
    #  Qt3DCore::QAspectEngine::QAspectEngine(QObject *parent)
    self._noteCreation(QAspectEngine, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore13QAspectEngineC1EP7QObject',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _learnAspects() -> None:
    """
    Opens the target files of the packages whose aspects make themselves
    known by a name as they are opened: 'render', 'input', 'logic' and
    'animation'. An engine takes the names there are as it is made, so
    'registerAspect('input')' would find none where the program has not used a
    class of Qt3DInput yet. A package that is not here leaves its name
    unknown, as Qt then says itself. Written by hand on 2026-12-26 (the
    ledger's P358).
    """
    installed = Rituals.getInstalledParts()
    for partName in ('Qt3DRender', 'Qt3DInput', 'Qt3DLogic',
                     'Qt3DAnimation'):
      if partName in installed:
        try:
          Rituals.getOpened(partName)
        except FileNotFoundError:
          #  Its target file has not been summoned.
          continue

  @staticmethod
  def _refuseHad(aspect: Qt3DCore.QAbstractAspect) -> None:
    """
    Refuses an aspect that an engine has already, and takes any other from
    its parent, as an engine removes those it has. Written by hand on
    2026-12-24 (the ledger's P272).

    Raises
    ------

    ValueError
      One has it.
    """
    if aspect.__removed_with__ is not None:
      infoSpec = """An engine has this %s already, and removes it: hand over
      a new one."""
      info = infoSpec % type(aspect).__name__
      raise ValueError(' '.join(info.split()))
    if QObject.parent(aspect) is not None:
      QObject.setParent(aspect, None)

  @staticmethod
  def _shareAlone(root: Qt3DCore.QEntity, tag: str) -> int:
    """
    Gives the address of the first QSharedPointer<Qt3DCore::QEntity> to a
    root entity, for an engine Qt made. Python keeps no copy of it: Qt
    removes such an engine with nobody asked, and an entity still held then
    would be removed a second time. Written by hand on 2026-12-22 (the
    ledger's P215).

    Raises
    ------

    TypeError
      Another engine or a parent has the entity.
    """
    ugly = root.uglySide
    if root.__smart_holds__ or ugly.hasParent():
      infoSpec = """An engine Qt made takes its root entity for its own, and
      another engine or a parent has this %s already: hand it a new one."""
      raise TypeError(' '.join((infoSpec % type(root).__name__).split()))
    address = ugly.getAddress()
    ugly.disown()
    return Rituals.callFrom('Qt3DCore', 'ritual_share_%s' % tag, address)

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

  @overload(WAIT['Qt3DCore.QAbstractAspect'])
  def registerAspect(
      self,
      aspect: Qt3DCore.QAbstractAspect,
  ) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEngine::registerAspect(QAbstractAspect
    *aspect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#registerAspect

    Parameters
    ----------

    aspect : Qt3DCore.QAbstractAspect
      Passed on as the address of its C++ object. The engine has it from
      then on, and removes it: 'deleteLater' and 'setParent' of it raise
      RuntimeError, 'unregisterAspect' takes it out.

    Raises
    ------

    ValueError
      An engine has the aspect already, this one or another: both would
      remove it.
    """
    QAspectEngine._refuseHad(aspect)
    #  void Qt3DCore::QAspectEngine::registerAspect(QAbstractAspect *aspect)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore13QAspectEngine14registerAspectEPNS_15QAbstractA'
        'spectE',
        self._addressOf(aspect),
    )
    self._keptByQt(aspect, 'its QAspectEngine', handed=True)

  @overload(str)
  def registerAspect(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEngine::registerAspect(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#registerAspect

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Qt3DCore::QAspectEngine::registerAspect(const QString &name)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore13QAspectEngine14registerAspectERK7QString', name,
    )

  @overload(WAIT['Qt3DCore.QAbstractAspect'])
  @overload(NoneType)
  def unregisterAspect(
      self,
      aspect: Optional[Qt3DCore.QAbstractAspect],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QAspectEngine::unregisterAspect(QAbstractAspect *aspect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#unregisterAspect

    Parameters
    ----------

    aspect : Optional[Qt3DCore.QAbstractAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    RuntimeError
      It is a QRenderAspect, and the engine has a scene; see
      '_beforeLosing'.
    """
    self._beforeLosing(aspect)
    #  void Qt3DCore::QAspectEngine::unregisterAspect(QAbstractAspect
    #      *aspect)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore13QAspectEngine16unregisterAspectEPNS_15QAbstrac'
        'tAspectE',
        self._addressOf(aspect),
    )

  @overload(str)
  def unregisterAspect(self, name: str) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEngine::unregisterAspect(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#unregisterAspect

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    RuntimeError
      It is the name of a QRenderAspect, and the engine has a scene; see
      '_beforeLosing'.
    """
    self._beforeLosing(QAspectEngine.aspect(self, name))
    #  void Qt3DCore::QAspectEngine::unregisterAspect(const QString &name)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore13QAspectEngine16unregisterAspectERK7QString',
        name,
    )

  def _lookAtScene(self, root: Qt3DCore.QEntity, inFrames: bool) -> None:
    """Has each aspect that draws look whether it can draw a scene; see
    'QRenderAspect._beforeScene'. Written by hand on 2026-12-24 (the ledger's
    P260)."""
    for aspect in QAspectEngine.aspects(self):
      look = getattr(type(aspect), '_beforeScene', None)
      if look is not None:
        look(aspect, root, inFrames)

  #  Whether a QRenderAspect was taken out of the engine.
  __lost_drawing__ = False  # type: bool

  def _beforeLosing(
      self, aspect: Optional[Qt3DCore.QAbstractAspect]) -> None:
    """
    Looks whether an aspect can be taken out. The renderer goes with a
    QRenderAspect, and Qt goes on asking it for the next frame, which ended
    the program: at once where a scene is there, and with the next scene
    where not. Written by hand on 2026-12-24 (the ledger's P260).

    Raises
    ------

    RuntimeError
      The aspect draws, and the engine has a scene.
    """
    if not hasattr(type(aspect), '_beforeScene') or not any(
        one is aspect for one in QAspectEngine.aspects(self)):
      return
    if QAspectEngine.rootEntity(self) is not None:
      infoSpec = """Qt goes on drawing the scene of this engine and would
      end the program with the next frame: take the scene out first, by
      'setRootEntity(None)', and then the QRenderAspect."""
      raise RuntimeError(' '.join(infoSpec.split()))
    self.__lost_drawing__ = True

  @overload(str)
  def executeCommand(self, command: str) -> QVariant:
    """
    Calls Qt's 'QVariant Qt3DCore::QAspectEngine::executeCommand(const
    QString &command)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#executeCommand

    Parameters
    ----------

    command : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant Qt3DCore::QAspectEngine::executeCommand(const QString
    #      &command)
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore13QAspectEngine14executeCommandERK7QString',
        command,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def processFrame(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAspectEngine::processFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qaspectengine.html#processFrame

    Raises
    ------

    RuntimeError
      The engine has no scene, whose frame Qt works on without a look; or it
      draws, and cannot; see 'QRenderAspect._beforeScene'.
    """
    root = QAspectEngine.rootEntity(self)
    if root is None:
      infoSpec = """There is no frame to process: the engine has no scene.
      Give it one by 'setRootEntity' first."""
      raise RuntimeError(' '.join(infoSpec.split()))
    self._lookAtScene(root, True)
    #  void Qt3DCore::QAspectEngine::processFrame()
    self.uglySide.call('ritual_ZN8Qt3DCore13QAspectEngine12processFrameEv')
