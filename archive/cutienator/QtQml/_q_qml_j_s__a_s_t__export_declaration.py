"""
QQmlJS::AST::ExportDeclaration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ExportDeclaration to be private: it declares the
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


class ExportDeclaration(QQmlJS.AST.Statement):
  """
  The cute side of Qt's QQmlJS::AST::ExportDeclaration: a plain Python object
  standing in front of one C++ QQmlJS::AST::ExportDeclaration.

  It is built on the cute 'QQmlJS::AST::Statement', as Qt's
  QQmlJS::AST::ExportDeclaration is built on Qt's QQmlJS::AST::Statement, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ExportDeclaration that has a ritual and
  that Python can call so far, 4 names in all: 'exportsAll', 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  4 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::ExportDeclaration that Python can read are attributes, 5 in
  all: 'exportToken', 'exportClause', 'fromClause',
  'variableStatementOrDeclaration', 'exportDefault'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ExportDeclaration is created at the first use, not
    by 'QQmlJS::AST::ExportDeclaration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ExportDeclaration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ExportDeclaration'

  #  A C++ QQmlJS::AST::ExportDeclaration Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ExportDeclaration'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ExportDeclaration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  exportToken = Field()
  exportClause = Field()
  fromClause = Field()
  variableStatementOrDeclaration = Field()
  exportDefault = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exportToken.GET
  def _getExportToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ExportDeclaration::exportToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ExportDeclaration. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ExportDeclaration::exportToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ExportDeclaration11exportToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @exportClause.GET
  def _getExportClause(self) -> Optional[QQmlJS.AST.ExportClause]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExportClause *
    QQmlJS::AST::ExportDeclaration::exportClause'.
    """
    #  reads the data member ExportClause *
    #      QQmlJS::AST::ExportDeclaration::exportClause
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ExportDeclaration12exportClause',
    )
    return QQmlJS.AST.ExportClause._cuteAt(address)

  @fromClause.GET
  def _getFromClause(self) -> Optional[QQmlJS.AST.FromClause]:
    """
    Reads Qt's data member 'QQmlJS::AST::FromClause *
    QQmlJS::AST::ExportDeclaration::fromClause'.
    """
    #  reads the data member FromClause *
    #      QQmlJS::AST::ExportDeclaration::fromClause
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ExportDeclaration10fromClause',
    )
    return QQmlJS.AST.FromClause._cuteAt(address)

  @variableStatementOrDeclaration.GET
  def _getVariableStatementOrDeclaration(self) -> Optional[QQmlJS.AST.Node]:
    """
    Reads Qt's data member 'QQmlJS::AST::Node *
    QQmlJS::AST::ExportDeclaration::variableStatementOrDeclaration'.
    """
    #  reads the data member Node *
    #      QQmlJS::AST::ExportDeclaration::variableStatementOrDeclaration
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ExportDeclaration30variableStatementOrDecl'
        'aration',
    )
    return QQmlJS.AST.Node._cuteAt(address)

  @exportDefault.GET
  def _getExportDefault(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::ExportDeclaration::exportDefault'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::ExportDeclaration::exportDefault
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST17ExportDeclaration13exportDefault',
    )

  def exportsAll(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::ExportDeclaration::exportsAll() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportdeclaration.html#exportsAll
    """
    #  bool QQmlJS::AST::ExportDeclaration::exportsAll() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST17ExportDeclaration10exportsAllEv',
    )

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ExportDeclaration::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportdeclaration.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ExportDeclaration::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST17ExportDeclaration19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17ExportDeclaration19firstSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ExportDeclaration::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportdeclaration.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ExportDeclaration::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST17ExportDeclaration18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17ExportDeclaration18lastSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exportToken.SET
  def _setExportToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ExportDeclaration::exportToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('exportToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ExportDeclaration::exportToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ExportDeclaration11exportToken',
        self._valueOf(value),
    )

  @exportClause.SET
  def _setExportClause(self, value: QQmlJS.AST.ExportClause) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExportClause *
    QQmlJS::AST::ExportDeclaration::exportClause'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExportClause, NoneType)):
      raise TypeException(
          'exportClause', value, QQmlJS.AST.ExportClause, NoneType)
    #  writes the data member ExportClause *
    #      QQmlJS::AST::ExportDeclaration::exportClause
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ExportDeclaration12exportClause',
        self._addressOf(value),
    )

  @fromClause.SET
  def _setFromClause(self, value: QQmlJS.AST.FromClause) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::FromClause *
    QQmlJS::AST::ExportDeclaration::fromClause'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.FromClause, NoneType)):
      raise TypeException(
          'fromClause', value, QQmlJS.AST.FromClause, NoneType)
    #  writes the data member FromClause *
    #      QQmlJS::AST::ExportDeclaration::fromClause
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ExportDeclaration10fromClause',
        self._addressOf(value),
    )

  @variableStatementOrDeclaration.SET
  def _setVariableStatementOrDeclaration(
      self,
      value: QQmlJS.AST.Node,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Node *
    QQmlJS::AST::ExportDeclaration::variableStatementOrDeclaration'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Node, NoneType)):
      raise TypeException(
          'variableStatementOrDeclaration', value, QQmlJS.AST.Node, NoneType)
    #  writes the data member Node *
    #      QQmlJS::AST::ExportDeclaration::variableStatementOrDeclaration
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ExportDeclaration30variableStatementOrDecl'
        'aration',
        self._addressOf(value),
    )

  @exportDefault.SET
  def _setExportDefault(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::ExportDeclaration::exportDefault'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('exportDefault', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::ExportDeclaration::exportDefault
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17ExportDeclaration13exportDefault', value,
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.FromClause'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.FromClause'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      fromClause: Optional[QQmlJS.AST.FromClause],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExportDeclaration::ExportDeclaration(FromClause
    *fromClause)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportdeclaration.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fromClause : Optional[QQmlJS.AST.FromClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ExportDeclaration::ExportDeclaration(FromClause
    #      *fromClause)
    self._noteCreation(ExportDeclaration, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17ExportDeclarationC1EPNS0_10FromClauseE',
        self._addressOf(pool), self._addressOf(fromClause),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExportClause'],
      WAIT['QQmlJS.AST.FromClause'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExportClause'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.FromClause'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.ExportClause'],
      WAIT['QQmlJS.AST.FromClause'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.ExportClause'], NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.FromClause'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      exportClause: Optional[QQmlJS.AST.ExportClause],
      fromClause: Optional[QQmlJS.AST.FromClause],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExportDeclaration::ExportDeclaration(ExportClause
    *exportClause, FromClause *fromClause)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportdeclaration.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exportClause : Optional[QQmlJS.AST.ExportClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fromClause : Optional[QQmlJS.AST.FromClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ExportDeclaration::ExportDeclaration(ExportClause
    #      *exportClause, FromClause *fromClause)
    self._noteCreation(ExportDeclaration, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17ExportDeclarationC1EPNS0_12ExportClauseEPNS0'
        '_10FromClauseE',
        self._addressOf(pool), self._addressOf(exportClause),
        self._addressOf(fromClause),
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExportClause'])
  @overload(NoneType, WAIT['QQmlJS.AST.ExportClause'])
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      exportClause: Optional[QQmlJS.AST.ExportClause],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExportDeclaration::ExportDeclaration(ExportClause
    *exportClause)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportdeclaration.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exportClause : Optional[QQmlJS.AST.ExportClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ExportDeclaration::ExportDeclaration(ExportClause
    #      *exportClause)
    self._noteCreation(ExportDeclaration, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17ExportDeclarationC1EPNS0_12ExportClauseE',
        self._addressOf(pool), self._addressOf(exportClause),
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], bool, QQmlJS.AST.Node)
  @overload(WAIT['QQmlJS.MemoryPool'], bool, NoneType)
  @overload(NoneType, bool, QQmlJS.AST.Node)
  @overload(NoneType, bool, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      exportDefault: bool,
      variableStatementOrDeclaration: Optional[QQmlJS.AST.Node],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExportDeclaration::ExportDeclaration(bool exportDefault,
    Node *variableStatementOrDeclaration)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportdeclaration.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    exportDefault : bool
      Passed on as it is.

    variableStatementOrDeclaration : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ExportDeclaration::ExportDeclaration(bool exportDefault,
    #      Node *variableStatementOrDeclaration)
    self._noteCreation(ExportDeclaration, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST17ExportDeclarationC1EbPNS0_4NodeE',
        self._addressOf(pool), exportDefault,
        self._addressOf(variableStatementOrDeclaration),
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
    Calls Qt's 'void QQmlJS::AST::ExportDeclaration::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportdeclaration.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ExportDeclaration::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST17ExportDeclaration7accept0EPNS0_11BaseVisitor'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST17ExportDeclaration7accept0EPNS0_11BaseV'
          'isitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
