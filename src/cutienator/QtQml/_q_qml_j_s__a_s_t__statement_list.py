"""
QQmlJS::AST::StatementList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::StatementList to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class StatementList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::StatementList: a plain Python object
  standing in front of one C++ QQmlJS::AST::StatementList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::StatementList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::StatementList that has a ritual and
  that Python can call so far, 5 names in all: 'append', 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'finish'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::StatementList that Python can read are attributes, 2 in all:
  'statement', 'next'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::StatementList is created at the first use, not by
    'QQmlJS::AST::StatementList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::StatementList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::StatementList'

  #  A C++ QQmlJS::AST::StatementList Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_StatementList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::StatementList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  statement = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @statement.GET
  def _getStatement(self) -> Optional[QQmlJS.AST.Node]:
    """
    Reads Qt's data member 'QQmlJS::AST::Node *
    QQmlJS::AST::StatementList::statement'.
    """
    #  reads the data member Node * QQmlJS::AST::StatementList::statement
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13StatementList9statement',
    )
    return QQmlJS.AST.Node._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[StatementList]:
    """
    Reads Qt's data member 'QQmlJS::AST::StatementList *
    QQmlJS::AST::StatementList::next'.
    """
    #  reads the data member StatementList * QQmlJS::AST::StatementList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13StatementList4next',
    )
    return StatementList._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::StatementList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-statementlist.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::StatementList::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST13StatementList19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST13StatementList19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::StatementList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-statementlist.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::StatementList::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST13StatementList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST13StatementList18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @statement.SET
  def _setStatement(self, value: QQmlJS.AST.Node) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Node *
    QQmlJS::AST::StatementList::statement'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Node, NoneType)):
      raise TypeException('statement', value, QQmlJS.AST.Node, NoneType)
    #  writes the data member Node * QQmlJS::AST::StatementList::statement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13StatementList9statement',
        self._addressOf(value),
    )

  @next.SET
  def _setNext(self, value: StatementList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::StatementList *
    QQmlJS::AST::StatementList::next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (StatementList, NoneType)):
      raise TypeException('next', value, StatementList, NoneType)
    #  writes the data member StatementList *
    #      QQmlJS::AST::StatementList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13StatementList4next', self._addressOf(value),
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

  @overload(WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Node)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, QQmlJS.AST.Node)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      stmt: Optional[QQmlJS.AST.Node],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::StatementList::StatementList(Node *stmt)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-statementlist.html#StatementList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::StatementList::StatementList(Node *stmt)
    self._noteCreation(StatementList, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST13StatementListC1EPNS0_4NodeE',
        self._addressOf(pool), self._addressOf(stmt),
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
  def append(self, n: Optional[StatementList]) -> Optional[StatementList]:
    """
    Calls Qt's 'StatementList
    *QQmlJS::AST::StatementList::append(StatementList *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-statementlist.html#append

    Parameters
    ----------

    n : Optional[StatementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[StatementList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  StatementList *QQmlJS::AST::StatementList::append(StatementList *n)
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST13StatementList6appendEPS1_',
        self._addressOf(n),
    )
    return StatementList._cuteAt(address)

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::StatementList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-statementlist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::StatementList::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST13StatementList7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST13StatementList7accept0EPNS0_11BaseVisit'
          'orE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[StatementList]:
    """
    Calls Qt's 'StatementList *QQmlJS::AST::StatementList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-statementlist.html#finish

    Returns
    -------

    Optional[StatementList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  StatementList *QQmlJS::AST::StatementList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST13StatementList6finishEv',
    )
    return StatementList._cuteAt(address)
