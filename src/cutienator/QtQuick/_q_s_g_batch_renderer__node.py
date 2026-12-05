"""
QSGBatchRenderer::Node binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::Node to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from . import QSGBatchRenderer, QSGNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Node(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::Node: a plain Python object
  standing in front of one C++ QSGBatchRenderer::Node.

  C++ hands a QSGBatchRenderer::Node around as a copy, so every C++
  QSGBatchRenderer::Node behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGBatchRenderer::Node that has a ritual and that
  Python can call so far, 12 names in all: 'parent', 'append', 'remove',
  'firstChild', 'sibling', 'setParent', 'hasChild', 'type', 'element',
  'renderNodeElement', 'clipInfo', 'rootInfo'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSGBatchRenderer::Node
  that Python can read are attributes, 10 in all: 'sgNode', 'data',
  'm_parent', 'm_child', 'm_next', 'm_prev', 'dirtyState', 'isOpaque',
  'isBatchRoot', 'becameBatchRoot'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::Node::~Node()': the destructor: Python removes
    its C++ QSGBatchRenderer::Node by it, and has no other use for it.
  - Qt's 'writes the data member void * QSGBatchRenderer::Node::data': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::Node is created at the first use, not by
    'QSGBatchRenderer::Node(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::Node back gives a copy the ritual
    made for Python, in a new cute QSGBatchRenderer::Node.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::Node'

  #  Qt's '~QSGBatchRenderer::Node()'. Naming it makes this a value class:
  #  Python owns every C++ QSGBatchRenderer::Node behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer4NodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::Node, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sgNode = Field()
  data = Field()
  m_parent = Field()
  m_child = Field()
  m_next = Field()
  m_prev = Field()
  dirtyState = Field()
  isOpaque = Field()
  isBatchRoot = Field()
  becameBatchRoot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sgNode.GET
  def _getSgNode(self) -> Optional[QSGNode]:
    """
    Reads Qt's data member 'QSGNode * QSGBatchRenderer::Node::sgNode'.
    """
    #  reads the data member QSGNode * QSGBatchRenderer::Node::sgNode
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer4Node6sgNode')
    return QSGNode._cuteAt(address)

  @data.GET
  def _getData(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QSGBatchRenderer::Node::data'.
    """
    #  reads the data member void * QSGBatchRenderer::Node::data
    return self.uglySide.call('ritual_get_16QSGBatchRenderer4Node4data')

  @m_parent.GET
  def _getM_parent(self) -> Optional[Node]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Node::m_parent'.
    """
    #  reads the data member Node * QSGBatchRenderer::Node::m_parent
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer4Node8m_parent',
    )
    return Node._cuteAt(address)

  @m_child.GET
  def _getM_child(self) -> Optional[Node]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Node::m_child'.
    """
    #  reads the data member Node * QSGBatchRenderer::Node::m_child
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer4Node7m_child',
    )
    return Node._cuteAt(address)

  @m_next.GET
  def _getM_next(self) -> Optional[Node]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Node::m_next'.
    """
    #  reads the data member Node * QSGBatchRenderer::Node::m_next
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer4Node6m_next')
    return Node._cuteAt(address)

  @m_prev.GET
  def _getM_prev(self) -> Optional[Node]:
    """
    Reads Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Node::m_prev'.
    """
    #  reads the data member Node * QSGBatchRenderer::Node::m_prev
    address = self.uglySide.call('ritual_get_16QSGBatchRenderer4Node6m_prev')
    return Node._cuteAt(address)

  @dirtyState.GET
  def _getDirtyState(self) -> QSGNode.DirtyState:
    """
    Reads Qt's data member 'QSGNode::DirtyState
    QSGBatchRenderer::Node::dirtyState'.
    """
    #  reads the data member QSGNode::DirtyState
    #      QSGBatchRenderer::Node::dirtyState
    return QSGNode.DirtyState(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer4Node10dirtyState',
    ))

  @isOpaque.GET
  def _getIsOpaque(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Node::isOpaque'.
    """
    #  reads the data member uint QSGBatchRenderer::Node::isOpaque
    return self.uglySide.call('ritual_get_16QSGBatchRenderer4Node8isOpaque')

  @isBatchRoot.GET
  def _getIsBatchRoot(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Node::isBatchRoot'.
    """
    #  reads the data member uint QSGBatchRenderer::Node::isBatchRoot
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer4Node11isBatchRoot',
    )

  @becameBatchRoot.GET
  def _getBecameBatchRoot(self) -> int:
    """
    Reads Qt's data member 'uint QSGBatchRenderer::Node::becameBatchRoot'.
    """
    #  reads the data member uint QSGBatchRenderer::Node::becameBatchRoot
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer4Node15becameBatchRoot',
    )

  def parent(self) -> Optional[Node]:
    """
    Calls Qt's 'Node *QSGBatchRenderer::Node::parent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#parent

    Returns
    -------

    Optional[Node]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Node *QSGBatchRenderer::Node::parent() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node6parentEv',
    )
    return Node._cuteAt(address)

  def firstChild(self) -> Optional[Node]:
    """
    Calls Qt's 'Node *QSGBatchRenderer::Node::firstChild() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#firstChild

    Returns
    -------

    Optional[Node]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Node *QSGBatchRenderer::Node::firstChild() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node10firstChildEv',
    )
    return Node._cuteAt(address)

  def sibling(self) -> Optional[Node]:
    """
    Calls Qt's 'Node *QSGBatchRenderer::Node::sibling() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#sibling

    Returns
    -------

    Optional[Node]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Node *QSGBatchRenderer::Node::sibling() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node7siblingEv',
    )
    return Node._cuteAt(address)

  @overload(THIS)
  @overload(NoneType)
  def hasChild(self, child: Optional[Node]) -> bool:
    """
    Calls Qt's 'bool QSGBatchRenderer::Node::hasChild(Node *child) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#hasChild

    Parameters
    ----------

    child : Optional[Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGBatchRenderer::Node::hasChild(Node *child) const
    return self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node8hasChildEPS0_',
        self._addressOf(child),
    )

  def type(self) -> QSGNode.NodeType:
    """
    Calls Qt's 'QSGNode::NodeType QSGBatchRenderer::Node::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#type

    Returns
    -------

    QSGNode.NodeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSGNode.NodeType(number)'
      gives.
    """
    #  QSGNode::NodeType QSGBatchRenderer::Node::type() const
    return QSGNode.NodeType(self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node4typeEv',
    ))

  def element(self) -> Optional[QSGBatchRenderer.Element]:
    """
    Calls Qt's 'Element *QSGBatchRenderer::Node::element() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#element

    Returns
    -------

    Optional[QSGBatchRenderer.Element]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Element *QSGBatchRenderer::Node::element() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node7elementEv',
    )
    return QSGBatchRenderer.Element._cuteAt(address)

  def renderNodeElement(
      self,
  ) -> Optional[QSGBatchRenderer.RenderNodeElement]:
    """
    Calls Qt's 'RenderNodeElement
    *QSGBatchRenderer::Node::renderNodeElement() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#renderNodeElement

    Returns
    -------

    Optional[QSGBatchRenderer.RenderNodeElement]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  RenderNodeElement *QSGBatchRenderer::Node::renderNodeElement() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node17renderNodeElementEv',
    )
    return QSGBatchRenderer.RenderNodeElement._cuteAt(address)

  def clipInfo(self) -> Optional[QSGBatchRenderer.ClipBatchRootInfo]:
    """
    Calls Qt's 'ClipBatchRootInfo *QSGBatchRenderer::Node::clipInfo() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#clipInfo

    Returns
    -------

    Optional[QSGBatchRenderer.ClipBatchRootInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ClipBatchRootInfo *QSGBatchRenderer::Node::clipInfo() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node8clipInfoEv',
    )
    return QSGBatchRenderer.ClipBatchRootInfo._cuteAt(address)

  def rootInfo(self) -> Optional[QSGBatchRenderer.BatchRootInfo]:
    """
    Calls Qt's 'BatchRootInfo *QSGBatchRenderer::Node::rootInfo() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#rootInfo

    Returns
    -------

    Optional[QSGBatchRenderer.BatchRootInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  BatchRootInfo *QSGBatchRenderer::Node::rootInfo() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGBatchRenderer4Node8rootInfoEv',
    )
    return QSGBatchRenderer.BatchRootInfo._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sgNode.SET
  def _setSgNode(self, value: QSGNode) -> None:
    """
    Writes Qt's data member 'QSGNode * QSGBatchRenderer::Node::sgNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGNode, NoneType)):
      raise TypeException('sgNode', value, QSGNode, NoneType)
    #  writes the data member QSGNode * QSGBatchRenderer::Node::sgNode
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer4Node6sgNode',
        self._addressOf(value, 'QSGNode'),
    )

  @m_parent.SET
  def _setM_parent(self, value: Node) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Node::m_parent'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Node, NoneType)):
      raise TypeException('m_parent', value, Node, NoneType)
    #  writes the data member Node * QSGBatchRenderer::Node::m_parent
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer4Node8m_parent',
        self._addressOf(value),
    )

  @m_child.SET
  def _setM_child(self, value: Node) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Node::m_child'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Node, NoneType)):
      raise TypeException('m_child', value, Node, NoneType)
    #  writes the data member Node * QSGBatchRenderer::Node::m_child
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer4Node7m_child', self._addressOf(value),
    )

  @m_next.SET
  def _setM_next(self, value: Node) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Node::m_next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Node, NoneType)):
      raise TypeException('m_next', value, Node, NoneType)
    #  writes the data member Node * QSGBatchRenderer::Node::m_next
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer4Node6m_next', self._addressOf(value),
    )

  @m_prev.SET
  def _setM_prev(self, value: Node) -> None:
    """
    Writes Qt's data member 'QSGBatchRenderer::Node *
    QSGBatchRenderer::Node::m_prev'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Node, NoneType)):
      raise TypeException('m_prev', value, Node, NoneType)
    #  writes the data member Node * QSGBatchRenderer::Node::m_prev
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer4Node6m_prev', self._addressOf(value),
    )

  @dirtyState.SET
  def _setDirtyState(self, value: QSGNode.DirtyState) -> None:
    """
    Writes Qt's data member 'QSGNode::DirtyState
    QSGBatchRenderer::Node::dirtyState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGNode.DirtyState):
      raise TypeException('dirtyState', value, QSGNode.DirtyState)
    #  writes the data member QSGNode::DirtyState
    #      QSGBatchRenderer::Node::dirtyState
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer4Node10dirtyState', value.value,
    )

  @isOpaque.SET
  def _setIsOpaque(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Node::isOpaque'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isOpaque', value, int)
    #  writes the data member uint QSGBatchRenderer::Node::isOpaque
    self.uglySide.call('ritual_set_16QSGBatchRenderer4Node8isOpaque', value)

  @isBatchRoot.SET
  def _setIsBatchRoot(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Node::isBatchRoot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isBatchRoot', value, int)
    #  writes the data member uint QSGBatchRenderer::Node::isBatchRoot
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer4Node11isBatchRoot', value,
    )

  @becameBatchRoot.SET
  def _setBecameBatchRoot(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGBatchRenderer::Node::becameBatchRoot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('becameBatchRoot', value, int)
    #  writes the data member uint QSGBatchRenderer::Node::becameBatchRoot
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer4Node15becameBatchRoot', value,
    )

  @overload(THIS)
  @overload(NoneType)
  def setParent(self, p: Optional[Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Node::setParent(Node *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#setParent

    Parameters
    ----------

    p : Optional[Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Node::setParent(Node *p)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer4Node9setParentEPS0_',
        self._addressOf(p),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Node:
    """
    Gives a new QSGBatchRenderer::Node made by Qt's copy constructor: a C++
    QSGBatchRenderer::Node of its own, which Python owns, holding what this
    one holds.
    """
    return Node(self)

  def __deepcopy__(self, memo: dict) -> Node:
    """As '__copy__': C++ copies a QSGBatchRenderer::Node whole."""
    return Node(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Node::Node()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#Node
    """
    #  QSGBatchRenderer::Node::Node()
    self._noteCreation(Node, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer4NodeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Node) -> None:
    """
    Notes what was given, for Qt's 'QSGBatchRenderer::Node::Node(const
    QSGBatchRenderer::Node &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#Node

    Parameters
    ----------

    other : Node
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::Node, which
      stays Python's own.
    """
    #  QSGBatchRenderer::Node::Node(const QSGBatchRenderer::Node &other)
    self._noteCreation(Node, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer4NodeC1ERKS0_',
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

  @overload(THIS)
  @overload(NoneType)
  def append(self, child: Optional[Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Node::append(Node *child)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#append

    Parameters
    ----------

    child : Optional[Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Node::append(Node *child)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer4Node6appendEPS0_',
        self._addressOf(child),
    )

  @overload(THIS)
  @overload(NoneType)
  def remove(self, child: Optional[Node]) -> None:
    """
    Calls Qt's 'void QSGBatchRenderer::Node::remove(Node *child)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbatchrenderer-node.html#remove

    Parameters
    ----------

    child : Optional[Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBatchRenderer::Node::remove(Node *child)
    self.uglySide.call(
        'ritual_ZN16QSGBatchRenderer4Node6removeEPS0_',
        self._addressOf(child),
    )


#  Qt's 'QSet<QSGBatchRenderer::Node *>': the set of QSGBatchRenderer::Node,
#  which 'QSet[Node]' gives. It is made here, so that there is one as soon as
#  there can be a QSGBatchRenderer::Node.
QSet.createSpecialization(
    Node, 'address',
    make='ritual_qset_make_QSGBatchRenderer__Node_ptr',
    add='ritual_qset_add_QSGBatchRenderer__Node_ptr',
    size='ritual_qset_size_QSGBatchRenderer__Node_ptr',
    at='ritual_qset_at_QSGBatchRenderer__Node_ptr',
    drop='ritual_qset_drop_QSGBatchRenderer__Node_ptr',
)
