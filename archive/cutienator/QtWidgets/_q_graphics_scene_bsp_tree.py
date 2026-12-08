"""
QGraphicsSceneBspTree binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsscene_bsp_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGraphicsSceneBspTree to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QRectF
  from . import QGraphicsItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsItem = WAIT['QGraphicsItem']
  QRectF = WAIT['QRectF']


class QGraphicsSceneBspTree(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGraphicsSceneBspTree: a plain Python object standing
  in front of one C++ QGraphicsSceneBspTree.

  C++ hands a QGraphicsSceneBspTree around as a copy, so every C++
  QGraphicsSceneBspTree behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGraphicsSceneBspTree that has a ritual and that
  Python can call so far, 8 names in all: 'initialize', 'clear',
  'removeItems', 'leafCount', 'firstChildIndex', 'parentIndex', 'debug',
  'rectForIndex'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QGraphicsSceneBspTree that Python can read are
  attributes, 4 in all: 'nodes', 'leaves', 'leafCnt', 'rect'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphicsSceneBspTree::~QGraphicsSceneBspTree()': the destructor:
    Python removes its C++ QGraphicsSceneBspTree by it, and has no other use
    for it.

  What has no ritual
  ------------------

  4 of the 16 functions Qt declares: 3 leans on 'void QGraphicsSceneBspTree;
  1 a template.

  What to expect
  --------------

  - The C++ QGraphicsSceneBspTree is created at the first use, not by
    'QGraphicsSceneBspTree(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphicsSceneBspTree back gives a copy the ritual
    made for Python, in a new cute QGraphicsSceneBspTree.
  - Each name of Qt's QGraphicsSceneBspTree that has no cute function yet,
    'climbTree', 'insertItem', 'items', 'removeItem', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QGraphicsSceneBspTree, each a class in here
  #  as in C++.

  class Node(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphicsSceneBspTree::Node: a plain Python object
    standing in front of one C++ QGraphicsSceneBspTree::Node.

    C++ hands a QGraphicsSceneBspTree::Node around as a copy, so every C++
    QGraphicsSceneBspTree::Node behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QGraphicsSceneBspTree::Node yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QGraphicsSceneBspTree::Node that Python can read are attributes, 1 in
    all: 'type'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGraphicsSceneBspTree::Node::~Node()': the destructor: Python
      removes its C++ QGraphicsSceneBspTree::Node by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QGraphicsSceneBspTree::Node is created at the first use, not by
      'QGraphicsSceneBspTree::Node(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphicsSceneBspTree::Node back gives a copy the
      ritual made for Python, in a new cute QGraphicsSceneBspTree::Node.
    """

    #  The enums Qt writes inside QGraphicsSceneBspTree::Node, each a class
    #  in here as in C++, and the names Qt has for the combinations of its
    #  flags enums.

    class Type(CuteNum):
      """
      The enum 'QGraphicsSceneBspTree::Node::Type' of Qt, with the 3 names Qt
      gives in it.
      """

      Horizontal = Kee[int](0)
      Vertical = Kee[int](1)
      Leaf = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphicsSceneBspTree::Node'

    #  Qt's '~QGraphicsSceneBspTree::Node()'. Naming it makes this a value
    #  class: Python owns every C++ QGraphicsSceneBspTree::Node behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QGraphicsSceneBspTree4NodeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGraphicsSceneBspTree::Node, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    type = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QGraphicsSceneBspTree::Node::Type
      QGraphicsSceneBspTree::Node::type'.
      """
      #  reads the data member Type QGraphicsSceneBspTree::Node::type
      return QGraphicsSceneBspTree.Node.Type(self.uglySide.call(
          'ritual_get_21QGraphicsSceneBspTree4Node4type',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QGraphicsSceneBspTree::Node::Type
      QGraphicsSceneBspTree::Node::type'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, QGraphicsSceneBspTree.Node.Type):
        raise TypeException('type', value, QGraphicsSceneBspTree.Node.Type)
      #  writes the data member Type QGraphicsSceneBspTree::Node::type
      self.uglySide.call(
          'ritual_set_21QGraphicsSceneBspTree4Node4type', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Node:
      """
      Gives a new QGraphicsSceneBspTree::Node made by Qt's copy constructor:
      a C++ QGraphicsSceneBspTree::Node of its own, which Python owns,
      holding what this one holds.
      """
      return QGraphicsSceneBspTree.Node(self)

    def __deepcopy__(self, memo: dict) -> Node:
      """As '__copy__': C++ copies a QGraphicsSceneBspTree::Node whole."""
      return QGraphicsSceneBspTree.Node(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QGraphicsSceneBspTree::Node::Node()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsscenebsptree-node.html#Node
      """
      #  QGraphicsSceneBspTree::Node::Node()
      self._noteCreation(
          QGraphicsSceneBspTree.Node, lambda: Rituals.callFrom(
              'QtWidgets', 'ritual_ZN21QGraphicsSceneBspTree4NodeC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGraphicsSceneBspTree.Node) -> None:
      """
      Notes what was given, for Qt's 'QGraphicsSceneBspTree::Node::Node(const
      QGraphicsSceneBspTree::Node &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsscenebsptree-node.html#Node

      Parameters
      ----------

      other : QGraphicsSceneBspTree.Node
        Passed on as a value: Qt reads the C++ QGraphicsSceneBspTree::Node,
        which stays Python's own.
      """
      #  QGraphicsSceneBspTree::Node::Node(const QGraphicsSceneBspTree::Node
      #      &other)
      self._noteCreation(
          QGraphicsSceneBspTree.Node, lambda: Rituals.callFrom(
              'QtWidgets', 'ritual_ZN21QGraphicsSceneBspTree4NodeC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QGraphicsSceneBspTree::Node>': the list of
  #  QGraphicsSceneBspTree::Node, which 'QList[Node]' gives. It is made here,
  #  so that there is one as soon as there can be a
  #  QGraphicsSceneBspTree::Node.
  QList.createSpecialization(
      Node, 'value',
      make='ritual_list_make_QGraphicsSceneBspTree__Node',
      add='ritual_list_add_QGraphicsSceneBspTree__Node',
      size='ritual_list_size_QGraphicsSceneBspTree__Node',
      at='ritual_list_at_QGraphicsSceneBspTree__Node',
      drop='ritual_list_drop_QGraphicsSceneBspTree__Node',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsSceneBspTree'

  #  Qt's '~QGraphicsSceneBspTree()'. Naming it makes this a value class:
  #  Python owns every C++ QGraphicsSceneBspTree behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QGraphicsSceneBspTreeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsSceneBspTree, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  nodes = Field()
  leaves = Field()
  leafCnt = Field()
  rect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nodes.GET
  def _getNodes(self) -> QList[Node]:
    """
    Reads Qt's data member 'QList<QGraphicsSceneBspTree::Node>
    QGraphicsSceneBspTree::nodes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphicsSceneBspTree. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Node> QGraphicsSceneBspTree::nodes
    address = self.uglySide.call('ritual_get_21QGraphicsSceneBspTree5nodes')
    return QList[QGraphicsSceneBspTree.Node]._cuteInside(address, self)

  @leaves.GET
  def _getLeaves(self) -> QList[QList[QGraphicsItem]]:
    """
    Reads Qt's data member 'QList<QList<QGraphicsItem *>>
    QGraphicsSceneBspTree::leaves' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphicsSceneBspTree. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QList<QGraphicsItem *>>
    #      QGraphicsSceneBspTree::leaves
    address = self.uglySide.call('ritual_get_21QGraphicsSceneBspTree6leaves')
    from . import QGraphicsItem
    return QList[QList[QGraphicsItem]]._cuteInside(address, self)

  @leafCnt.GET
  def _getLeafCnt(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsSceneBspTree::leafCnt'.
    """
    #  reads the data member int QGraphicsSceneBspTree::leafCnt
    return self.uglySide.call('ritual_get_21QGraphicsSceneBspTree7leafCnt')

  @rect.GET
  def _getRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGraphicsSceneBspTree::rect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphicsSceneBspTree. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRectF QGraphicsSceneBspTree::rect
    address = self.uglySide.call('ritual_get_21QGraphicsSceneBspTree4rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  def leafCount(self) -> int:
    """
    Calls Qt's 'int QGraphicsSceneBspTree::leafCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#leafCount
    """
    #  int QGraphicsSceneBspTree::leafCount() const
    return self.uglySide.call(
        'ritual_ZNK21QGraphicsSceneBspTree9leafCountEv',
    )

  @overload(int)
  def firstChildIndex(self, index: int) -> int:
    """
    Calls Qt's 'int QGraphicsSceneBspTree::firstChildIndex(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#firstChildIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QGraphicsSceneBspTree::firstChildIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK21QGraphicsSceneBspTree15firstChildIndexEi', index,
    )

  @overload(int)
  def parentIndex(self, index: int) -> int:
    """
    Calls Qt's 'int QGraphicsSceneBspTree::parentIndex(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#parentIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QGraphicsSceneBspTree::parentIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK21QGraphicsSceneBspTree11parentIndexEi', index,
    )

  @overload(int)
  def debug(self, index: int) -> str:
    """
    Calls Qt's 'QString QGraphicsSceneBspTree::debug(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#debug

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGraphicsSceneBspTree::debug(int index) const
    return self.uglySide.call(
        'ritual_ZNK21QGraphicsSceneBspTree5debugEi', index,
    )

  @overload(int)
  def rectForIndex(self, index: int) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsSceneBspTree::rectForIndex(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#rectForIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsSceneBspTree::rectForIndex(int index) const
    address = self.uglySide.call(
        'ritual_ZNK21QGraphicsSceneBspTree12rectForIndexEi', index,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nodes.SET
  def _setNodes(self, value: QList[Node]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsSceneBspTree::Node>
    QGraphicsSceneBspTree::nodes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsSceneBspTree.Node](value)
    if not isinstance(value, QList[QGraphicsSceneBspTree.Node]):
      raise TypeException('nodes', value, QList[QGraphicsSceneBspTree.Node])
    #  writes the data member QList<Node> QGraphicsSceneBspTree::nodes
    self.uglySide.call(
        'ritual_set_21QGraphicsSceneBspTree5nodes', self._valueOf(value),
    )

  @leaves.SET
  def _setLeaves(self, value: QList[QList[QGraphicsItem]]) -> None:
    """
    Writes Qt's data member 'QList<QList<QGraphicsItem *>>
    QGraphicsSceneBspTree::leaves'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if isinstance(value, (list, tuple)):
      value = QList[QList[QGraphicsItem]](value)
    if not isinstance(value, QList[QList[QGraphicsItem]]):
      raise TypeException('leaves', value, QList[QList[QGraphicsItem]])
    #  writes the data member QList<QList<QGraphicsItem *>>
    #      QGraphicsSceneBspTree::leaves
    self.uglySide.call(
        'ritual_set_21QGraphicsSceneBspTree6leaves', self._valueOf(value),
    )

  @leafCnt.SET
  def _setLeafCnt(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsSceneBspTree::leafCnt'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('leafCnt', value, int)
    #  writes the data member int QGraphicsSceneBspTree::leafCnt
    self.uglySide.call('ritual_set_21QGraphicsSceneBspTree7leafCnt', value)

  @rect.SET
  def _setRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGraphicsSceneBspTree::rect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('rect', value, QRectF)
    #  writes the data member QRectF QGraphicsSceneBspTree::rect
    self.uglySide.call(
        'ritual_set_21QGraphicsSceneBspTree4rect', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphicsSceneBspTree:
    """
    Gives a new QGraphicsSceneBspTree made by Qt's copy constructor: a C++
    QGraphicsSceneBspTree of its own, which Python owns, holding what this
    one holds.
    """
    return QGraphicsSceneBspTree(self)

  def __deepcopy__(self, memo: dict) -> QGraphicsSceneBspTree:
    """As '__copy__': C++ copies a QGraphicsSceneBspTree whole."""
    return QGraphicsSceneBspTree(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsSceneBspTree::QGraphicsSceneBspTree()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#QGraphicsSceneBspTree
    """
    #  QGraphicsSceneBspTree::QGraphicsSceneBspTree()
    self._noteCreation(QGraphicsSceneBspTree, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QGraphicsSceneBspTreeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGraphicsSceneBspTree) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsSceneBspTree::QGraphicsSceneBspTree(const QGraphicsSceneBspTree
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#QGraphicsSceneBspTree

    Parameters
    ----------

    other : QGraphicsSceneBspTree
      Passed on as a value: Qt reads the C++ QGraphicsSceneBspTree, which
      stays Python's own.
    """
    #  QGraphicsSceneBspTree::QGraphicsSceneBspTree(const
    #      QGraphicsSceneBspTree &other)
    self._noteCreation(QGraphicsSceneBspTree, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN21QGraphicsSceneBspTreeC1ERKS_',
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

  @overload(QRectF, int)
  def initialize(self, rect: QRectF, depth: int) -> None:
    """
    Calls Qt's 'void QGraphicsSceneBspTree::initialize(const QRectF &rect,
    int depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#initialize

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    depth : int
      Passed on as it is.
    """
    #  void QGraphicsSceneBspTree::initialize(const QRectF &rect, int depth)
    self.uglySide.call(
        'ritual_ZN21QGraphicsSceneBspTree10initializeERK6QRectFi',
        self._valueOf(rect), depth,
    )

  @overload(QRectF, int, int)
  def initialize(self, rect: QRectF, depth: int, index: int) -> None:
    """
    Calls Qt's 'void QGraphicsSceneBspTree::initialize(const QRectF &rect,
    int depth, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#initialize

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    depth : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QGraphicsSceneBspTree::initialize(const QRectF &rect, int depth,
    #      int index)
    self.uglySide.call(
        'ritual_ZN21QGraphicsSceneBspTree10initializeERK6QRectFii',
        self._valueOf(rect), depth, index,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QGraphicsSceneBspTree::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#clear
    """
    #  void QGraphicsSceneBspTree::clear()
    self.uglySide.call('ritual_ZN21QGraphicsSceneBspTree5clearEv')

  @overload(QSet[QGraphicsItem])
  def removeItems(self, items: QSet[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsSceneBspTree::removeItems(const
    QSet<QGraphicsItem *> &items)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsscenebsptree.html#removeItems

    Parameters
    ----------

    items : QSet[QGraphicsItem]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QGraphicsSceneBspTree::removeItems(const QSet<QGraphicsItem *>
    #      &items)
    self.uglySide.call(
        'ritual_ZN21QGraphicsSceneBspTree11removeItemsERK4QSetIP13QGraphics'
        'ItemE',
        self._valueOf(items),
    )

  @staticmethod
  def climbTree(*__, **_) -> Never:
    """
    Qt's 'QGraphicsSceneBspTree::climbTree': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTree.climbTree' has no cute function yet. Qt's "
        "'QGraphicsSceneBspTree::climbTree': a template: a pattern and no "
        "single function.")

  @staticmethod
  def insertItem(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsSceneBspTree::insertItem(QGraphicsItem *item, const
    QRectF &rect)': leans on 'void
    QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::insertItem(
    QGraphicsItem*, QRectF
    const&)::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree::
    insertItem(QGraphicsItem*, QRectF
    const&)::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTree.insertItem' has no cute function yet. Qt's "
        "'void QGraphicsSceneBspTree::insertItem(QGraphicsItem *item, const "
        "QRectF &rect)': leans on 'void "
        "QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::insertItem("
        "QGraphicsItem*, QRectF "
        "const&)::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree:"
        ":insertItem(QGraphicsItem*, QRectF "
        "const&)::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def items(*__, **_) -> Never:
    """
    Qt's 'QList<QGraphicsItem *> QGraphicsSceneBspTree::items(const QRectF
    &rect, bool onlyTopLevelItems) const': leans on 'void
    QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::items(QRectF
    const&, bool)
    const::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree::items(
    QRectF const&, bool) const::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF
    const&, int) const', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTree.items' has no cute function yet. Qt's "
        "'QList<QGraphicsItem *> QGraphicsSceneBspTree::items(const QRectF "
        "&rect, bool onlyTopLevelItems) const': leans on 'void "
        "QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::items(QRect"
        "F const&, bool) "
        "const::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree::i"
        "tems(QRectF const&, bool) "
        "const::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def removeItem(*__, **_) -> Never:
    """
    Qt's 'void QGraphicsSceneBspTree::removeItem(QGraphicsItem *item, const
    QRectF &rect)': leans on 'void
    QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::removeItem(
    QGraphicsItem*, QRectF
    const&)::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree::
    removeItem(QGraphicsItem*, QRectF
    const&)::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGraphicsSceneBspTree.removeItem' has no cute function yet. Qt's "
        "'void QGraphicsSceneBspTree::removeItem(QGraphicsItem *item, const "
        "QRectF &rect)': leans on 'void "
        "QGraphicsSceneBspTree::climbTree<QGraphicsSceneBspTree::removeItem("
        "QGraphicsItem*, QRectF "
        "const&)::{lambda(QList<QGraphicsItem*>*)#1}>(QGraphicsSceneBspTree:"
        ":removeItem(QGraphicsItem*, QRectF "
        "const&)::{lambda(QList<QGraphicsItem*>*)#1}&&, QRectF const&, int) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
