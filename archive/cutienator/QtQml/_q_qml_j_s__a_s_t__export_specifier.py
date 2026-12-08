"""
QQmlJS::AST::ExportSpecifier binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ExportSpecifier to be private: it declares the class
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


class ExportSpecifier(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::ExportSpecifier: a plain Python object
  standing in front of one C++ QQmlJS::AST::ExportSpecifier.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::ExportSpecifier is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ExportSpecifier that has a ritual and
  that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::ExportSpecifier that Python can read are attributes, 4 in all:
  'identifierToken', 'exportedIdentifierToken', 'identifier',
  'exportedIdentifier'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ExportSpecifier is created at the first use, not by
    'QQmlJS::AST::ExportSpecifier(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ExportSpecifier.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ExportSpecifier'

  #  A C++ QQmlJS::AST::ExportSpecifier Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ExportSpecifier'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ExportSpecifier, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  identifierToken = Field()
  exportedIdentifierToken = Field()
  identifier = Field()
  exportedIdentifier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ExportSpecifier::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ExportSpecifier. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ExportSpecifier::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ExportSpecifier15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @exportedIdentifierToken.GET
  def _getExportedIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ExportSpecifier::exportedIdentifierToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::ExportSpecifier. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ExportSpecifier::exportedIdentifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ExportSpecifier23exportedIdentifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifier.GET
  def _getIdentifier(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::ExportSpecifier::identifier'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::ExportSpecifier::identifier
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ExportSpecifier10identifier',
    )

  @exportedIdentifier.GET
  def _getExportedIdentifier(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::ExportSpecifier::exportedIdentifier'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::ExportSpecifier::exportedIdentifier
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ExportSpecifier18exportedIdentifier',
    )

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ExportSpecifier::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportspecifier.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ExportSpecifier::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15ExportSpecifier19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15ExportSpecifier19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ExportSpecifier::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportspecifier.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ExportSpecifier::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15ExportSpecifier18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15ExportSpecifier18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ExportSpecifier::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ExportSpecifier::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ExportSpecifier15identifierToken',
        self._valueOf(value),
    )

  @exportedIdentifierToken.SET
  def _setExportedIdentifierToken(
      self,
      value: QQmlJS.SourceLocation,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ExportSpecifier::exportedIdentifierToken'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'exportedIdentifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ExportSpecifier::exportedIdentifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ExportSpecifier23exportedIdentifierToken',
        self._valueOf(value),
    )

  @identifier.SET
  def _setIdentifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::ExportSpecifier::identifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('identifier', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::ExportSpecifier::identifier
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ExportSpecifier10identifier', value,
    )

  @exportedIdentifier.SET
  def _setExportedIdentifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::ExportSpecifier::exportedIdentifier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('exportedIdentifier', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::ExportSpecifier::exportedIdentifier
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ExportSpecifier18exportedIdentifier', value,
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
      identifier: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExportSpecifier::ExportSpecifier(QStringView identifier)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportspecifier.html#ExportSpecifier

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    identifier : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::ExportSpecifier::ExportSpecifier(QStringView identifier)
    self._noteCreation(ExportSpecifier, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST15ExportSpecifierC1E11QStringView',
        self._addressOf(pool), identifier,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], str, str)
  @overload(NoneType, str, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      identifier: str,
      exportedIdentifier: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExportSpecifier::ExportSpecifier(QStringView identifier,
    QStringView exportedIdentifier)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportspecifier.html#ExportSpecifier

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    identifier : str
      Passed on as it is: a QString is made of it for the call.

    exportedIdentifier : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::ExportSpecifier::ExportSpecifier(QStringView identifier,
    #      QStringView exportedIdentifier)
    self._noteCreation(ExportSpecifier, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST15ExportSpecifierC1E11QStringViewS2_',
        self._addressOf(pool), identifier, exportedIdentifier,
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
    Calls Qt's 'void QQmlJS::AST::ExportSpecifier::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-exportspecifier.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ExportSpecifier::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST15ExportSpecifier7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15ExportSpecifier7accept0EPNS0_11BaseVis'
          'itorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
