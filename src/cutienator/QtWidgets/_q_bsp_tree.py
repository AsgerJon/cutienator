"""
QBspTree binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qbsptree_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QBspTree to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRect
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBspTree(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBspTree: a plain Python object standing in front of
  one C++ QBspTree.

  C++ hands a QBspTree around as a copy, so every C++ QBspTree behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBspTree that has a ritual and that Python can call
  so far, 10 names in all: 'create', 'destroy', 'climbTree', 'leafCount',
  'insertLeaf', 'removeLeaf', 'parentIndex', 'firstChildIndex', 'insert',
  'remove'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QBspTree that Python can read are attributes, 3 in all:
  'depth', 'visited', 'nodes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QBspTree::init(const QRect &area, NodeType type)': names the
    enum 'QBspTree::Node::Type', whose class cannot be named here.
  - Qt's 'QList<int> &QBspTree::leaf(int i)': gives 'QList<int>', which has
    no cute class yet.
  - Qt's 'void QBspTree::init(const QRect &area, int depth, NodeType type,
    int index)': names the enum 'QBspTree::Node::Type', whose class cannot be
    named here.
  - Qt's 'QBspTree::~QBspTree()': the destructor: Python removes its C++
    QBspTree by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QBspTree is created at the first use, not by 'QBspTree(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBspTree back gives a copy the ritual made for
    Python, in a new cute QBspTree.
  - Each name of Qt's QBspTree that has no cute function yet, 'init', 'leaf',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The classes Qt writes inside QBspTree, each a class in here as in C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QBspTree::Data: a plain Python object standing in
    front of one C++ QBspTree::Data.

    C++ hands a QBspTree::Data around as a copy, so every C++ QBspTree::Data
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QBspTree::Data yet. It can be made from Python, in 3
    ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QBspTree::Data::~Data()': the destructor: Python removes its C++
      QBspTree::Data by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QBspTree::Data is created at the first use, not by
      'QBspTree::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QBspTree::Data back gives a copy the ritual made
      for Python, in a new cute QBspTree::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QBspTree::Data'

    #  What C++ makes a QBspTree::Data of, unasked, where a QBspTree::Data is
    #  taken: the one argument of each constructor Qt does not declare
    #  'explicit'. A call given one of these where a QBspTree::Data is taken
    #  makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('int',)

    #  Qt's '~QBspTree::Data()'. Naming it makes this a value class: Python
    #  owns every C++ QBspTree::Data behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN8QBspTree4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Data:
      """
      Gives a new QBspTree::Data made by Qt's copy constructor: a C++
      QBspTree::Data of its own, which Python owns, holding what this one
      holds.
      """
      return QBspTree.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QBspTree::Data whole."""
      return QBspTree.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def __init__(self, n: int) -> None:
      """
      Notes what was given, for Qt's 'QBspTree::Data::Data(int n)', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbsptree-data.html#Data

      Parameters
      ----------

      n : int
        Passed on as it is.
      """
      #  QBspTree::Data::Data(int n)
      self._noteCreation(QBspTree.Data, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN8QBspTree4DataC1Ei', n,
      ))

    @overload(THIS)
    def __init__(self, other: QBspTree.Data) -> None:
      """
      Notes what was given, for Qt's 'QBspTree::Data::Data(const
      QBspTree::Data &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbsptree-data.html#Data

      Parameters
      ----------

      other : QBspTree.Data
        Passed on as a value: Qt reads the C++ QBspTree::Data, which stays
        Python's own.
      """
      #  QBspTree::Data::Data(const QBspTree::Data &other)
      self._noteCreation(QBspTree.Data, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN8QBspTree4DataC1ERKS0_',
          self._valueOf(other),
      ))

    @overload(object)
    def __init__(self, p: object) -> None:
      """
      Notes what was given, for Qt's 'QBspTree::Data::Data(void *p)', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbsptree-data.html#Data

      Parameters
      ----------

      p : object
        Memory Qt writes: a writable object with the buffer protocol, as a
        bytearray, a writable memoryview or an array.array, as large as Qt
        needs: Python cannot know how much Qt writes there. Qt is handed
        where it begins. An int is taken as an address and passed on as it
        is, and None as no address.
      """
      #  QBspTree::Data::Data(void *p)
      p = self._memoryOf(p, None, True)
      self._noteCreation(QBspTree.Data, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN8QBspTree4DataC1EPv', p[0],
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

  class Node(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QBspTree::Node: a plain Python object standing in
    front of one C++ QBspTree::Node.

    C++ hands a QBspTree::Node around as a copy, so every C++ QBspTree::Node
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QBspTree::Node yet. It can be made from Python, in 2
    ways; see '__init__'. The data members of Qt's QBspTree::Node that Python
    can read are attributes, 2 in all: 'pos', 'type'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QBspTree::Node::~Node()': the destructor: Python removes its C++
      QBspTree::Node by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QBspTree::Node is created at the first use, not by
      'QBspTree::Node(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QBspTree::Node back gives a copy the ritual made
      for Python, in a new cute QBspTree::Node.
    """

    #  The enums Qt writes inside QBspTree::Node, each a class in here as in
    #  C++, and the names Qt has for the combinations of its flags enums.

    class Type(CuteNum):
      """
      The enum 'QBspTree::Node::Type' of Qt, with the 4 names Qt gives in it.
      """

      NULL = Kee[int](0)
      VerticalPlane = Kee[int](1)
      HorizontalPlane = Kee[int](2)
      Both = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QBspTree::Node'

    #  Qt's '~QBspTree::Node()'. Naming it makes this a value class: Python
    #  owns every C++ QBspTree::Node behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN8QBspTree4NodeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QBspTree::Node, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    pos = Field()
    type = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pos.GET
    def _getPos(self) -> int:
      """
      Reads Qt's data member 'int QBspTree::Node::pos'.
      """
      #  reads the data member int QBspTree::Node::pos
      return self.uglySide.call('ritual_get_8QBspTree4Node3pos')

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QBspTree::Node::Type QBspTree::Node::type'.
      """
      #  reads the data member Type QBspTree::Node::type
      return QBspTree.Node.Type(self.uglySide.call(
          'ritual_get_8QBspTree4Node4type',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pos.SET
    def _setPos(self, value: int) -> None:
      """
      Writes Qt's data member 'int QBspTree::Node::pos'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pos', value, int)
      #  writes the data member int QBspTree::Node::pos
      self.uglySide.call('ritual_set_8QBspTree4Node3pos', value)

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QBspTree::Node::Type QBspTree::Node::type'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QBspTree.Node.Type):
        raise TypeException('type', value, QBspTree.Node.Type)
      #  writes the data member Type QBspTree::Node::type
      self.uglySide.call('ritual_set_8QBspTree4Node4type', value.value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Node:
      """
      Gives a new QBspTree::Node made by Qt's copy constructor: a C++
      QBspTree::Node of its own, which Python owns, holding what this one
      holds.
      """
      return QBspTree.Node(self)

    def __deepcopy__(self, memo: dict) -> Node:
      """As '__copy__': C++ copies a QBspTree::Node whole."""
      return QBspTree.Node(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QBspTree::Node::Node()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbsptree-node.html#Node
      """
      #  QBspTree::Node::Node()
      self._noteCreation(QBspTree.Node, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN8QBspTree4NodeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QBspTree.Node) -> None:
      """
      Notes what was given, for Qt's 'QBspTree::Node::Node(const
      QBspTree::Node &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qbsptree-node.html#Node

      Parameters
      ----------

      other : QBspTree.Node
        Passed on as a value: Qt reads the C++ QBspTree::Node, which stays
        Python's own.
      """
      #  QBspTree::Node::Node(const QBspTree::Node &other)
      self._noteCreation(QBspTree.Node, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN8QBspTree4NodeC1ERKS0_',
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

  #  Qt's 'QList<QBspTree::Node>': the list of QBspTree::Node, which
  #  'QList[Node]' gives. It is made here, so that there is one as soon as
  #  there can be a QBspTree::Node.
  QList.createSpecialization(
      Node, 'value',
      make='ritual_list_make_QBspTree__Node',
      add='ritual_list_add_QBspTree__Node',
      size='ritual_list_size_QBspTree__Node',
      at='ritual_list_at_QBspTree__Node',
      drop='ritual_list_drop_QBspTree__Node',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QList[int], QRect, int, Data)
  def insert(
      leaf: QList[int],
      area: QRect,
      visited: int,
      data: Data,
  ) -> QList[int]:
    """
    Calls Qt's 'void QBspTree::insert(QList<int> &leaf, const QRect &area,
    uint visited, QBspTreeData data)'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#insert

    Parameters
    ----------

    leaf : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    visited : int
      Passed on as it is.

    data : Data
      Passed on as a value: Qt reads the C++ QBspTree::Data, which stays
      Python's own.

    Returns
    -------

    QList[int]
      What Qt left in 'leaf', in that order.
    """
    #  void QBspTree::insert(QList<int> &leaf, const QRect &area, uint
    #      visited, QBspTreeData data)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN8QBspTree6insertER5QListIiERK5QRectjNS_4DataE',
        CuteMixin._valueOf(leaf), CuteMixin._valueOf(area), visited,
        CuteMixin._valueOf(data),
    )
    return leaf

  @staticmethod
  @overload(QList[int], QRect, int, Data)
  def remove(
      leaf: QList[int],
      area: QRect,
      visited: int,
      data: Data,
  ) -> QList[int]:
    """
    Calls Qt's 'void QBspTree::remove(QList<int> &leaf, const QRect &area,
    uint visited, QBspTreeData data)'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#remove

    Parameters
    ----------

    leaf : QList[int]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    visited : int
      Passed on as it is.

    data : Data
      Passed on as a value: Qt reads the C++ QBspTree::Data, which stays
      Python's own.

    Returns
    -------

    QList[int]
      What Qt left in 'leaf', in that order.
    """
    #  void QBspTree::remove(QList<int> &leaf, const QRect &area, uint
    #      visited, QBspTreeData data)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN8QBspTree6removeER5QListIiERK5QRectjNS_4DataE',
        CuteMixin._valueOf(leaf), CuteMixin._valueOf(area), visited,
        CuteMixin._valueOf(data),
    )
    return leaf

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBspTree'

  #  Qt's '~QBspTree()'. Naming it makes this a value class: Python owns
  #  every C++ QBspTree behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QBspTreeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBspTree, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  depth = Field()
  visited = Field()
  nodes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @depth.GET
  def _getDepth(self) -> int:
    """
    Reads Qt's data member 'uint QBspTree::depth'.
    """
    #  reads the data member uint QBspTree::depth
    return self.uglySide.call('ritual_get_8QBspTree5depth')

  @visited.GET
  def _getVisited(self) -> int:
    """
    Reads Qt's data member 'uint QBspTree::visited'.
    """
    #  reads the data member uint QBspTree::visited
    return self.uglySide.call('ritual_get_8QBspTree7visited')

  @nodes.GET
  def _getNodes(self) -> QList[Node]:
    """
    Reads Qt's data member 'QList<QBspTree::Node> QBspTree::nodes' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QBspTree. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Node> QBspTree::nodes
    address = self.uglySide.call('ritual_get_8QBspTree5nodes')
    return QList[QBspTree.Node]._cuteInside(address, self)

  def leafCount(self) -> int:
    """
    Calls Qt's 'int QBspTree::leafCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#leafCount
    """
    #  int QBspTree::leafCount() const
    return self.uglySide.call('ritual_ZNK8QBspTree9leafCountEv')

  @overload(int)
  def parentIndex(self, i: int) -> int:
    """
    Calls Qt's 'int QBspTree::parentIndex(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#parentIndex

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QBspTree::parentIndex(int i) const
    return self.uglySide.call('ritual_ZNK8QBspTree11parentIndexEi', i)

  @overload(int)
  def firstChildIndex(self, i: int) -> int:
    """
    Calls Qt's 'int QBspTree::firstChildIndex(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#firstChildIndex

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QBspTree::firstChildIndex(int i) const
    return self.uglySide.call('ritual_ZNK8QBspTree15firstChildIndexEi', i)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @depth.SET
  def _setDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QBspTree::depth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('depth', value, int)
    #  writes the data member uint QBspTree::depth
    self.uglySide.call('ritual_set_8QBspTree5depth', value)

  @visited.SET
  def _setVisited(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QBspTree::visited'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('visited', value, int)
    #  writes the data member uint QBspTree::visited
    self.uglySide.call('ritual_set_8QBspTree7visited', value)

  @nodes.SET
  def _setNodes(self, value: QList[Node]) -> None:
    """
    Writes Qt's data member 'QList<QBspTree::Node> QBspTree::nodes'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QBspTree.Node](value)
    if not isinstance(value, QList[QBspTree.Node]):
      raise TypeException('nodes', value, QList[QBspTree.Node])
    #  writes the data member QList<Node> QBspTree::nodes
    self.uglySide.call('ritual_set_8QBspTree5nodes', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBspTree:
    """
    Gives a new QBspTree made by Qt's copy constructor: a C++ QBspTree of its
    own, which Python owns, holding what this one holds.
    """
    return QBspTree(self)

  def __deepcopy__(self, memo: dict) -> QBspTree:
    """As '__copy__': C++ copies a QBspTree whole."""
    return QBspTree(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBspTree::QBspTree()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#QBspTree
    """
    #  QBspTree::QBspTree()
    self._noteCreation(QBspTree, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN8QBspTreeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBspTree) -> None:
    """
    Notes what was given, for Qt's 'QBspTree::QBspTree(const QBspTree
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#QBspTree

    Parameters
    ----------

    other : QBspTree
      Passed on as a value: Qt reads the C++ QBspTree, which stays Python's
      own.
    """
    #  QBspTree::QBspTree(const QBspTree &other)
    self._noteCreation(QBspTree, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN8QBspTreeC1ERKS_', self._valueOf(other),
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

  @overload(int)
  @overload(int, int)
  def create(self, n: int, d: int = -1) -> None:
    """
    Calls Qt's 'void QBspTree::create(int n, int d)'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#create

    Parameters
    ----------

    n : int
      Passed on as it is.

    d : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  void QBspTree::create(int n, int d)
    self.uglySide.call('ritual_ZN8QBspTree6createEii', n, d)

  def destroy(self) -> None:
    """
    Calls Qt's 'void QBspTree::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#destroy
    """
    #  void QBspTree::destroy()
    self.uglySide.call('ritual_ZN8QBspTree7destroyEv')

  @overload(QRect, int, Data)
  @overload(QRect, NoneType, Data)
  def climbTree(
      self,
      rect: QRect,
      function: Optional[int],
      data: Data,
  ) -> None:
    """
    Calls Qt's 'void QBspTree::climbTree(const QRect &rect, callback
    *function, QBspTreeData data)'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#climbTree

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    function : Optional[int]
      The address of a 'QBspTree::callback', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    data : Data
      Passed on as a value: Qt reads the C++ QBspTree::Data, which stays
      Python's own.
    """
    #  void QBspTree::climbTree(const QRect &rect, callback *function,
    #      QBspTreeData data)
    self.uglySide.call(
        'ritual_ZN8QBspTree9climbTreeERK5QRectPFvR5QListIiES2_jNS_4DataEES6'
        '_',
        self._valueOf(rect), function, self._valueOf(data),
    )

  @overload(QRect, int, Data, int)
  @overload(QRect, NoneType, Data, int)
  def climbTree(
      self,
      rect: QRect,
      function: Optional[int],
      data: Data,
      index: int,
  ) -> None:
    """
    Calls Qt's 'void QBspTree::climbTree(const QRect &rect, callback
    *function, QBspTreeData data, int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#climbTree

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    function : Optional[int]
      The address of a 'QBspTree::callback', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    data : Data
      Passed on as a value: Qt reads the C++ QBspTree::Data, which stays
      Python's own.

    index : int
      Passed on as it is.
    """
    #  void QBspTree::climbTree(const QRect &rect, callback *function,
    #      QBspTreeData data, int index)
    self.uglySide.call(
        'ritual_ZN8QBspTree9climbTreeERK5QRectPFvR5QListIiES2_jNS_4DataEES6'
        '_i',
        self._valueOf(rect), function, self._valueOf(data), index,
    )

  @overload(QRect, int)
  def insertLeaf(self, r: QRect, i: int) -> None:
    """
    Calls Qt's 'void QBspTree::insertLeaf(const QRect &r, int i)'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#insertLeaf

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    i : int
      Passed on as it is.
    """
    #  void QBspTree::insertLeaf(const QRect &r, int i)
    self.uglySide.call(
        'ritual_ZN8QBspTree10insertLeafERK5QRecti', self._valueOf(r), i,
    )

  @overload(QRect, int)
  def removeLeaf(self, r: QRect, i: int) -> None:
    """
    Calls Qt's 'void QBspTree::removeLeaf(const QRect &r, int i)'.

    Qt's own words: https://doc.qt.io/qt-6/qbsptree.html#removeLeaf

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    i : int
      Passed on as it is.
    """
    #  void QBspTree::removeLeaf(const QRect &r, int i)
    self.uglySide.call(
        'ritual_ZN8QBspTree10removeLeafERK5QRecti', self._valueOf(r), i,
    )

  @staticmethod
  def init(*__, **_) -> Never:
    """
    - Qt's 'void QBspTree::init(const QRect &area, NodeType type)': names the
      enum 'QBspTree::Node::Type', whose class cannot be named here.
    - Qt's 'void QBspTree::init(const QRect &area, int depth, NodeType type,
      int index)': names the enum 'QBspTree::Node::Type', whose class cannot
      be named here.
    """
    raise NotImplementedError(
        "'QBspTree.init' has no cute function yet. Qt's 'void "
        "QBspTree::init(const QRect &area, NodeType type)': names the enum "
        "'QBspTree::Node::Type', whose class cannot be named here. Qt's "
        "'void QBspTree::init(const QRect &area, int depth, NodeType type, "
        "int index)': names the enum 'QBspTree::Node::Type', whose class "
        "cannot be named here.")

  @staticmethod
  def leaf(*__, **_) -> Never:
    """
    Qt's 'QList<int> &QBspTree::leaf(int i)': gives 'QList<int>', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QBspTree.leaf' has no cute function yet. Qt's 'QList<int> "
        "&QBspTree::leaf(int i)': gives 'QList<int>', which has no cute "
        "class yet.")
