"""
QQmlJS::AST::CaseBlock binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::CaseBlock to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class CaseBlock(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::CaseBlock: a plain Python object
  standing in front of one C++ QQmlJS::AST::CaseBlock.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's QQmlJS::AST::CaseBlock
  is built on Qt's QQmlJS::AST::Node, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::CaseBlock that has a ritual and that
  Python can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlJS::AST::CaseBlock that Python can read are
  attributes, 5 in all: 'clauses', 'defaultClause', 'moreClauses',
  'lbraceToken', 'rbraceToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::CaseBlock is created at the first use, not by
    'QQmlJS::AST::CaseBlock(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::CaseBlock.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::CaseBlock'

  #  A C++ QQmlJS::AST::CaseBlock Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_CaseBlock'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::CaseBlock, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  clauses = Field()
  defaultClause = Field()
  moreClauses = Field()
  lbraceToken = Field()
  rbraceToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clauses.GET
  def _getClauses(self) -> Optional[QQmlJS.AST.CaseClauses]:
    """
    Reads Qt's data member 'QQmlJS::AST::CaseClauses *
    QQmlJS::AST::CaseBlock::clauses'.
    """
    #  reads the data member CaseClauses * QQmlJS::AST::CaseBlock::clauses
    address = self.uglySide.call('ritual_get_6QQmlJS3AST9CaseBlock7clauses')
    return QQmlJS.AST.CaseClauses._cuteAt(address)

  @defaultClause.GET
  def _getDefaultClause(self) -> Optional[QQmlJS.AST.DefaultClause]:
    """
    Reads Qt's data member 'QQmlJS::AST::DefaultClause *
    QQmlJS::AST::CaseBlock::defaultClause'.
    """
    #  reads the data member DefaultClause *
    #      QQmlJS::AST::CaseBlock::defaultClause
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST9CaseBlock13defaultClause',
    )
    return QQmlJS.AST.DefaultClause._cuteAt(address)

  @moreClauses.GET
  def _getMoreClauses(self) -> Optional[QQmlJS.AST.CaseClauses]:
    """
    Reads Qt's data member 'QQmlJS::AST::CaseClauses *
    QQmlJS::AST::CaseBlock::moreClauses'.
    """
    #  reads the data member CaseClauses *
    #      QQmlJS::AST::CaseBlock::moreClauses
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST9CaseBlock11moreClauses',
    )
    return QQmlJS.AST.CaseClauses._cuteAt(address)

  @lbraceToken.GET
  def _getLbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CaseBlock::lbraceToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::CaseBlock. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::CaseBlock::lbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST9CaseBlock11lbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rbraceToken.GET
  def _getRbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CaseBlock::rbraceToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::CaseBlock. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::CaseBlock::rbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST9CaseBlock11rbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::CaseBlock::firstSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-caseblock.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::CaseBlock::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST9CaseBlock19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST9CaseBlock19firstSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::CaseBlock::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-caseblock.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::CaseBlock::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST9CaseBlock18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST9CaseBlock18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clauses.SET
  def _setClauses(self, value: QQmlJS.AST.CaseClauses) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::CaseClauses *
    QQmlJS::AST::CaseBlock::clauses'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.CaseClauses, NoneType)):
      raise TypeException('clauses', value, QQmlJS.AST.CaseClauses, NoneType)
    #  writes the data member CaseClauses * QQmlJS::AST::CaseBlock::clauses
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST9CaseBlock7clauses', self._addressOf(value),
    )

  @defaultClause.SET
  def _setDefaultClause(self, value: QQmlJS.AST.DefaultClause) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::DefaultClause *
    QQmlJS::AST::CaseBlock::defaultClause'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.DefaultClause, NoneType)):
      raise TypeException(
          'defaultClause', value, QQmlJS.AST.DefaultClause, NoneType)
    #  writes the data member DefaultClause *
    #      QQmlJS::AST::CaseBlock::defaultClause
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST9CaseBlock13defaultClause',
        self._addressOf(value),
    )

  @moreClauses.SET
  def _setMoreClauses(self, value: QQmlJS.AST.CaseClauses) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::CaseClauses *
    QQmlJS::AST::CaseBlock::moreClauses'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.CaseClauses, NoneType)):
      raise TypeException(
          'moreClauses', value, QQmlJS.AST.CaseClauses, NoneType)
    #  writes the data member CaseClauses *
    #      QQmlJS::AST::CaseBlock::moreClauses
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST9CaseBlock11moreClauses',
        self._addressOf(value),
    )

  @lbraceToken.SET
  def _setLbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CaseBlock::lbraceToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::CaseBlock::lbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST9CaseBlock11lbraceToken',
        self._valueOf(value),
    )

  @rbraceToken.SET
  def _setRbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::CaseBlock::rbraceToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::CaseBlock::rbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST9CaseBlock11rbraceToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.CaseClauses'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.CaseClauses'])
  @overload(NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.CaseClauses'],
      WAIT['QQmlJS.AST.DefaultClause'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.CaseClauses'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.DefaultClause'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.CaseClauses'],
      WAIT['QQmlJS.AST.DefaultClause'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.CaseClauses'], NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.DefaultClause'])
  @overload(NoneType, NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.CaseClauses'],
      WAIT['QQmlJS.AST.DefaultClause'], WAIT['QQmlJS.AST.CaseClauses'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.CaseClauses'],
      WAIT['QQmlJS.AST.DefaultClause'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.CaseClauses'], NoneType,
      WAIT['QQmlJS.AST.CaseClauses'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.CaseClauses'], NoneType,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.DefaultClause'],
      WAIT['QQmlJS.AST.CaseClauses'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.DefaultClause'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType,
      WAIT['QQmlJS.AST.CaseClauses'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.CaseClauses'],
      WAIT['QQmlJS.AST.DefaultClause'], WAIT['QQmlJS.AST.CaseClauses'],
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.CaseClauses'],
      WAIT['QQmlJS.AST.DefaultClause'], NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.CaseClauses'], NoneType,
      WAIT['QQmlJS.AST.CaseClauses'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.CaseClauses'], NoneType, NoneType)
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.DefaultClause'],
      WAIT['QQmlJS.AST.CaseClauses'],
  )
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.DefaultClause'], NoneType)
  @overload(NoneType, NoneType, NoneType, WAIT['QQmlJS.AST.CaseClauses'])
  @overload(NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      c: Optional[QQmlJS.AST.CaseClauses],
      d: Optional[QQmlJS.AST.DefaultClause] = None,
      r: Optional[QQmlJS.AST.CaseClauses] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::CaseBlock::CaseBlock(CaseClauses *c, DefaultClause *d,
    CaseClauses *r)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-caseblock.html#CaseBlock

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : Optional[QQmlJS.AST.CaseClauses]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    d : Optional[QQmlJS.AST.DefaultClause]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    r : Optional[QQmlJS.AST.CaseClauses]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlJS::AST::CaseBlock::CaseBlock(CaseClauses *c, DefaultClause *d,
    #      CaseClauses *r)
    self._noteCreation(CaseBlock, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST9CaseBlockC1EPNS0_11CaseClausesEPNS0_13Default'
        'ClauseES3_',
        self._addressOf(pool), self._addressOf(c), self._addressOf(d),
        self._addressOf(r),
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
    Calls Qt's 'void QQmlJS::AST::CaseBlock::accept0(BaseVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-caseblock.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::CaseBlock::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST9CaseBlock7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST9CaseBlock7accept0EPNS0_11BaseVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
