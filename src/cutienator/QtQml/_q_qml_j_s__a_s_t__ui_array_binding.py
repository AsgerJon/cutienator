"""
QQmlJS::AST::UiArrayBinding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiArrayBinding to be private: it declares the class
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


class UiArrayBinding(QQmlJS.AST.UiObjectMember):
  """
  The cute side of Qt's QQmlJS::AST::UiArrayBinding: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiArrayBinding.

  It is built on the cute 'QQmlJS::AST::UiObjectMember', as Qt's
  QQmlJS::AST::UiArrayBinding is built on Qt's QQmlJS::AST::UiObjectMember,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiArrayBinding that has a ritual and
  that Python can call so far, 3 names in all: 'firstSourceLocation',
  'lastSourceLocation', 'accept0'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlJS::AST::UiArrayBinding that
  Python can read are attributes, 5 in all: 'qualifiedId', 'members',
  'colonToken', 'lbracketToken', 'rbracketToken'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiArrayBinding is created at the first use, not by
    'QQmlJS::AST::UiArrayBinding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiArrayBinding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiArrayBinding'

  #  A C++ QQmlJS::AST::UiArrayBinding Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiArrayBinding'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiArrayBinding, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  qualifiedId = Field()
  members = Field()
  colonToken = Field()
  lbracketToken = Field()
  rbracketToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qualifiedId.GET
  def _getQualifiedId(self) -> Optional[QQmlJS.AST.UiQualifiedId]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiArrayBinding::qualifiedId'.
    """
    #  reads the data member UiQualifiedId *
    #      QQmlJS::AST::UiArrayBinding::qualifiedId
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiArrayBinding11qualifiedId',
    )
    return QQmlJS.AST.UiQualifiedId._cuteAt(address)

  @members.GET
  def _getMembers(self) -> Optional[QQmlJS.AST.UiArrayMemberList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiArrayMemberList *
    QQmlJS::AST::UiArrayBinding::members'.
    """
    #  reads the data member UiArrayMemberList *
    #      QQmlJS::AST::UiArrayBinding::members
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiArrayBinding7members',
    )
    return QQmlJS.AST.UiArrayMemberList._cuteAt(address)

  @colonToken.GET
  def _getColonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiArrayBinding::colonToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiArrayBinding. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiArrayBinding::colonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiArrayBinding10colonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lbracketToken.GET
  def _getLbracketToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiArrayBinding::lbracketToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiArrayBinding. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiArrayBinding::lbracketToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiArrayBinding13lbracketToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rbracketToken.GET
  def _getRbracketToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiArrayBinding::rbracketToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiArrayBinding. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiArrayBinding::rbracketToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14UiArrayBinding13rbracketToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiArrayBinding::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraybinding.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiArrayBinding::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST14UiArrayBinding19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14UiArrayBinding19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiArrayBinding::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraybinding.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiArrayBinding::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST14UiArrayBinding18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14UiArrayBinding18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qualifiedId.SET
  def _setQualifiedId(self, value: QQmlJS.AST.UiQualifiedId) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiQualifiedId *
    QQmlJS::AST::UiArrayBinding::qualifiedId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiQualifiedId, NoneType)):
      raise TypeException(
          'qualifiedId', value, QQmlJS.AST.UiQualifiedId, NoneType)
    #  writes the data member UiQualifiedId *
    #      QQmlJS::AST::UiArrayBinding::qualifiedId
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiArrayBinding11qualifiedId',
        self._addressOf(value),
    )

  @members.SET
  def _setMembers(self, value: QQmlJS.AST.UiArrayMemberList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiArrayMemberList *
    QQmlJS::AST::UiArrayBinding::members'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiArrayMemberList, NoneType)):
      raise TypeException(
          'members', value, QQmlJS.AST.UiArrayMemberList, NoneType)
    #  writes the data member UiArrayMemberList *
    #      QQmlJS::AST::UiArrayBinding::members
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiArrayBinding7members',
        self._addressOf(value),
    )

  @colonToken.SET
  def _setColonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiArrayBinding::colonToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('colonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiArrayBinding::colonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiArrayBinding10colonToken',
        self._valueOf(value),
    )

  @lbracketToken.SET
  def _setLbracketToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiArrayBinding::lbracketToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lbracketToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiArrayBinding::lbracketToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiArrayBinding13lbracketToken',
        self._valueOf(value),
    )

  @rbracketToken.SET
  def _setRbracketToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiArrayBinding::rbracketToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rbracketToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiArrayBinding::rbracketToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14UiArrayBinding13rbracketToken',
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
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiArrayMemberList'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiQualifiedId'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType,
      WAIT['QQmlJS.AST.UiArrayMemberList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.UiQualifiedId'],
      WAIT['QQmlJS.AST.UiArrayMemberList'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.UiQualifiedId'], NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.UiArrayMemberList'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      qualifiedId: Optional[QQmlJS.AST.UiQualifiedId],
      members: Optional[QQmlJS.AST.UiArrayMemberList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiArrayBinding::UiArrayBinding(UiQualifiedId *qualifiedId,
    UiArrayMemberList *members)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraybinding.html#UiArrayBinding

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    qualifiedId : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    members : Optional[QQmlJS.AST.UiArrayMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiArrayBinding::UiArrayBinding(UiQualifiedId
    #      *qualifiedId, UiArrayMemberList *members)
    self._noteCreation(UiArrayBinding, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST14UiArrayBindingC1EPNS0_13UiQualifiedIdEPNS0_1'
        '7UiArrayMemberListE',
        self._addressOf(pool), self._addressOf(qualifiedId),
        self._addressOf(members),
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
    Calls Qt's 'void QQmlJS::AST::UiArrayBinding::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraybinding.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiArrayBinding::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST14UiArrayBinding7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST14UiArrayBinding7accept0EPNS0_11BaseVisi'
          'torE')
    self.uglySide.call(ritual, self._addressOf(visitor))
