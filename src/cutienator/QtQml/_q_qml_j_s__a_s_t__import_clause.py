"""
QQmlJS::AST::ImportClause binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ImportClause to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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


class ImportClause(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::ImportClause: a plain Python object
  standing in front of one C++ QQmlJS::AST::ImportClause.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::ImportClause is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ImportClause that has a ritual and that
  Python can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 5 ways; see
  '__init__'. The data members of Qt's QQmlJS::AST::ImportClause that Python
  can read are attributes, 4 in all: 'importedDefaultBindingToken',
  'importedDefaultBinding', 'nameSpaceImport', 'namedImports'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ImportClause is created at the first use, not by
    'QQmlJS::AST::ImportClause(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ImportClause.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ImportClause'

  #  A C++ QQmlJS::AST::ImportClause Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ImportClause'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ImportClause, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  importedDefaultBindingToken = Field()
  importedDefaultBinding = Field()
  nameSpaceImport = Field()
  namedImports = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importedDefaultBindingToken.GET
  def _getImportedDefaultBindingToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ImportClause::importedDefaultBindingToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::ImportClause. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ImportClause::importedDefaultBindingToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ImportClause27importedDefaultBindingToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @importedDefaultBinding.GET
  def _getImportedDefaultBinding(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::ImportClause::importedDefaultBinding'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::ImportClause::importedDefaultBinding
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ImportClause22importedDefaultBinding',
    )

  @nameSpaceImport.GET
  def _getNameSpaceImport(self) -> Optional[QQmlJS.AST.NameSpaceImport]:
    """
    Reads Qt's data member 'QQmlJS::AST::NameSpaceImport *
    QQmlJS::AST::ImportClause::nameSpaceImport'.
    """
    #  reads the data member NameSpaceImport *
    #      QQmlJS::AST::ImportClause::nameSpaceImport
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ImportClause15nameSpaceImport',
    )
    return QQmlJS.AST.NameSpaceImport._cuteAt(address)

  @namedImports.GET
  def _getNamedImports(self) -> Optional[QQmlJS.AST.NamedImports]:
    """
    Reads Qt's data member 'QQmlJS::AST::NamedImports *
    QQmlJS::AST::ImportClause::namedImports'.
    """
    #  reads the data member NamedImports *
    #      QQmlJS::AST::ImportClause::namedImports
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12ImportClause12namedImports',
    )
    return QQmlJS.AST.NamedImports._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ImportClause::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importclause.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ImportClause::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12ImportClause19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12ImportClause19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ImportClause::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importclause.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ImportClause::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12ImportClause18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12ImportClause18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importedDefaultBindingToken.SET
  def _setImportedDefaultBindingToken(
      self,
      value: QQmlJS.SourceLocation,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ImportClause::importedDefaultBindingToken'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'importedDefaultBindingToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ImportClause::importedDefaultBindingToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ImportClause27importedDefaultBindingToken',
        self._valueOf(value),
    )

  @importedDefaultBinding.SET
  def _setImportedDefaultBinding(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::ImportClause::importedDefaultBinding'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('importedDefaultBinding', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::ImportClause::importedDefaultBinding
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ImportClause22importedDefaultBinding',
        value,
    )

  @nameSpaceImport.SET
  def _setNameSpaceImport(self, value: QQmlJS.AST.NameSpaceImport) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::NameSpaceImport *
    QQmlJS::AST::ImportClause::nameSpaceImport'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.NameSpaceImport, NoneType)):
      raise TypeException(
          'nameSpaceImport', value, QQmlJS.AST.NameSpaceImport, NoneType)
    #  writes the data member NameSpaceImport *
    #      QQmlJS::AST::ImportClause::nameSpaceImport
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ImportClause15nameSpaceImport',
        self._addressOf(value),
    )

  @namedImports.SET
  def _setNamedImports(self, value: QQmlJS.AST.NamedImports) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::NamedImports *
    QQmlJS::AST::ImportClause::namedImports'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.NamedImports, NoneType)):
      raise TypeException(
          'namedImports', value, QQmlJS.AST.NamedImports, NoneType)
    #  writes the data member NamedImports *
    #      QQmlJS::AST::ImportClause::namedImports
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12ImportClause12namedImports',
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

  @overload(WAIT['QQmlJS.MemoryPool'], str)
  @overload(NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      importedDefaultBinding: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportClause::ImportClause(QStringView
    importedDefaultBinding)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importclause.html#ImportClause

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    importedDefaultBinding : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::ImportClause::ImportClause(QStringView
    #      importedDefaultBinding)
    self._noteCreation(ImportClause, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST12ImportClauseC1E11QStringView',
        self._addressOf(pool), importedDefaultBinding,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.NameSpaceImport'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.NameSpaceImport'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      nameSpaceImport: Optional[QQmlJS.AST.NameSpaceImport],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportClause::ImportClause(NameSpaceImport
    *nameSpaceImport)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importclause.html#ImportClause

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    nameSpaceImport : Optional[QQmlJS.AST.NameSpaceImport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ImportClause::ImportClause(NameSpaceImport
    #      *nameSpaceImport)
    self._noteCreation(ImportClause, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12ImportClauseC1EPNS0_15NameSpaceImportE',
        self._addressOf(pool), self._addressOf(nameSpaceImport),
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.NamedImports'])
  @overload(NoneType, WAIT['QQmlJS.AST.NamedImports'])
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      namedImports: Optional[QQmlJS.AST.NamedImports],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportClause::ImportClause(NamedImports *namedImports)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importclause.html#ImportClause

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    namedImports : Optional[QQmlJS.AST.NamedImports]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ImportClause::ImportClause(NamedImports *namedImports)
    self._noteCreation(ImportClause, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST12ImportClauseC1EPNS0_12NamedImportsE',
        self._addressOf(pool), self._addressOf(namedImports),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.NameSpaceImport'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType)
  @overload(NoneType, str, WAIT['QQmlJS.AST.NameSpaceImport'])
  @overload(NoneType, str, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      importedDefaultBinding: str,
      nameSpaceImport: Optional[QQmlJS.AST.NameSpaceImport],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportClause::ImportClause(QStringView
    importedDefaultBinding, NameSpaceImport *nameSpaceImport)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importclause.html#ImportClause

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    importedDefaultBinding : str
      Passed on as it is: a QString is made of it for the call.

    nameSpaceImport : Optional[QQmlJS.AST.NameSpaceImport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ImportClause::ImportClause(QStringView
    #      importedDefaultBinding, NameSpaceImport *nameSpaceImport)
    self._noteCreation(ImportClause, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12ImportClauseC1E11QStringViewPNS0_15NameSpace'
        'ImportE',
        self._addressOf(pool), importedDefaultBinding,
        self._addressOf(nameSpaceImport),
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.NamedImports'])
  @overload(NoneType, str, WAIT['QQmlJS.AST.NamedImports'])
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      importedDefaultBinding: str,
      namedImports: Optional[QQmlJS.AST.NamedImports],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportClause::ImportClause(QStringView
    importedDefaultBinding, NamedImports *namedImports)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importclause.html#ImportClause

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    importedDefaultBinding : str
      Passed on as it is: a QString is made of it for the call.

    namedImports : Optional[QQmlJS.AST.NamedImports]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ImportClause::ImportClause(QStringView
    #      importedDefaultBinding, NamedImports *namedImports)
    self._noteCreation(ImportClause, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST12ImportClauseC1E11QStringViewPNS0_12NamedImpo'
        'rtsE',
        self._addressOf(pool), importedDefaultBinding,
        self._addressOf(namedImports),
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
    Calls Qt's 'void QQmlJS::AST::ImportClause::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importclause.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ImportClause::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST12ImportClause7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST12ImportClause7accept0EPNS0_11BaseVisito'
          'rE')
    self.uglySide.call(ritual, self._addressOf(visitor))
