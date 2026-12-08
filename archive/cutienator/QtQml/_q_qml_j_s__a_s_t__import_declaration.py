"""
QQmlJS::AST::ImportDeclaration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ImportDeclaration to be private: it declares the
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


class ImportDeclaration(QQmlJS.AST.Statement):
  """
  The cute side of Qt's QQmlJS::AST::ImportDeclaration: a plain Python object
  standing in front of one C++ QQmlJS::AST::ImportDeclaration.

  It is built on the cute 'QQmlJS::AST::Statement', as Qt's
  QQmlJS::AST::ImportDeclaration is built on Qt's QQmlJS::AST::Statement, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ImportDeclaration that has a ritual and
  that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::ImportDeclaration that Python can read are attributes, 5 in
  all: 'importToken', 'moduleSpecifierToken', 'moduleSpecifier',
  'importClause', 'fromClause'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ImportDeclaration is created at the first use, not
    by 'QQmlJS::AST::ImportDeclaration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ImportDeclaration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ImportDeclaration'

  #  A C++ QQmlJS::AST::ImportDeclaration Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ImportDeclaration'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ImportDeclaration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  importToken = Field()
  moduleSpecifierToken = Field()
  moduleSpecifier = Field()
  importClause = Field()
  fromClause = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importToken.GET
  def _getImportToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ImportDeclaration::importToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ImportDeclaration. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ImportDeclaration::importToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ImportDeclaration11importToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @moduleSpecifierToken.GET
  def _getModuleSpecifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ImportDeclaration::moduleSpecifierToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::ImportDeclaration. It keeps this object alive while it
    is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ImportDeclaration::moduleSpecifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ImportDeclaration20moduleSpecifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @moduleSpecifier.GET
  def _getModuleSpecifier(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::ImportDeclaration::moduleSpecifier'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::ImportDeclaration::moduleSpecifier
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ImportDeclaration15moduleSpecifier',
    )

  @importClause.GET
  def _getImportClause(self) -> Optional[QQmlJS.AST.ImportClause]:
    """
    Reads Qt's data member 'QQmlJS::AST::ImportClause *
    QQmlJS::AST::ImportDeclaration::importClause'.
    """
    #  reads the data member ImportClause *
    #      QQmlJS::AST::ImportDeclaration::importClause
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ImportDeclaration12importClause',
    )
    return QQmlJS.AST.ImportClause._cuteAt(address)

  @fromClause.GET
  def _getFromClause(self) -> Optional[QQmlJS.AST.FromClause]:
    """
    Reads Qt's data member 'QQmlJS::AST::FromClause *
    QQmlJS::AST::ImportDeclaration::fromClause'.
    """
    #  reads the data member FromClause *
    #      QQmlJS::AST::ImportDeclaration::fromClause
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ImportDeclaration10fromClause',
    )
    return QQmlJS.AST.FromClause._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ImportDeclaration::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importdeclaration.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ImportDeclaration::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST17ImportDeclaration19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17ImportDeclaration19firstSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ImportDeclaration::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importdeclaration.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ImportDeclaration::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST17ImportDeclaration18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17ImportDeclaration18lastSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importToken.SET
  def _setImportToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ImportDeclaration::importToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('importToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ImportDeclaration::importToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ImportDeclaration11importToken',
        self._valueOf(value),
    )

  @moduleSpecifierToken.SET
  def _setModuleSpecifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ImportDeclaration::moduleSpecifierToken'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'moduleSpecifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ImportDeclaration::moduleSpecifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ImportDeclaration20moduleSpecifierToken',
        self._valueOf(value),
    )

  @moduleSpecifier.SET
  def _setModuleSpecifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::ImportDeclaration::moduleSpecifier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('moduleSpecifier', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::ImportDeclaration::moduleSpecifier
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ImportDeclaration15moduleSpecifier', value,
    )

  @importClause.SET
  def _setImportClause(self, value: QQmlJS.AST.ImportClause) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ImportClause *
    QQmlJS::AST::ImportDeclaration::importClause'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ImportClause, NoneType)):
      raise TypeException(
          'importClause', value, QQmlJS.AST.ImportClause, NoneType)
    #  writes the data member ImportClause *
    #      QQmlJS::AST::ImportDeclaration::importClause
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ImportDeclaration12importClause',
        self._addressOf(value),
    )

  @fromClause.SET
  def _setFromClause(self, value: QQmlJS.AST.FromClause) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::FromClause *
    QQmlJS::AST::ImportDeclaration::fromClause'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.FromClause, NoneType)):
      raise TypeException(
          'fromClause', value, QQmlJS.AST.FromClause, NoneType)
    #  writes the data member FromClause *
    #      QQmlJS::AST::ImportDeclaration::fromClause
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ImportDeclaration10fromClause',
        self._addressOf(value),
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
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ImportClause'],
      WAIT['QQmlJS.AST.FromClause'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ImportClause'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.FromClause'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.ImportClause'],
      WAIT['QQmlJS.AST.FromClause'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.ImportClause'], NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.FromClause'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      importClause: Optional[QQmlJS.AST.ImportClause],
      fromClause: Optional[QQmlJS.AST.FromClause],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportDeclaration::ImportDeclaration(ImportClause
    *importClause, FromClause *fromClause)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importdeclaration.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    importClause : Optional[QQmlJS.AST.ImportClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fromClause : Optional[QQmlJS.AST.FromClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ImportDeclaration::ImportDeclaration(ImportClause
    #      *importClause, FromClause *fromClause)
    self._noteCreation(ImportDeclaration, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17ImportDeclarationC1EPNS0_12ImportClauseEPNS0'
        '_10FromClauseE',
        self._addressOf(pool), self._addressOf(importClause),
        self._addressOf(fromClause),
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], str)
  @overload(NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      moduleSpecifier: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportDeclaration::ImportDeclaration(QStringView
    moduleSpecifier)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importdeclaration.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    moduleSpecifier : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::ImportDeclaration::ImportDeclaration(QStringView
    #      moduleSpecifier)
    self._noteCreation(ImportDeclaration, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST17ImportDeclarationC1E11QStringView',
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
    Calls Qt's 'void QQmlJS::AST::ImportDeclaration::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importdeclaration.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ImportDeclaration::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST17ImportDeclaration7accept0EPNS0_11BaseVisitor'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST17ImportDeclaration7accept0EPNS0_11BaseV'
          'isitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
