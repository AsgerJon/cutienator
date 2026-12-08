"""
QSSGMeshBVHNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgmeshbvh_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGMeshBVHNode to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSSGMeshBVH

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGMeshBVHNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGMeshBVHNode: a plain Python object standing in
  front of one C++ QSSGMeshBVHNode.

  C++ hands a QSSGMeshBVHNode around as a copy, so every C++ QSSGMeshBVHNode
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGMeshBVHNode yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSSGMeshBVHNode that Python
  can read are attributes, 5 in all: 'left', 'right', 'boundingData',
  'offset', 'count'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGMeshBVHNode::~QSSGMeshBVHNode()': the destructor: Python
    removes its C++ QSSGMeshBVHNode by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGMeshBVHNode is created at the first use, not by
    'QSSGMeshBVHNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGMeshBVHNode back gives a copy the ritual made for
    Python, in a new cute QSSGMeshBVHNode.
  """

  #  The enums Qt writes inside QSSGMeshBVHNode, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class FallbackIndex(CuteNum, scoped=True):
    """
    The enum 'QSSGMeshBVHNode::FallbackIndex' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    InvalidRead = Kee[int](0)
    InvalidWrite = Kee[int](1)
    Count = Kee[int](2)

  #  The classes Qt writes inside QSSGMeshBVHNode, each a class in here as in
  #  C++.

  class Handle(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGMeshBVHNode::Handle: a plain Python object
    standing in front of one C++ QSSGMeshBVHNode::Handle.

    C++ hands a QSSGMeshBVHNode::Handle around as a copy, so every C++
    QSSGMeshBVHNode::Handle behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QSSGMeshBVHNode::Handle that has a ritual and that
    Python can call so far, 1 name in all: 'isNull'. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QSSGMeshBVHNode::Handle that Python can read are attributes, 2 in all:
    'm_owner', 'm_idx'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'const QSSGMeshBVHNode *QSSGMeshBVHNode::Handle::operator const
      QSSGMeshBVHNode *() const': an operator Python has no name for.
    - Qt's 'QSSGMeshBVHNode *QSSGMeshBVHNode::Handle::operator->() const': an
      operator Python has no name for.
    - Qt's 'QSSGMeshBVHNode::Handle::~Handle()': the destructor: Python
      removes its C++ QSSGMeshBVHNode::Handle by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGMeshBVHNode::Handle is created at the first use, not by
      'QSSGMeshBVHNode::Handle(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGMeshBVHNode::Handle back gives a copy the
      ritual made for Python, in a new cute QSSGMeshBVHNode::Handle.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QSSGMeshBVH = WAIT['QSSGMeshBVH']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGMeshBVHNode::Handle'

    #  Qt's '~QSSGMeshBVHNode::Handle()'. Naming it makes this a value class:
    #  Python owns every C++ QSSGMeshBVHNode::Handle behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QSSGMeshBVHNode6HandleD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGMeshBVHNode::Handle, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_owner = Field()
    m_idx = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_owner.GET
    def _getM_owner(self) -> Optional[QSSGMeshBVH]:
      """
      Reads Qt's data member 'QSSGMeshBVH *
      QSSGMeshBVHNode::Handle::m_owner'.
      """
      #  reads the data member QSSGMeshBVH * QSSGMeshBVHNode::Handle::m_owner
      address = self.uglySide.call(
          'ritual_get_15QSSGMeshBVHNode6Handle7m_owner',
      )
      from . import QSSGMeshBVH
      return QSSGMeshBVH._cuteAt(address)

    @m_idx.GET
    def _getM_idx(self) -> int:
      """
      Reads Qt's data member 'size_t QSSGMeshBVHNode::Handle::m_idx'.
      """
      #  reads the data member size_t QSSGMeshBVHNode::Handle::m_idx
      return self.uglySide.call('ritual_get_15QSSGMeshBVHNode6Handle5m_idx')

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool QSSGMeshBVHNode::Handle::isNull() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmeshbvhnode-handle.html#isNull
      """
      #  bool QSSGMeshBVHNode::Handle::isNull() const
      return self.uglySide.call(
          'ritual_ZNK15QSSGMeshBVHNode6Handle6isNullEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_owner.SET
    def _setM_owner(self, value: QSSGMeshBVH) -> None:
      """
      Writes Qt's data member 'QSSGMeshBVH *
      QSSGMeshBVHNode::Handle::m_owner'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QSSGMeshBVH
      if not isinstance(value, (QSSGMeshBVH, NoneType)):
        raise TypeException('m_owner', value, QSSGMeshBVH, NoneType)
      #  writes the data member QSSGMeshBVH *
      #      QSSGMeshBVHNode::Handle::m_owner
      self.uglySide.call(
          'ritual_set_15QSSGMeshBVHNode6Handle7m_owner',
          self._addressOf(value),
      )

    @m_idx.SET
    def _setM_idx(self, value: int) -> None:
      """
      Writes Qt's data member 'size_t QSSGMeshBVHNode::Handle::m_idx'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_idx', value, int)
      #  writes the data member size_t QSSGMeshBVHNode::Handle::m_idx
      self.uglySide.call('ritual_set_15QSSGMeshBVHNode6Handle5m_idx', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Handle:
      """
      Gives a new QSSGMeshBVHNode::Handle made by Qt's copy constructor: a
      C++ QSSGMeshBVHNode::Handle of its own, which Python owns, holding what
      this one holds.
      """
      return QSSGMeshBVHNode.Handle(self)

    def __deepcopy__(self, memo: dict) -> Handle:
      """As '__copy__': C++ copies a QSSGMeshBVHNode::Handle whole."""
      return QSSGMeshBVHNode.Handle(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGMeshBVHNode::Handle::Handle()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmeshbvhnode-handle.html#Handle
      """
      #  QSSGMeshBVHNode::Handle::Handle()
      self._noteCreation(QSSGMeshBVHNode.Handle, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN15QSSGMeshBVHNode6HandleC1Ev',
      ))

    @overload(QSSGMeshBVH, int)
    @overload(NoneType, int)
    def __init__(self, owner: Optional[QSSGMeshBVH], idx: int) -> None:
      """
      Notes what was given, for Qt's
      'QSSGMeshBVHNode::Handle::Handle(QSSGMeshBVH *owner, size_t idx)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmeshbvhnode-handle.html#Handle

      Parameters
      ----------

      owner : Optional[QSSGMeshBVH]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      idx : int
        Passed on as it is.
      """
      #  QSSGMeshBVHNode::Handle::Handle(QSSGMeshBVH *owner, size_t idx)
      self._noteCreation(QSSGMeshBVHNode.Handle, lambda: Rituals.callFrom(
          'QtQuick3DUtils',
          'ritual_ZN15QSSGMeshBVHNode6HandleC1EP11QSSGMeshBVHm',
          self._addressOf(owner), idx,
      ))

    @overload(THIS)
    def __init__(self, other: QSSGMeshBVHNode.Handle) -> None:
      """
      Notes what was given, for Qt's 'QSSGMeshBVHNode::Handle::Handle(const
      QSSGMeshBVHNode::Handle &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgmeshbvhnode-handle.html#Handle

      Parameters
      ----------

      other : QSSGMeshBVHNode.Handle
        Passed on as a value: Qt reads the C++ QSSGMeshBVHNode::Handle, which
        stays Python's own.
      """
      #  QSSGMeshBVHNode::Handle::Handle(const QSSGMeshBVHNode::Handle
      #      &other)
      self._noteCreation(QSSGMeshBVHNode.Handle, lambda: Rituals.callFrom(
          'QtQuick3DUtils', 'ritual_ZN15QSSGMeshBVHNode6HandleC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGMeshBVHNode'

  #  Qt's '~QSSGMeshBVHNode()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGMeshBVHNode behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QSSGMeshBVHNodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGMeshBVHNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  left = Field()
  right = Field()
  boundingData = Field()
  offset = Field()
  count = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.GET
  def _getLeft(self) -> Handle:
    """
    Reads Qt's data member 'QSSGMeshBVHNode::Handle QSSGMeshBVHNode::left' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHNode. It keeps this object alive while
    it is held.
    """
    #  reads the data member Handle QSSGMeshBVHNode::left
    address = self.uglySide.call('ritual_get_15QSSGMeshBVHNode4left')
    return QSSGMeshBVHNode.Handle._cuteInside(address, self)

  @right.GET
  def _getRight(self) -> Handle:
    """
    Reads Qt's data member 'QSSGMeshBVHNode::Handle QSSGMeshBVHNode::right'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHNode. It keeps this object alive while
    it is held.
    """
    #  reads the data member Handle QSSGMeshBVHNode::right
    address = self.uglySide.call('ritual_get_15QSSGMeshBVHNode5right')
    return QSSGMeshBVHNode.Handle._cuteInside(address, self)

  @boundingData.GET
  def _getBoundingData(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'QSSGBounds3 QSSGMeshBVHNode::boundingData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGMeshBVHNode. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGBounds3 QSSGMeshBVHNode::boundingData
    address = self.uglySide.call(
        'ritual_get_15QSSGMeshBVHNode12boundingData',
    )
    from . import QSSGBounds3
    return QSSGBounds3._cuteInside(address, self)

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'int QSSGMeshBVHNode::offset'.
    """
    #  reads the data member int QSSGMeshBVHNode::offset
    return self.uglySide.call('ritual_get_15QSSGMeshBVHNode6offset')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGMeshBVHNode::count'.
    """
    #  reads the data member int QSSGMeshBVHNode::count
    return self.uglySide.call('ritual_get_15QSSGMeshBVHNode5count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.SET
  def _setLeft(self, value: Handle) -> None:
    """
    Writes Qt's data member 'QSSGMeshBVHNode::Handle QSSGMeshBVHNode::left'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGMeshBVHNode.Handle):
      raise TypeException('left', value, QSSGMeshBVHNode.Handle)
    #  writes the data member Handle QSSGMeshBVHNode::left
    self.uglySide.call(
        'ritual_set_15QSSGMeshBVHNode4left', self._valueOf(value),
    )

  @right.SET
  def _setRight(self, value: Handle) -> None:
    """
    Writes Qt's data member 'QSSGMeshBVHNode::Handle QSSGMeshBVHNode::right'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGMeshBVHNode.Handle):
      raise TypeException('right', value, QSSGMeshBVHNode.Handle)
    #  writes the data member Handle QSSGMeshBVHNode::right
    self.uglySide.call(
        'ritual_set_15QSSGMeshBVHNode5right', self._valueOf(value),
    )

  @boundingData.SET
  def _setBoundingData(self, value: QSSGBounds3) -> None:
    """
    Writes Qt's data member 'QSSGBounds3 QSSGMeshBVHNode::boundingData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGBounds3
    if not isinstance(value, QSSGBounds3):
      raise TypeException('boundingData', value, QSSGBounds3)
    #  writes the data member QSSGBounds3 QSSGMeshBVHNode::boundingData
    self.uglySide.call(
        'ritual_set_15QSSGMeshBVHNode12boundingData', self._valueOf(value),
    )

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGMeshBVHNode::offset'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member int QSSGMeshBVHNode::offset
    self.uglySide.call('ritual_set_15QSSGMeshBVHNode6offset', value)

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGMeshBVHNode::count'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member int QSSGMeshBVHNode::count
    self.uglySide.call('ritual_set_15QSSGMeshBVHNode5count', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGMeshBVHNode:
    """
    Gives a new QSSGMeshBVHNode made by Qt's copy constructor: a C++
    QSSGMeshBVHNode of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGMeshBVHNode(self)

  def __deepcopy__(self, memo: dict) -> QSSGMeshBVHNode:
    """As '__copy__': C++ copies a QSSGMeshBVHNode whole."""
    return QSSGMeshBVHNode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGMeshBVHNode::QSSGMeshBVHNode()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhnode.html#QSSGMeshBVHNode
    """
    #  QSSGMeshBVHNode::QSSGMeshBVHNode()
    self._noteCreation(QSSGMeshBVHNode, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN15QSSGMeshBVHNodeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGMeshBVHNode) -> None:
    """
    Notes what was given, for Qt's 'QSSGMeshBVHNode::QSSGMeshBVHNode(const
    QSSGMeshBVHNode &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmeshbvhnode.html#QSSGMeshBVHNode

    Parameters
    ----------

    other : QSSGMeshBVHNode
      Passed on as a value: Qt reads the C++ QSSGMeshBVHNode, which stays
      Python's own.
    """
    #  QSSGMeshBVHNode::QSSGMeshBVHNode(const QSSGMeshBVHNode &other)
    self._noteCreation(QSSGMeshBVHNode, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN15QSSGMeshBVHNodeC1ERKS_',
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
