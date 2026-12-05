"""
QInheritedListNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qdoubleendedlist_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QInheritedListNode to be private: it declares the class in a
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


class QInheritedListNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QInheritedListNode: a plain Python object standing in
  front of one C++ QInheritedListNode.

  C++ hands a QInheritedListNode around as a copy, so every C++
  QInheritedListNode behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QInheritedListNode that has a ritual and that Python
  can call so far, 2 names in all: 'isInList', 'remove'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QInheritedListNode that Python can read are attributes, 2 in all: 'm_next',
  'm_prev'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QInheritedListNode::~QInheritedListNode()': the destructor: Python
    removes its C++ QInheritedListNode by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QInheritedListNode is created at the first use, not by
    'QInheritedListNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QInheritedListNode back gives a copy the ritual made
    for Python, in a new cute QInheritedListNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QInheritedListNode'

  #  Qt's '~QInheritedListNode()'. Naming it makes this a value class: Python
  #  owns every C++ QInheritedListNode behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QInheritedListNodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QInheritedListNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_next = Field()
  m_prev = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_next.GET
  def _getM_next(self) -> Optional[QInheritedListNode]:
    """
    Reads Qt's data member 'QInheritedListNode * QInheritedListNode::m_next'.
    """
    #  reads the data member QInheritedListNode * QInheritedListNode::m_next
    address = self._callAs(
        'QInheritedListNode', 'ritual_get_18QInheritedListNode6m_next',
    )
    return QInheritedListNode._cuteAt(address)

  @m_prev.GET
  def _getM_prev(self) -> Optional[QInheritedListNode]:
    """
    Reads Qt's data member 'QInheritedListNode * QInheritedListNode::m_prev'.
    """
    #  reads the data member QInheritedListNode * QInheritedListNode::m_prev
    address = self._callAs(
        'QInheritedListNode', 'ritual_get_18QInheritedListNode6m_prev',
    )
    return QInheritedListNode._cuteAt(address)

  def isInList(self) -> bool:
    """
    Calls Qt's 'bool QInheritedListNode::isInList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qinheritedlistnode.html#isInList
    """
    #  bool QInheritedListNode::isInList() const
    return self._callAs(
        'QInheritedListNode', 'ritual_ZNK18QInheritedListNode8isInListEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_next.SET
  def _setM_next(self, value: QInheritedListNode) -> None:
    """
    Writes Qt's data member 'QInheritedListNode *
    QInheritedListNode::m_next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QInheritedListNode, NoneType)):
      raise TypeException('m_next', value, QInheritedListNode, NoneType)
    #  writes the data member QInheritedListNode * QInheritedListNode::m_next
    self._callAs(
        'QInheritedListNode', 'ritual_set_18QInheritedListNode6m_next',
        self._addressOf(value, 'QInheritedListNode'),
    )

  @m_prev.SET
  def _setM_prev(self, value: QInheritedListNode) -> None:
    """
    Writes Qt's data member 'QInheritedListNode *
    QInheritedListNode::m_prev'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QInheritedListNode, NoneType)):
      raise TypeException('m_prev', value, QInheritedListNode, NoneType)
    #  writes the data member QInheritedListNode * QInheritedListNode::m_prev
    self._callAs(
        'QInheritedListNode', 'ritual_set_18QInheritedListNode6m_prev',
        self._addressOf(value, 'QInheritedListNode'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QInheritedListNode:
    """
    Gives a new QInheritedListNode made by Qt's copy constructor: a C++
    QInheritedListNode of its own, which Python owns, holding what this one
    holds.
    """
    return QInheritedListNode(self)

  def __deepcopy__(self, memo: dict) -> QInheritedListNode:
    """As '__copy__': C++ copies a QInheritedListNode whole."""
    return QInheritedListNode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QInheritedListNode::QInheritedListNode()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qinheritedlistnode.html#QInheritedListNode
    """
    #  QInheritedListNode::QInheritedListNode()
    self._noteCreation(QInheritedListNode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QInheritedListNodeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QInheritedListNode) -> None:
    """
    Notes what was given, for Qt's
    'QInheritedListNode::QInheritedListNode(const QInheritedListNode
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qinheritedlistnode.html#QInheritedListNode

    Parameters
    ----------

    other : QInheritedListNode
      Passed on as a value: Qt reads the C++ QInheritedListNode, which stays
      Python's own.
    """
    #  QInheritedListNode::QInheritedListNode(const QInheritedListNode
    #      &other)
    self._noteCreation(QInheritedListNode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QInheritedListNodeC1ERKS_',
        self._valueOf(other, 'QInheritedListNode'),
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
    Calls Qt's 'void QInheritedListNode::remove()'.

    Qt's own words: https://doc.qt.io/qt-6/qinheritedlistnode.html#remove
    """
    #  void QInheritedListNode::remove()
    self._callAs(
        'QInheritedListNode', 'ritual_ZN18QInheritedListNode6removeEv',
    )
