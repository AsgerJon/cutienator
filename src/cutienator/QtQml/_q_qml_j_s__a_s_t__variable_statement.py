"""
QQmlJS::AST::VariableStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::VariableStatement to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class VariableStatement(QQmlJS.AST.Statement):
  """
  The cute side of Qt's QQmlJS::AST::VariableStatement: a plain Python object
  standing in front of one C++ QQmlJS::AST::VariableStatement.

  It is built on the cute 'QQmlJS::AST::Statement', as Qt's
  QQmlJS::AST::VariableStatement is built on Qt's QQmlJS::AST::Statement, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::VariableStatement that has a ritual and
  that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::VariableStatement that Python can read are attributes, 2 in
  all: 'declarations', 'declarationKindToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::VariableStatement is created at the first use, not
    by 'QQmlJS::AST::VariableStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::VariableStatement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::VariableStatement'

  #  A C++ QQmlJS::AST::VariableStatement Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_VariableStatement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::VariableStatement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  declarations = Field()
  declarationKindToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @declarations.GET
  def _getDeclarations(self) -> Optional[QQmlJS.AST.VariableDeclarationList]:
    """
    Reads Qt's data member 'QQmlJS::AST::VariableDeclarationList *
    QQmlJS::AST::VariableStatement::declarations'.
    """
    #  reads the data member VariableDeclarationList *
    #      QQmlJS::AST::VariableStatement::declarations
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17VariableStatement12declarations',
    )
    return QQmlJS.AST.VariableDeclarationList._cuteAt(address)

  @declarationKindToken.GET
  def _getDeclarationKindToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::VariableStatement::declarationKindToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::VariableStatement. It keeps this object alive while it
    is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::VariableStatement::declarationKindToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17VariableStatement20declarationKindToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::VariableStatement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-variablestatement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::VariableStatement::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST17VariableStatement19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17VariableStatement19firstSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::VariableStatement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-variablestatement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::VariableStatement::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST17VariableStatement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17VariableStatement18lastSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @declarations.SET
  def _setDeclarations(
      self,
      value: QQmlJS.AST.VariableDeclarationList,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::VariableDeclarationList *
    QQmlJS::AST::VariableStatement::declarations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.VariableDeclarationList, NoneType)):
      raise TypeException(
          'declarations', value, QQmlJS.AST.VariableDeclarationList, NoneType)
    #  writes the data member VariableDeclarationList *
    #      QQmlJS::AST::VariableStatement::declarations
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17VariableStatement12declarations',
        self._addressOf(value),
    )

  @declarationKindToken.SET
  def _setDeclarationKindToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::VariableStatement::declarationKindToken'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'declarationKindToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::VariableStatement::declarationKindToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17VariableStatement20declarationKindToken',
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

  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.VariableDeclarationList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.VariableDeclarationList'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      vlist: Optional[QQmlJS.AST.VariableDeclarationList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::VariableStatement::VariableStatement(
    VariableDeclarationList *vlist)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-variablestatement.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    vlist : Optional[QQmlJS.AST.VariableDeclarationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::VariableStatement::VariableStatement(
    #      VariableDeclarationList *vlist)
    self._noteCreation(VariableStatement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17VariableStatementC1EPNS0_23VariableDeclarati'
        'onListE',
        self._addressOf(pool), self._addressOf(vlist),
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
    Calls Qt's 'void QQmlJS::AST::VariableStatement::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-variablestatement.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::VariableStatement::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST17VariableStatement7accept0EPNS0_11BaseVisitor'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST17VariableStatement7accept0EPNS0_11BaseV'
          'isitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
