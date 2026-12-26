"""
QSGNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgnode.h, Qt 6.12.0. Changes made here are lost, save
#  '__ugly_class__', 'parent', 'childAtIndex', 'firstChild', 'lastChild',
#  'nextSibling', 'previousSibling', written by hand on 2026-12-22, and
#  '_cuteBeside', written by hand on 2026-12-22, and 'setFlag', 'setFlags',
#  'removeChildNode', 'removeAllChildNodes', 'prependChildNode',
#  'appendChildNode', 'insertChildNodeBefore', 'insertChildNodeAfter',
#  'reparentChildNodesTo', '_refuseTaken', '_refuseStranger', '_noteOwning',
#  written by hand on 2026-12-22, and '_isNamed', written by hand on
#  2026-12-23, and '__said_by_address__', written by hand on 2026-12-26 (the
#  ledger's P343), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute
from ..occult import Rituals, SceneUgly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGNode: a plain Python object standing in front of
  one C++ QSGNode.

  What exists
  -----------

  Every function of Qt's QSGNode that has a ritual and that Python can call
  so far, 23 names in all: 'parent', 'removeChildNode',
  'removeAllChildNodes', 'prependChildNode', 'appendChildNode',
  'insertChildNodeBefore', 'insertChildNodeAfter', 'reparentChildNodesTo',
  'childCount', 'childAtIndex', 'firstChild', 'lastChild', 'nextSibling',
  'previousSibling', 'type', 'clearDirty', 'markDirty', 'dirtyState',
  'isSubtreeBlocked', 'flags', 'setFlag', 'setFlags', 'preprocess'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGNode::~QSGNode()': the destructor: Python never removes a C++
    QSGNode.

  What has no ritual
  ------------------

  3 of the 29 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QSGNode is created at the first use, not by 'QSGNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGNode.
  - A node Qt was handed is held until Qt removes it, so 'firstChild()' and
    its like give the very node the program made, with all it holds, also
    where that named it no more. Taken out by 'removeChildNode' it is the
    program's to hold again.
  - A node has one parent, and is no child of itself: what would make it so
    is refused with 'ValueError', where Qt only asserts. Both written by hand
    on 2026-12-22 (the ledger's P215); see 'SceneUgly'.
  - Qt removes a node together with its parent, with the item it draws, and
    with the window. Every use of the cute object raises 'RuntimeError' from
    then on. A node Qt made for its own items, as the 'parent' of the node an
    item gave, is looked for before each use from the node it was found by,
    and raises 'RuntimeError' where it is not found there any more. Both
    written by hand on 2026-12-22 (the ledger's P215); see 'SceneUgly'.
  """

  #  The enums Qt writes inside QSGNode, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class DirtyStateBit(CuteFlags):
    """
    The flags enum 'QSGNode::DirtyStateBit' of Qt, with the 10 names Qt gives
    in it. Qt names the type of its combinations 'QSGNode::DirtyState'.
    """

    DirtySubtreeBlocked = 0x80
    DirtyMatrix = 0x100
    DirtyNodeAdded = 0x400
    DirtyNodeRemoved = 0x800
    DirtyGeometry = 0x1000
    DirtyMaterial = 0x2000
    DirtyOpacity = 0x4000
    DirtyForceUpdate = 0x8000
    DirtyUsePreprocess = 0x2
    DirtyPropagationMask = 0xc500

  DirtyState = DirtyStateBit

  class Flag(CuteFlags):
    """
    The flags enum 'QSGNode::Flag' of Qt, with the 6 names Qt gives in it. Qt
    names the type of its combinations 'QSGNode::Flags'.
    """

    OwnedByParent = 0x1
    UsePreprocess = 0x2
    OwnsGeometry = 0x10000
    OwnsMaterial = 0x20000
    OwnsOpaqueMaterial = 0x40000
    IsVisitableNode = 0x1000000

  Flags = Flag

  class NodeType(CuteNum):
    """
    The enum 'QSGNode::NodeType' of Qt, with the 7 names Qt gives in it.
    """

    BasicNodeType = Kee[int](0)
    GeometryNodeType = Kee[int](1)
    TransformNodeType = Kee[int](2)
    ClipNodeType = Kee[int](3)
    OpacityNodeType = Kee[int](4)
    RootNodeType = Kee[int](5)
    RenderNodeType = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGNode'

  #  C++ writes one into a QDebug by its address: the package that knows the
  #  type of that, and the class; see 'QDebug._byAddress'. By hand on
  #  2026-12-26 (the ledger's P343).
  __said_by_address__ = ('QtQuick', 'QSGNode')

  #  Knows when Qt has removed the C++ object.
  __ugly_class__ = SceneUgly

  #  What C++ makes a QSGNode of, unasked, where a QSGNode is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QSGNode is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QSGNode.NodeType',)

  #  A C++ QSGNode Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGNode'

  #  The functions Qt calls itself that QSGNode is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'isSubtreeBlocked': (
          ('_ZNK7QSGNode16isSubtreeBlockedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'preprocess': (
          ('_ZN7QSGNode10preprocessEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def parent(self) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QSGNode::parent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#parent

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QSGNode::parent() const
    address = self.uglySide.call('ritual_ZNK7QSGNode6parentEv')
    return SceneUgly.reached(QSGNode, address, self, 'above')

  def childCount(self) -> int:
    """
    Calls Qt's 'int QSGNode::childCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#childCount
    """
    #  int QSGNode::childCount() const
    return self.uglySide.call('ritual_ZNK7QSGNode10childCountEv')

  @overload(int)
  def childAtIndex(self, i: int) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QSGNode::childAtIndex(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#childAtIndex

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QSGNode::childAtIndex(int i) const
    address = self.uglySide.call('ritual_ZNK7QSGNode12childAtIndexEi', i)
    return SceneUgly.reached(QSGNode, address, self, 'child')

  def firstChild(self) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QSGNode::firstChild() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#firstChild

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QSGNode::firstChild() const
    address = self.uglySide.call('ritual_ZNK7QSGNode10firstChildEv')
    return SceneUgly.reached(QSGNode, address, self, 'child')

  def lastChild(self) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QSGNode::lastChild() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#lastChild

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QSGNode::lastChild() const
    address = self.uglySide.call('ritual_ZNK7QSGNode9lastChildEv')
    return SceneUgly.reached(QSGNode, address, self, 'child')

  def nextSibling(self) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QSGNode::nextSibling() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#nextSibling

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QSGNode::nextSibling() const
    address = self.uglySide.call('ritual_ZNK7QSGNode11nextSiblingEv')
    return self._cuteBeside(address)

  def previousSibling(self) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QSGNode::previousSibling() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#previousSibling

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QSGNode::previousSibling() const
    address = self.uglySide.call('ritual_ZNK7QSGNode15previousSiblingEv')
    return self._cuteBeside(address)

  def _isNamed(self, word: str) -> bool:
    """
    Says whether the class of C++ of this node has a word in its name: for
    the nodes Qt makes of classes it does not show, as an item that paints
    reads one as its own without a look. Written by hand on 2026-12-23 (the
    ledger's P247).
    """
    return self.uglySide.call('ritual_cute_node_is_named', word.encode())

  def type(self) -> NodeType:
    """
    Calls Qt's 'NodeType QSGNode::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#type

    Returns
    -------

    NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'NodeType(number)' gives.
    """
    #  NodeType QSGNode::type() const
    return QSGNode.NodeType(self.uglySide.call('ritual_ZNK7QSGNode4typeEv'))

  def dirtyState(self) -> DirtyState:
    """
    Calls Qt's 'DirtyState QSGNode::dirtyState() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#dirtyState

    Returns
    -------

    DirtyState
      The value standing for the combination Qt gave back.
    """
    #  DirtyState QSGNode::dirtyState() const
    return QSGNode.DirtyState(self.uglySide.call(
        'ritual_ZNK7QSGNode10dirtyStateEv',
    ))

  def isSubtreeBlocked(self) -> bool:
    """
    Calls Qt's 'bool QSGNode::isSubtreeBlocked() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#isSubtreeBlocked
    """
    #  bool QSGNode::isSubtreeBlocked() const
    ritual = 'ritual_ZNK7QSGNode16isSubtreeBlockedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK7QSGNode16isSubtreeBlockedEv'
    return self.uglySide.call(ritual)

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QSGNode::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QSGNode::flags() const
    return QSGNode.Flags(self.uglySide.call('ritual_ZNK7QSGNode5flagsEv'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Flag)
  @overload(Flag, bool)
  def setFlag(self, f: Flag, enabled: bool = True) -> None:
    """
    Calls Qt's 'void QSGNode::setFlag(Flag a0, bool a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#setFlag

    Raises
    ------

    ValueError
      The node would own a geometry or a material Qt made as a part of a
      node, or one that is owned already; see 'SceneUgly.noteOwner'.

    Parameters
    ----------

    f : Flag
      Passed on as its number.

    enabled : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    self._noteOwning(f.value, enabled)
    #  void QSGNode::setFlag(Flag a0, bool a1)
    self.uglySide.call(
        'ritual_ZN7QSGNode7setFlagENS_4FlagEb', f.value, enabled,
    )

  @overload(Flags)
  @overload(Flags, bool)
  def setFlags(self, f: Flags, enabled: bool = True) -> None:
    """
    Calls Qt's 'void QSGNode::setFlags(Flags a0, bool a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#setFlags

    Raises
    ------

    ValueError
      The node would own a geometry or a material Qt made as a part of a
      node, or one that is owned already; see 'SceneUgly.noteOwner'.

    Parameters
    ----------

    f : Flags
      Passed on as its number.

    enabled : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    self._noteOwning(f.value, enabled)
    #  void QSGNode::setFlags(Flags a0, bool a1)
    self.uglySide.call(
        'ritual_ZN7QSGNode8setFlagsE6QFlagsINS_4FlagEEb', f.value, enabled,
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
    Notes what was given, for Qt's 'QSGNode::QSGNode()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#QSGNode
    """
    #  QSGNode::QSGNode()
    self._noteCreation(QSGNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN7QSGNodeC1Ev',
    ))

  @overload(NodeType)
  def __init__(self, type: NodeType) -> None:
    """
    Notes what was given, for Qt's 'QSGNode::QSGNode(NodeType type)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#QSGNode

    Parameters
    ----------

    type : NodeType
      Passed on as its number.
    """
    #  QSGNode::QSGNode(NodeType type)
    self._noteCreation(QSGNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN7QSGNodeC1ENS_8NodeTypeE', type.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _refuseTaken(self, node: QSGNode, function: str) -> None:
    """
    Refuses a node that cannot become a child of this one: Qt only asserts,
    and removes it twice, or walks the tree without end. Written by hand on
    2026-12-22 (the ledger's P215).

    Raises
    ------

    ValueError
      The node has a parent already, or is this one or above it.
    """
    why = self.uglySide.call(
        'ritual_cute_scene_may_take', node.uglySide.getAddress())
    if not why:
      return
    if why == 1:
      infoSpec = """'%s' was handed a %s that has a parent already: take it
      out of that one first, by 'node.parent().removeChildNode(node)'."""
    else:
      infoSpec = """'%s' was handed a %s that is the node itself or above
      it, and cannot be its child."""
    info = infoSpec % (function, type(node).__name__)
    raise ValueError(' '.join(info.split()))

  def _refuseStranger(self, node: QSGNode, function: str) -> None:
    """
    Refuses a node that is no child of this one, where Qt takes one that is,
    and only asserts. Written by hand on 2026-12-22 (the ledger's P215).

    Raises
    ------

    ValueError
      It is none.
    """
    parent = node.uglySide.call('ritual_ZNK7QSGNode6parentEv')
    if parent != self.uglySide.getAddress():
      infoSpec = """'%s' was handed a %s that is no child of this node."""
      info = infoSpec % (function, type(node).__name__)
      raise ValueError(' '.join(info.split()))

  def _noteOwning(self, flags: int, enabled: bool) -> None:
    """Looks at the flags that say what Qt removes with the node, before Qt
    has them; see 'QSGBasicGeometryNode._noteOwning'. A plain node has no
    such part."""

  def _cuteBeside(self, address: Optional[int]) -> Optional[QSGNode]:
    """Gives the cute object standing for a node beside this one, or None for
    none. One nothing tells the end of is looked for among the children of
    the parent of the two; see 'SceneUgly.reached'. Written by hand on
    2026-12-22 (the ledger's P215)."""
    found = QSGNode._cuteAt(address)
    if found is not None and found.uglySide.isLoose():
      found.uglySide.reachThrough(QSGNode.parent(self), 'child')
    return found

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

  @overload(THIS)
  def removeChildNode(self, node: QSGNode) -> None:
    """
    Calls Qt's 'void QSGNode::removeChildNode(QSGNode *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#removeChildNode

    Parameters
    ----------

    node : QSGNode
      Passed on as the address of its C++ object. It is the program's to hold
      from here on, until Qt is handed it again.

    Raises
    ------

    ValueError
      It is no child of this node.
    """
    self._refuseStranger(node, 'QSGNode::removeChildNode')
    #  void QSGNode::removeChildNode(QSGNode *node)
    self.uglySide.call(
        'ritual_ZN7QSGNode15removeChildNodeEPS_', self._addressOf(node),
    )
    SceneUgly.letGo(node.uglySide.getAddress())

  def removeAllChildNodes(self) -> None:
    """
    Calls Qt's 'void QSGNode::removeAllChildNodes()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#removeAllChildNodes
    """
    going = []
    child = self.uglySide.call('ritual_ZNK7QSGNode10firstChildEv')
    while child is not None:
      going.append(child)
      child = Rituals.callFrom(
          'QtQuick', 'ritual_ZNK7QSGNode11nextSiblingEv', child)
    #  void QSGNode::removeAllChildNodes()
    self.uglySide.call('ritual_ZN7QSGNode19removeAllChildNodesEv')
    for child in going:
      SceneUgly.letGo(child)

  @overload(THIS)
  def prependChildNode(self, node: QSGNode) -> None:
    """
    Calls Qt's 'void QSGNode::prependChildNode(QSGNode *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#prependChildNode

    Parameters
    ----------

    node : QSGNode
      Passed on as the address of its C++ object, and held until Qt removes
      it.

    Raises
    ------

    ValueError
      The node has a parent already, or is this one or above it.
    """
    self._refuseTaken(node, 'QSGNode::prependChildNode')
    #  void QSGNode::prependChildNode(QSGNode *node)
    self.uglySide.call(
        'ritual_ZN7QSGNode16prependChildNodeEPS_', self._addressOf(node),
    )

  @overload(THIS)
  def appendChildNode(self, node: QSGNode) -> None:
    """
    Calls Qt's 'void QSGNode::appendChildNode(QSGNode *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#appendChildNode

    Parameters
    ----------

    node : QSGNode
      Passed on as the address of its C++ object, and held until Qt removes
      it.

    Raises
    ------

    ValueError
      The node has a parent already, or is this one or above it.
    """
    self._refuseTaken(node, 'QSGNode::appendChildNode')
    #  void QSGNode::appendChildNode(QSGNode *node)
    self.uglySide.call(
        'ritual_ZN7QSGNode15appendChildNodeEPS_', self._addressOf(node),
    )

  @overload(THIS, THIS)
  def insertChildNodeBefore(self, node: QSGNode, before: QSGNode) -> None:
    """
    Calls Qt's 'void QSGNode::insertChildNodeBefore(QSGNode *node, QSGNode
    *before)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#insertChildNodeBefore

    Parameters
    ----------

    node : QSGNode
      Passed on as the address of its C++ object, and held until Qt removes
      it.

    before : QSGNode
      Passed on as the address of its C++ object: a child of this node.

    Raises
    ------

    ValueError
      The node has a parent already, or is this one or above it, or
      'before' is no child of this one.
    """
    self._refuseTaken(node, 'QSGNode::insertChildNodeBefore')
    self._refuseStranger(before, 'QSGNode::insertChildNodeBefore')
    #  void QSGNode::insertChildNodeBefore(QSGNode *node, QSGNode *before)
    self.uglySide.call(
        'ritual_ZN7QSGNode21insertChildNodeBeforeEPS_S0_',
        self._addressOf(node), self._addressOf(before),
    )

  @overload(THIS, THIS)
  def insertChildNodeAfter(self, node: QSGNode, after: QSGNode) -> None:
    """
    Calls Qt's 'void QSGNode::insertChildNodeAfter(QSGNode *node, QSGNode
    *after)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#insertChildNodeAfter

    Parameters
    ----------

    node : QSGNode
      Passed on as the address of its C++ object, and held until Qt removes
      it.

    after : QSGNode
      Passed on as the address of its C++ object: a child of this node.

    Raises
    ------

    ValueError
      The node has a parent already, or is this one or above it, or
      'after' is no child of this one.
    """
    self._refuseTaken(node, 'QSGNode::insertChildNodeAfter')
    self._refuseStranger(after, 'QSGNode::insertChildNodeAfter')
    #  void QSGNode::insertChildNodeAfter(QSGNode *node, QSGNode *after)
    self.uglySide.call(
        'ritual_ZN7QSGNode20insertChildNodeAfterEPS_S0_',
        self._addressOf(node), self._addressOf(after),
    )

  @overload(THIS)
  def reparentChildNodesTo(self, newParent: QSGNode) -> None:
    """
    Calls Qt's 'void QSGNode::reparentChildNodesTo(QSGNode *newParent)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#reparentChildNodesTo

    Parameters
    ----------

    newParent : QSGNode
      Passed on as the address of its C++ object.

    Raises
    ------

    ValueError
      It is this node, which Qt would never end with, or below it.
    """
    mine, one = self.uglySide.getAddress(), newParent.uglySide.getAddress()
    if mine == one or SceneUgly.isThere(one, mine, 'above'):
      infoSpec = """'QSGNode::reparentChildNodesTo' was handed the node
      itself or one below it, which cannot take its children."""
      raise ValueError(' '.join(infoSpec.split()))
    #  void QSGNode::reparentChildNodesTo(QSGNode *newParent)
    self.uglySide.call(
        'ritual_ZN7QSGNode20reparentChildNodesToEPS_',
        self._addressOf(newParent),
    )

  def clearDirty(self) -> None:
    """
    Calls Qt's 'void QSGNode::clearDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#clearDirty
    """
    #  void QSGNode::clearDirty()
    self.uglySide.call('ritual_ZN7QSGNode10clearDirtyEv')

  @overload(DirtyState)
  def markDirty(self, bits: DirtyState) -> None:
    """
    Calls Qt's 'void QSGNode::markDirty(DirtyState bits)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#markDirty

    Parameters
    ----------

    bits : DirtyState
      Passed on as its number.
    """
    #  void QSGNode::markDirty(DirtyState bits)
    self.uglySide.call(
        'ritual_ZN7QSGNode9markDirtyE6QFlagsINS_13DirtyStateBitEE',
        bits.value,
    )

  def preprocess(self) -> None:
    """
    Calls Qt's 'void QSGNode::preprocess()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgnode.html#preprocess
    """
    #  void QSGNode::preprocess()
    ritual = 'ritual_ZN7QSGNode10preprocessEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN7QSGNode10preprocessEv'
    self.uglySide.call(ritual)
