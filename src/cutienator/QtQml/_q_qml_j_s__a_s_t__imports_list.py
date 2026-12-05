"""
QQmlJS::AST::ImportsList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ImportsList to be private: it declares the class in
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


class ImportsList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::ImportsList: a plain Python object
  standing in front of one C++ QQmlJS::AST::ImportsList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::ImportsList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ImportsList that has a ritual and that
  Python can call so far, 4 names in all: 'finish', 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QQmlJS::AST::ImportsList
  that Python can read are attributes, 3 in all: 'importSpecifierToken',
  'importSpecifier', 'next'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ImportsList is created at the first use, not by
    'QQmlJS::AST::ImportsList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ImportsList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ImportsList'

  #  A C++ QQmlJS::AST::ImportsList Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ImportsList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ImportsList, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  importSpecifierToken = Field()
  importSpecifier = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importSpecifierToken.GET
  def _getImportSpecifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ImportsList::importSpecifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ImportsList. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ImportsList::importSpecifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11ImportsList20importSpecifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @importSpecifier.GET
  def _getImportSpecifier(self) -> Optional[QQmlJS.AST.ImportSpecifier]:
    """
    Reads Qt's data member 'QQmlJS::AST::ImportSpecifier *
    QQmlJS::AST::ImportsList::importSpecifier'.
    """
    #  reads the data member ImportSpecifier *
    #      QQmlJS::AST::ImportsList::importSpecifier
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST11ImportsList15importSpecifier',
    )
    return QQmlJS.AST.ImportSpecifier._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[ImportsList]:
    """
    Reads Qt's data member 'QQmlJS::AST::ImportsList *
    QQmlJS::AST::ImportsList::next'.
    """
    #  reads the data member ImportsList * QQmlJS::AST::ImportsList::next
    address = self.uglySide.call('ritual_get_6QQmlJS3AST11ImportsList4next')
    return ImportsList._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ImportsList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importslist.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ImportsList::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST11ImportsList19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST11ImportsList19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::ImportsList::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importslist.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ImportsList::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST11ImportsList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST11ImportsList18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @importSpecifierToken.SET
  def _setImportSpecifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ImportsList::importSpecifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'importSpecifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ImportsList::importSpecifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11ImportsList20importSpecifierToken',
        self._valueOf(value),
    )

  @importSpecifier.SET
  def _setImportSpecifier(self, value: QQmlJS.AST.ImportSpecifier) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ImportSpecifier *
    QQmlJS::AST::ImportsList::importSpecifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ImportSpecifier, NoneType)):
      raise TypeException(
          'importSpecifier', value, QQmlJS.AST.ImportSpecifier, NoneType)
    #  writes the data member ImportSpecifier *
    #      QQmlJS::AST::ImportsList::importSpecifier
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11ImportsList15importSpecifier',
        self._addressOf(value),
    )

  @next.SET
  def _setNext(self, value: ImportsList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ImportsList *
    QQmlJS::AST::ImportsList::next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (ImportsList, NoneType)):
      raise TypeException('next', value, ImportsList, NoneType)
    #  writes the data member ImportsList * QQmlJS::AST::ImportsList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11ImportsList4next', self._addressOf(value),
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ImportSpecifier'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.ImportSpecifier'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      importSpecifier: Optional[QQmlJS.AST.ImportSpecifier],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportsList::ImportsList(ImportSpecifier
    *importSpecifier)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importslist.html#ImportsList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    importSpecifier : Optional[QQmlJS.AST.ImportSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ImportsList::ImportsList(ImportSpecifier
    #      *importSpecifier)
    self._noteCreation(ImportsList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST11ImportsListC1EPNS0_15ImportSpecifierE',
        self._addressOf(pool), self._addressOf(importSpecifier),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], THIS, WAIT['QQmlJS.AST.ImportSpecifier'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], THIS, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType,
      WAIT['QQmlJS.AST.ImportSpecifier'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, THIS, WAIT['QQmlJS.AST.ImportSpecifier'])
  @overload(NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.ImportSpecifier'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[ImportsList],
      importSpecifier: Optional[QQmlJS.AST.ImportSpecifier],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ImportsList::ImportsList(ImportsList *previous,
    ImportSpecifier *importSpecifier)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importslist.html#ImportsList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[ImportsList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    importSpecifier : Optional[QQmlJS.AST.ImportSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ImportsList::ImportsList(ImportsList *previous,
    #      ImportSpecifier *importSpecifier)
    self._noteCreation(ImportsList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST11ImportsListC1EPS1_PNS0_15ImportSpecifierE',
        self._addressOf(pool), self._addressOf(previous),
        self._addressOf(importSpecifier),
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

  def finish(self) -> Optional[ImportsList]:
    """
    Calls Qt's 'ImportsList *QQmlJS::AST::ImportsList::finish()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-importslist.html#finish

    Returns
    -------

    Optional[ImportsList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ImportsList *QQmlJS::AST::ImportsList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST11ImportsList6finishEv',
    )
    return ImportsList._cuteAt(address)

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::ImportsList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-importslist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ImportsList::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST11ImportsList7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST11ImportsList7accept0EPNS0_11BaseVisitor'
          'E')
    self.uglySide.call(ritual, self._addressOf(visitor))
