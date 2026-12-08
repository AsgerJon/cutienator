"""
QQmlJS::AST::DefaultClause binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::DefaultClause to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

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


class DefaultClause(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::DefaultClause: a plain Python object
  standing in front of one C++ QQmlJS::AST::DefaultClause.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::DefaultClause is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::DefaultClause that has a ritual and
  that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QQmlJS::AST::DefaultClause
  that Python can read are attributes, 3 in all: 'statements',
  'defaultToken', 'colonToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::DefaultClause is created at the first use, not by
    'QQmlJS::AST::DefaultClause(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::DefaultClause.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::DefaultClause'

  #  A C++ QQmlJS::AST::DefaultClause Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_DefaultClause'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::DefaultClause, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  statements = Field()
  defaultToken = Field()
  colonToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @statements.GET
  def _getStatements(self) -> Optional[QQmlJS.AST.StatementList]:
    """
    Reads Qt's data member 'QQmlJS::AST::StatementList *
    QQmlJS::AST::DefaultClause::statements'.
    """
    #  reads the data member StatementList *
    #      QQmlJS::AST::DefaultClause::statements
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13DefaultClause10statements',
    )
    return QQmlJS.AST.StatementList._cuteAt(address)

  @defaultToken.GET
  def _getDefaultToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DefaultClause::defaultToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::DefaultClause. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::DefaultClause::defaultToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13DefaultClause12defaultToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @colonToken.GET
  def _getColonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DefaultClause::colonToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::DefaultClause. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::DefaultClause::colonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13DefaultClause10colonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::DefaultClause::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-defaultclause.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::DefaultClause::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST13DefaultClause19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST13DefaultClause19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::DefaultClause::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-defaultclause.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::DefaultClause::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST13DefaultClause18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST13DefaultClause18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @statements.SET
  def _setStatements(self, value: QQmlJS.AST.StatementList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::StatementList *
    QQmlJS::AST::DefaultClause::statements'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.StatementList, NoneType)):
      raise TypeException(
          'statements', value, QQmlJS.AST.StatementList, NoneType)
    #  writes the data member StatementList *
    #      QQmlJS::AST::DefaultClause::statements
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13DefaultClause10statements',
        self._addressOf(value),
    )

  @defaultToken.SET
  def _setDefaultToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DefaultClause::defaultToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('defaultToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::DefaultClause::defaultToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13DefaultClause12defaultToken',
        self._valueOf(value),
    )

  @colonToken.SET
  def _setColonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::DefaultClause::colonToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('colonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::DefaultClause::colonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13DefaultClause10colonToken',
        self._valueOf(value),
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.StatementList'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.StatementList'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      slist: Optional[QQmlJS.AST.StatementList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::DefaultClause::DefaultClause(StatementList *slist)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-defaultclause.html#DefaultClause

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slist : Optional[QQmlJS.AST.StatementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::DefaultClause::DefaultClause(StatementList *slist)
    self._noteCreation(DefaultClause, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST13DefaultClauseC1EPNS0_13StatementListE',
        self._addressOf(pool), self._addressOf(slist),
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
    Calls Qt's 'void QQmlJS::AST::DefaultClause::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-defaultclause.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::DefaultClause::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST13DefaultClause7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST13DefaultClause7accept0EPNS0_11BaseVisit'
          'orE')
    self.uglySide.call(ritual, self._addressOf(visitor))
