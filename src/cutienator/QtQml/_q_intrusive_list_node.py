"""
QIntrusiveListNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qintrusivelist_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QIntrusiveListNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIntrusiveListNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIntrusiveListNode: a plain Python object standing in
  front of one C++ QIntrusiveListNode.

  C++ hands a QIntrusiveListNode around as a copy, so every C++
  QIntrusiveListNode behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIntrusiveListNode that has a ritual and that Python
  can call so far, 2 names in all: 'remove', 'isInList'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QIntrusiveListNode that Python can read are attributes, 2 in all: '_next',
  '_prev'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIntrusiveListNode::~QIntrusiveListNode()': the destructor: Python
    removes its C++ QIntrusiveListNode by it, and has no other use for it.
  - Qt's 'writes the data member QIntrusiveListNode **
    QIntrusiveListNode::_prev': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QIntrusiveListNode is created at the first use, not by
    'QIntrusiveListNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIntrusiveListNode back gives a copy the ritual made
    for Python, in a new cute QIntrusiveListNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIntrusiveListNode'

  #  Qt's '~QIntrusiveListNode()'. Naming it makes this a value class: Python
  #  owns every C++ QIntrusiveListNode behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QIntrusiveListNodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIntrusiveListNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _next = Field()
  _prev = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_next.GET
  def _getNext(self) -> Optional[QIntrusiveListNode]:
    """
    Reads Qt's data member 'QIntrusiveListNode * QIntrusiveListNode::_next'.
    """
    #  reads the data member QIntrusiveListNode * QIntrusiveListNode::_next
    address = self.uglySide.call('ritual_get_18QIntrusiveListNode5_next')
    return QIntrusiveListNode._cuteAt(address)

  @_prev.GET
  def _getPrev(self) -> Optional[int]:
    """
    Reads Qt's data member 'QIntrusiveListNode ** QIntrusiveListNode::_prev'.
    """
    #  reads the data member QIntrusiveListNode ** QIntrusiveListNode::_prev
    return self.uglySide.call('ritual_get_18QIntrusiveListNode5_prev')

  def isInList(self) -> bool:
    """
    Calls Qt's 'bool QIntrusiveListNode::isInList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qintrusivelistnode.html#isInList
    """
    #  bool QIntrusiveListNode::isInList() const
    return self.uglySide.call('ritual_ZNK18QIntrusiveListNode8isInListEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_next.SET
  def _setNext(self, value: QIntrusiveListNode) -> None:
    """
    Writes Qt's data member 'QIntrusiveListNode * QIntrusiveListNode::_next'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QIntrusiveListNode, NoneType)):
      raise TypeException('_next', value, QIntrusiveListNode, NoneType)
    #  writes the data member QIntrusiveListNode * QIntrusiveListNode::_next
    self.uglySide.call(
        'ritual_set_18QIntrusiveListNode5_next', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIntrusiveListNode:
    """
    Gives a new QIntrusiveListNode made by Qt's copy constructor: a C++
    QIntrusiveListNode of its own, which Python owns, holding what this one
    holds.
    """
    return QIntrusiveListNode(self)

  def __deepcopy__(self, memo: dict) -> QIntrusiveListNode:
    """As '__copy__': C++ copies a QIntrusiveListNode whole."""
    return QIntrusiveListNode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QIntrusiveListNode::QIntrusiveListNode()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qintrusivelistnode.html#QIntrusiveListNode
    """
    #  QIntrusiveListNode::QIntrusiveListNode()
    self._noteCreation(QIntrusiveListNode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QIntrusiveListNodeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QIntrusiveListNode) -> None:
    """
    Notes what was given, for Qt's
    'QIntrusiveListNode::QIntrusiveListNode(const QIntrusiveListNode
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qintrusivelistnode.html#QIntrusiveListNode

    Parameters
    ----------

    other : QIntrusiveListNode
      Passed on as a value: Qt reads the C++ QIntrusiveListNode, which stays
      Python's own.
    """
    #  QIntrusiveListNode::QIntrusiveListNode(const QIntrusiveListNode
    #      &other)
    self._noteCreation(QIntrusiveListNode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QIntrusiveListNodeC1ERKS_',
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

  def remove(self) -> None:
    """
    Calls Qt's 'void QIntrusiveListNode::remove()'.

    Qt's own words: https://doc.qt.io/qt-6/qintrusivelistnode.html#remove
    """
    #  void QIntrusiveListNode::remove()
    self.uglySide.call('ritual_ZN18QIntrusiveListNode6removeEv')
