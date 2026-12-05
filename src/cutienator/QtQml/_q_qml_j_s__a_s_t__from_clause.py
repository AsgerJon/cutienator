"""
QQmlJS::AST::FromClause binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::FromClause to be private: it declares the class in a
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


class FromClause(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::FromClause: a plain Python object
  standing in front of one C++ QQmlJS::AST::FromClause.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::FromClause is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::FromClause that has a ritual and that
  Python can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlJS::AST::FromClause that Python can read are
  attributes, 3 in all: 'fromToken', 'moduleSpecifierToken',
  'moduleSpecifier'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::FromClause is created at the first use, not by
    'QQmlJS::AST::FromClause(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::FromClause.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::FromClause'

  #  A C++ QQmlJS::AST::FromClause Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_FromClause'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::FromClause, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fromToken = Field()
  moduleSpecifierToken = Field()
  moduleSpecifier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fromToken.GET
  def _getFromToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FromClause::fromToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::FromClause. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FromClause::fromToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST10FromClause9fromToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @moduleSpecifierToken.GET
  def _getModuleSpecifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FromClause::moduleSpecifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::FromClause. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::FromClause::moduleSpecifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST10FromClause20moduleSpecifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @moduleSpecifier.GET
  def _getModuleSpecifier(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::FromClause::moduleSpecifier'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::FromClause::moduleSpecifier
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST10FromClause15moduleSpecifier',
    )

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::FromClause::firstSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-fromclause.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::FromClause::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST10FromClause19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST10FromClause19firstSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::FromClause::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-fromclause.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::FromClause::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST10FromClause18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST10FromClause18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fromToken.SET
  def _setFromToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FromClause::fromToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('fromToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FromClause::fromToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST10FromClause9fromToken', self._valueOf(value),
    )

  @moduleSpecifierToken.SET
  def _setModuleSpecifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::FromClause::moduleSpecifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'moduleSpecifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::FromClause::moduleSpecifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST10FromClause20moduleSpecifierToken',
        self._valueOf(value),
    )

  @moduleSpecifier.SET
  def _setModuleSpecifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::FromClause::moduleSpecifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('moduleSpecifier', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::FromClause::moduleSpecifier
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST10FromClause15moduleSpecifier', value,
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

  @overload(WAIT['QQmlJS.MemoryPool'], str)
  @overload(NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      moduleSpecifier: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::FromClause::FromClause(QStringView moduleSpecifier)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-fromclause.html#FromClause

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    moduleSpecifier : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::FromClause::FromClause(QStringView moduleSpecifier)
    self._noteCreation(FromClause, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST10FromClauseC1E11QStringView',
        self._addressOf(pool), moduleSpecifier,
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
    Calls Qt's 'void QQmlJS::AST::FromClause::accept0(BaseVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-fromclause.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::FromClause::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST10FromClause7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST10FromClause7accept0EPNS0_11BaseVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
