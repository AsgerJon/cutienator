"""
QQmlJS::AST::CaseClauses binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::CaseClauses to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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


class CaseClauses(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::CaseClauses: a plain Python object
  standing in front of one C++ QQmlJS::AST::CaseClauses.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::CaseClauses is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::CaseClauses that has a ritual and that
  Python can call so far, 4 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation', 'finish'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlJS::AST::CaseClauses that Python
  can read are attributes, 2 in all: 'clause', 'next'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::CaseClauses is created at the first use, not by
    'QQmlJS::AST::CaseClauses(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::CaseClauses.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::CaseClauses'

  #  A C++ QQmlJS::AST::CaseClauses Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_CaseClauses'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::CaseClauses, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  clause = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clause.GET
  def _getClause(self) -> Optional[QQmlJS.AST.CaseClause]:
    """
    Reads Qt's data member 'QQmlJS::AST::CaseClause *
    QQmlJS::AST::CaseClauses::clause'.
    """
    #  reads the data member CaseClause * QQmlJS::AST::CaseClauses::clause
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11CaseClauses6clause',
    )
    return QQmlJS.AST.CaseClause._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[CaseClauses]:
    """
    Reads Qt's data member 'QQmlJS::AST::CaseClauses *
    QQmlJS::AST::CaseClauses::next'.
    """
    #  reads the data member CaseClauses * QQmlJS::AST::CaseClauses::next
    address = self.uglySide.call('ritual_get_6QQmlJS3AST11CaseClauses4next')
    return CaseClauses._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::CaseClauses::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-caseclauses.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::CaseClauses::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST11CaseClauses19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST11CaseClauses19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::CaseClauses::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-caseclauses.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::CaseClauses::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST11CaseClauses18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST11CaseClauses18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clause.SET
  def _setClause(self, value: QQmlJS.AST.CaseClause) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::CaseClause *
    QQmlJS::AST::CaseClauses::clause'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.CaseClause, NoneType)):
      raise TypeException('clause', value, QQmlJS.AST.CaseClause, NoneType)
    #  writes the data member CaseClause * QQmlJS::AST::CaseClauses::clause
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11CaseClauses6clause', self._addressOf(value),
    )

  @next.SET
  def _setNext(self, value: CaseClauses) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::CaseClauses *
    QQmlJS::AST::CaseClauses::next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (CaseClauses, NoneType)):
      raise TypeException('next', value, CaseClauses, NoneType)
    #  writes the data member CaseClauses * QQmlJS::AST::CaseClauses::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11CaseClauses4next', self._addressOf(value),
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.CaseClause'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.CaseClause'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      c: Optional[QQmlJS.AST.CaseClause],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::CaseClauses::CaseClauses(CaseClause *c)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-caseclauses.html#CaseClauses

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : Optional[QQmlJS.AST.CaseClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::CaseClauses::CaseClauses(CaseClause *c)
    self._noteCreation(CaseClauses, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST11CaseClausesC1EPNS0_10CaseClauseE',
        self._addressOf(pool), self._addressOf(c),
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], THIS, WAIT['QQmlJS.AST.CaseClause'])
  @overload(WAIT['QQmlJS.MemoryPool'], THIS, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.CaseClause'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, THIS, WAIT['QQmlJS.AST.CaseClause'])
  @overload(NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.CaseClause'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[CaseClauses],
      c: Optional[QQmlJS.AST.CaseClause],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::CaseClauses::CaseClauses(CaseClauses *previous, CaseClause
    *c)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-caseclauses.html#CaseClauses

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[CaseClauses]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : Optional[QQmlJS.AST.CaseClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::CaseClauses::CaseClauses(CaseClauses *previous,
    #      CaseClause *c)
    self._noteCreation(CaseClauses, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST11CaseClausesC1EPS1_PNS0_10CaseClauseE',
        self._addressOf(pool), self._addressOf(previous), self._addressOf(c),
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

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::CaseClauses::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-caseclauses.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::CaseClauses::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST11CaseClauses7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST11CaseClauses7accept0EPNS0_11BaseVisitor'
          'E')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[CaseClauses]:
    """
    Calls Qt's 'CaseClauses *QQmlJS::AST::CaseClauses::finish()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-caseclauses.html#finish

    Returns
    -------

    Optional[CaseClauses]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  CaseClauses *QQmlJS::AST::CaseClauses::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST11CaseClauses6finishEv',
    )
    return CaseClauses._cuteAt(address)
