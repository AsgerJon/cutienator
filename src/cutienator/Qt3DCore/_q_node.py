"""
Qt3DCore::QNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/qnode.h, Qt 6.12.0. Changes made here are lost, save 'setParent',
#  written by hand on 2026-12-23, and '__checked_writes__', written by hand
#  on 2026-12-23, and 'setParent', written by hand on 2026-12-24, and
#  'setParent', '_startStanding', '_refuseLeaving', '_holdPart', '_letPart',
#  '_holdOther', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from .. import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNode(QObject):
  """
  The cute side of Qt's Qt3DCore::QNode: a plain Python object standing in
  front of one C++ Qt3DCore::QNode.

  It is built on the cute 'QObject', as Qt's Qt3DCore::QNode is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QNode that has a ritual and that Python
  can call so far, 13 names in all: 'metaObject', 'tr', 'id', 'parentNode',
  'notificationsBlocked', 'blockNotifications', 'childNodes', 'isEnabled',
  'setParent', 'setEnabled', 'parentChanged', 'enabledChanged',
  'nodeDestroyed'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DCore::QNode::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int Qt3DCore::QNode::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DCore::QNode::~QNode()': the destructor: Python never removes a
    C++ Qt3DCore::QNode.

  What has no ritual
  ------------------

  6 of the 23 functions Qt declares: 5 not a gap; 1 forbidden.

  What to expect
  --------------

  - The C++ Qt3DCore::QNode is created by 'Qt3DCore::QNode(...)' at once, as
    Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QNode.
  - Qt tells when it has removed the C++ Qt3DCore::QNode. Every call on the
    cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString Qt3DCore::QNode::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#tr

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
    #  QString Qt3DCore::QNode::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore5QNode2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QNode'
  #  What is looked at first where one of these properties is read or written
  #  by its name; see 'CheckedProperties'.
  __checked_writes__ = ('parent',)
  #  The signals Qt declares in Qt3DCore::QNode, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('parentChanged', 'enabledChanged', 'nodeDestroyed')

  #  A C++ Qt3DCore::QNode Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DCore::QNode::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DCore::QNode::metaObject() const
    address = self.uglySide.call('ritual_ZNK8Qt3DCore5QNode10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def id(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'QNodeId Qt3DCore::QNode::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#id

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  QNodeId Qt3DCore::QNode::id() const
    address = self.uglySide.call('ritual_ZNK8Qt3DCore5QNode2idEv')
    return Qt3DCore.QNodeId._cuteOwning(address)

  def parentNode(self) -> Optional[QNode]:
    """
    Calls Qt's 'QNode *Qt3DCore::QNode::parentNode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#parentNode

    Returns
    -------

    Optional[QNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNode *Qt3DCore::QNode::parentNode() const
    address = self.uglySide.call('ritual_ZNK8Qt3DCore5QNode10parentNodeEv')
    return QNode._cuteAt(address)

  def notificationsBlocked(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::QNode::notificationsBlocked() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qnode.html#notificationsBlocked
    """
    #  bool Qt3DCore::QNode::notificationsBlocked() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore5QNode20notificationsBlockedEv',
    )

  def childNodes(self) -> QList[QNode]:
    """
    Calls Qt's 'QNodeVector Qt3DCore::QNode::childNodes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#childNodes

    Returns
    -------

    QList[QNode]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QNodeVector Qt3DCore::QNode::childNodes() const
    address = self.uglySide.call('ritual_ZNK8Qt3DCore5QNode10childNodesEv')
    return QList[QNode]._cuteOwning(address)

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::QNode::isEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#isEnabled
    """
    #  bool Qt3DCore::QNode::isEnabled() const
    return self.uglySide.call('ritual_ZNK8Qt3DCore5QNode9isEnabledEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  @overload(NoneType)
  def setParent(self, parent: Optional[QNode]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QNode::setParent(QNode *parent)'.

    A component that leaves the scene so, or by going along with the node, is
    taken out of each QEntity that stays: that one was drawn with a component
    that is no more, and ended the program. By hand on 2026-12-24 (the
    ledger's P275); see 'cute_components_leave.cpp'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#setParent

    Parameters
    ----------

    parent : Optional[QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    RuntimeError
      It is the root of a scene, which its engine shares; see
      'QObject._refuseMoving'.
    """
    self._refuseMoving()
    self._refuseCircle(parent)
    #  void Qt3DCore::QNode::setParent(QNode *parent)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5QNode9setParentEPS0_', self._addressOf(parent),
    )

  def _refuseLeaving(self, parent: Optional[QObject]) -> None:
    """
    Refuses 'QObject.setParent' of a node, which goes past what
    'QNode.setParent' does: the scene went on drawing a node that was gone.
    By hand on 2026-12-24 (the ledger's P280).

    Parameters
    ----------

    parent : Optional[QObject]
      The parent it is to have.

    Raises
    ------

    RuntimeError
      Always: 'QNode.setParent' does not ask this.
    """
    infoSpec = """A node of Qt 3D gets its parent by its own 'setParent', not
    by that of QObject: this %s stays where it is."""
    info = infoSpec % type(self).__name__
    raise RuntimeError(' '.join(info.split()))

  @overload(bool)
  def setEnabled(self, isEnabled: bool) -> None:
    """
    Calls Qt's 'void Qt3DCore::QNode::setEnabled(bool isEnabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#setEnabled

    Parameters
    ----------

    isEnabled : bool
      Passed on as it is.
    """
    #  void Qt3DCore::QNode::setEnabled(bool isEnabled)
    self.uglySide.call('ritual_ZN8Qt3DCore5QNode10setEnabledEb', isEnabled)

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
  @overload(THIS)
  @overload(NoneType)
  def __init__(self, parent: Optional[QNode] = None) -> None:
    """
    Calls Qt's 'Qt3DCore::QNode::QNode(QNode *parent)' at once: Qt watches
    the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#QNode

    Parameters
    ----------

    parent : Optional[QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DCore::QNode::QNode(QNode *parent)
    self._noteCreation(QNode, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore5QNodeC1EPS0_',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _holdPart(self, part: Optional[QNode]) -> None:
    """
    This node names a part from here on, as a material its parameters: in a
    scene it has it there. Written by hand on 2026-12-24 (the ledger's
    P280); see 'cute_held_parts.cpp'.

    Parameters
    ----------

    part : Optional[QNode]
      The part, or None for none.
    """
    if part is not None:
      Rituals.callFrom(
          'Qt3DCore', 'ritual_cute_hold_part', self._addressAs('QNode'),
          part._addressAs('QNode'))

  def _letPart(self, part: Optional[QNode]) -> None:
    """
    This node names a part no more; see '_holdPart'. Written by hand on
    2026-12-24 (the ledger's P280).

    Parameters
    ----------

    part : Optional[QNode]
      The part, or None for none.
    """
    if part is not None:
      Rituals.callFrom(
          'Qt3DCore', 'ritual_cute_let_part', self._addressAs('QNode'),
          part._addressAs('QNode'))

  def _holdOther(self, had: Optional[QNode], part: Optional[QNode]) -> None:
    """
    This node names one part in the place of another one; see '_holdPart'.
    Written by hand on 2026-12-24 (the ledger's P280).

    Parameters
    ----------

    had : Optional[QNode]
      The part it named, or None for none.

    part : Optional[QNode]
      The part it names now, or None for none.
    """
    if had is not part:
      self._letPart(had)
    self._holdPart(part)

  def _startStanding(self) -> None:
    """
    A node that C++ or QML made is met by Python: from here on a component
    of it leaves its entities before it leaves the scene, as one Python made
    does. Written by hand on 2026-12-24 (the ledger's P275); see
    'cute_components_leave.cpp'.
    """
    super()._startStanding()
    Rituals.callFrom(
        'Qt3DCore', 'ritual_cute_node_stands', self.uglySide.getAddress())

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

  @overload(bool)
  def blockNotifications(self, block: bool) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::QNode::blockNotifications(bool block)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qnode.html#blockNotifications

    Parameters
    ----------

    block : bool
      Passed on as it is.
    """
    #  bool Qt3DCore::QNode::blockNotifications(bool block)
    return self.uglySide.call(
        'ritual_ZN8Qt3DCore5QNode18blockNotificationsEb', block,
    )

  @overload(QObject)
  @overload(NoneType)
  def parentChanged(self, parent: Optional[QObject]) -> None:
    """
    Calls Qt's 'void Qt3DCore::QNode::parentChanged(QObject *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#parentChanged

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DCore::QNode::parentChanged(QObject *parent)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore5QNode13parentChangedEP7QObject',
        self._addressOf(parent),
    )

  @overload(bool)
  def enabledChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void Qt3DCore::QNode::enabledChanged(bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#enabledChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void Qt3DCore::QNode::enabledChanged(bool enabled)
    self.uglySide.call('ritual_ZN8Qt3DCore5QNode14enabledChangedEb', enabled)

  def nodeDestroyed(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QNode::nodeDestroyed()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qnode.html#nodeDestroyed
    """
    #  void Qt3DCore::QNode::nodeDestroyed()
    self.uglySide.call('ritual_ZN8Qt3DCore5QNode13nodeDestroyedEv')


#  Qt's 'QList<Qt3DCore::QNode *>': the list of Qt3DCore::QNode, which
#  'QList[QNode]' gives. It is made here, so that there is one as soon as
#  there can be a Qt3DCore::QNode.
QList.createSpecialization(
    QNode, 'address',
    make='ritual_list_make_Qt3DCore__QNode_ptr',
    add='ritual_list_add_Qt3DCore__QNode_ptr',
    size='ritual_list_size_Qt3DCore__QNode_ptr',
    at='ritual_list_at_Qt3DCore__QNode_ptr',
    drop='ritual_list_drop_Qt3DCore__QNode_ptr',
)
