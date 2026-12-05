"""
QQmlJS::AST::NamedImports binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::NamedImports to be private: it declares the class in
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


class NamedImports(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::NamedImports: a plain Python object
  standing in front of one C++ QQmlJS::AST::NamedImports.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::NamedImports is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::NamedImports that has a ritual and that
  Python can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QQmlJS::AST::NamedImports that Python
  can read are attributes, 3 in all: 'leftBraceToken', 'rightBraceToken',
  'importsList'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::NamedImports is created at the first use, not by
    'QQmlJS::AST::NamedImports(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::NamedImports.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::NamedImports'

  #  What C++ makes a QQmlJS::AST::NamedImports of, unasked, where a
  #  QQmlJS::AST::NamedImports is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQmlJS::AST::NamedImports is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  A C++ QQmlJS::AST::NamedImports Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_NamedImports'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::NamedImports, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  leftBraceToken = Field()
  rightBraceToken = Field()
  importsList = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @leftBraceToken.GET
  def _getLeftBraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::NamedImports::leftBraceToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::NamedImports. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::NamedImports::leftBraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12NamedImports14leftBraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rightBraceToken.GET
  def _getRightBraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::NamedImports::rightBraceToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::NamedImports. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::NamedImports::rightBraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12NamedImports15rightBraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @importsList.GET
  def _getImportsList(self) -> Optional[QQmlJS.AST.ImportsList]:
    """
    Reads Qt's data member 'QQmlJS::AST::ImportsList *
    QQmlJS::AST::NamedImports::importsList'.
    """
    #  reads the data member ImportsList *
    #      QQmlJS::AST::NamedImports::importsList
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST12NamedImports11importsList',
    )
    return QQmlJS.AST.ImportsList._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::NamedImports::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-namedimports.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::NamedImports::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12NamedImports19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12NamedImports19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::NamedImports::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-namedimports.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::NamedImports::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST12NamedImports18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST12NamedImports18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @leftBraceToken.SET
  def _setLeftBraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::NamedImports::leftBraceToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('leftBraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::NamedImports::leftBraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12NamedImports14leftBraceToken',
        self._valueOf(value),
    )

  @rightBraceToken.SET
  def _setRightBraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::NamedImports::rightBraceToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rightBraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::NamedImports::rightBraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12NamedImports15rightBraceToken',
        self._valueOf(value),
    )

  @importsList.SET
  def _setImportsList(self, value: QQmlJS.AST.ImportsList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ImportsList *
    QQmlJS::AST::NamedImports::importsList'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ImportsList, NoneType)):
      raise TypeException(
          'importsList', value, QQmlJS.AST.ImportsList, NoneType)
    #  writes the data member ImportsList *
    #      QQmlJS::AST::NamedImports::importsList
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST12NamedImports11importsList',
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

  @overload(WAIT['QQmlJS.MemoryPool'])
  @overload(NoneType)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::NamedImports::NamedImports()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-namedimports.html#NamedImports

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::NamedImports::NamedImports()
    self._noteCreation(NamedImports, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST12NamedImportsC1Ev',
        self._addressOf(pool),
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ImportsList'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.ImportsList'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      importsList: Optional[QQmlJS.AST.ImportsList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::NamedImports::NamedImports(ImportsList *importsList)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-namedimports.html#NamedImports

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    importsList : Optional[QQmlJS.AST.ImportsList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::NamedImports::NamedImports(ImportsList *importsList)
    self._noteCreation(NamedImports, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST12NamedImportsC1EPNS0_11ImportsListE',
        self._addressOf(pool), self._addressOf(importsList),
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
    Calls Qt's 'void QQmlJS::AST::NamedImports::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-namedimports.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::NamedImports::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST12NamedImports7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST12NamedImports7accept0EPNS0_11BaseVisito'
          'rE')
    self.uglySide.call(ritual, self._addressOf(visitor))
