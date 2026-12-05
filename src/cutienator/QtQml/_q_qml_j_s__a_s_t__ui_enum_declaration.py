"""
QQmlJS::AST::UiEnumDeclaration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiEnumDeclaration to be private: it declares the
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


class UiEnumDeclaration(QQmlJS.AST.UiObjectMember):
  """
  The cute side of Qt's QQmlJS::AST::UiEnumDeclaration: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiEnumDeclaration.

  It is built on the cute 'QQmlJS::AST::UiObjectMember', as Qt's
  QQmlJS::AST::UiEnumDeclaration is built on Qt's
  QQmlJS::AST::UiObjectMember, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiEnumDeclaration that has a ritual and
  that Python can call so far, 3 names in all: 'firstSourceLocation',
  'lastSourceLocation', 'accept0'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlJS::AST::UiEnumDeclaration that
  Python can read are attributes, 6 in all: 'enumToken', 'identifierToken',
  'lbraceToken', 'rbraceToken', 'name', 'members'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiEnumDeclaration is created at the first use, not
    by 'QQmlJS::AST::UiEnumDeclaration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiEnumDeclaration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiEnumDeclaration'

  #  A C++ QQmlJS::AST::UiEnumDeclaration Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiEnumDeclaration'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiEnumDeclaration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  enumToken = Field()
  identifierToken = Field()
  lbraceToken = Field()
  rbraceToken = Field()
  name = Field()
  members = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @enumToken.GET
  def _getEnumToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumDeclaration::enumToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiEnumDeclaration. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiEnumDeclaration::enumToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiEnumDeclaration9enumToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumDeclaration::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiEnumDeclaration. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiEnumDeclaration::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiEnumDeclaration15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lbraceToken.GET
  def _getLbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumDeclaration::lbraceToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiEnumDeclaration. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiEnumDeclaration::lbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiEnumDeclaration11lbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rbraceToken.GET
  def _getRbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumDeclaration::rbraceToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiEnumDeclaration. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiEnumDeclaration::rbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiEnumDeclaration11rbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::UiEnumDeclaration::name'.
    """
    #  reads the data member QStringView QQmlJS::AST::UiEnumDeclaration::name
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiEnumDeclaration4name',
    )

  @members.GET
  def _getMembers(self) -> Optional[QQmlJS.AST.UiEnumMemberList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiEnumMemberList *
    QQmlJS::AST::UiEnumDeclaration::members'.
    """
    #  reads the data member UiEnumMemberList *
    #      QQmlJS::AST::UiEnumDeclaration::members
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiEnumDeclaration7members',
    )
    return QQmlJS.AST.UiEnumMemberList._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiEnumDeclaration::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienumdeclaration.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiEnumDeclaration::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST17UiEnumDeclaration19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17UiEnumDeclaration19firstSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiEnumDeclaration::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienumdeclaration.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiEnumDeclaration::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST17UiEnumDeclaration18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17UiEnumDeclaration18lastSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @enumToken.SET
  def _setEnumToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumDeclaration::enumToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('enumToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiEnumDeclaration::enumToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiEnumDeclaration9enumToken',
        self._valueOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumDeclaration::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiEnumDeclaration::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiEnumDeclaration15identifierToken',
        self._valueOf(value),
    )

  @lbraceToken.SET
  def _setLbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumDeclaration::lbraceToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiEnumDeclaration::lbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiEnumDeclaration11lbraceToken',
        self._valueOf(value),
    )

  @rbraceToken.SET
  def _setRbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumDeclaration::rbraceToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiEnumDeclaration::rbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiEnumDeclaration11rbraceToken',
        self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::UiEnumDeclaration::name'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::UiEnumDeclaration::name
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiEnumDeclaration4name', value,
    )

  @members.SET
  def _setMembers(self, value: QQmlJS.AST.UiEnumMemberList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiEnumMemberList *
    QQmlJS::AST::UiEnumDeclaration::members'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiEnumMemberList, NoneType)):
      raise TypeException(
          'members', value, QQmlJS.AST.UiEnumMemberList, NoneType)
    #  writes the data member UiEnumMemberList *
    #      QQmlJS::AST::UiEnumDeclaration::members
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiEnumDeclaration7members',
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
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.UiEnumMemberList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType)
  @overload(NoneType, str, WAIT['QQmlJS.AST.UiEnumMemberList'])
  @overload(NoneType, str, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      name: str,
      members: Optional[QQmlJS.AST.UiEnumMemberList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiEnumDeclaration::UiEnumDeclaration(QStringView name,
    UiEnumMemberList *members)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienumdeclaration.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    members : Optional[QQmlJS.AST.UiEnumMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiEnumDeclaration::UiEnumDeclaration(QStringView name,
    #      UiEnumMemberList *members)
    self._noteCreation(UiEnumDeclaration, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17UiEnumDeclarationC1E11QStringViewPNS0_16UiEn'
        'umMemberListE',
        self._addressOf(pool), name, self._addressOf(members),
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
    Calls Qt's 'void QQmlJS::AST::UiEnumDeclaration::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienumdeclaration.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiEnumDeclaration::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST17UiEnumDeclaration7accept0EPNS0_11BaseVisitor'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST17UiEnumDeclaration7accept0EPNS0_11BaseV'
          'isitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
