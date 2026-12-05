"""
QQmlJS::AST::UiArrayMemberList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiArrayMemberList to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class UiArrayMemberList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiArrayMemberList: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiArrayMemberList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiArrayMemberList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiArrayMemberList that has a ritual and
  that Python can call so far, 4 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'finish'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::UiArrayMemberList that Python can read are attributes, 3 in
  all: 'next', 'member', 'commaToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiArrayMemberList is created at the first use, not
    by 'QQmlJS::AST::UiArrayMemberList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiArrayMemberList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiArrayMemberList'

  #  A C++ QQmlJS::AST::UiArrayMemberList Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiArrayMemberList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiArrayMemberList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  next = Field()
  member = Field()
  commaToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[UiArrayMemberList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiArrayMemberList *
    QQmlJS::AST::UiArrayMemberList::next'.
    """
    #  reads the data member UiArrayMemberList *
    #      QQmlJS::AST::UiArrayMemberList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiArrayMemberList4next',
    )
    return UiArrayMemberList._cuteAt(address)

  @member.GET
  def _getMember(self) -> Optional[QQmlJS.AST.UiObjectMember]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiObjectMember *
    QQmlJS::AST::UiArrayMemberList::member'.
    """
    #  reads the data member UiObjectMember *
    #      QQmlJS::AST::UiArrayMemberList::member
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiArrayMemberList6member',
    )
    return QQmlJS.AST.UiObjectMember._cuteAt(address)

  @commaToken.GET
  def _getCommaToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiArrayMemberList::commaToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiArrayMemberList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiArrayMemberList::commaToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiArrayMemberList10commaToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiArrayMemberList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraymemberlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiArrayMemberList::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST17UiArrayMemberList19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17UiArrayMemberList19firstSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiArrayMemberList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraymemberlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiArrayMemberList::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST17UiArrayMemberList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17UiArrayMemberList18lastSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: UiArrayMemberList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiArrayMemberList *
    QQmlJS::AST::UiArrayMemberList::next'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (UiArrayMemberList, NoneType)):
      raise TypeException('next', value, UiArrayMemberList, NoneType)
    #  writes the data member UiArrayMemberList *
    #      QQmlJS::AST::UiArrayMemberList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiArrayMemberList4next',
        self._addressOf(value),
    )

  @member.SET
  def _setMember(self, value: QQmlJS.AST.UiObjectMember) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiObjectMember *
    QQmlJS::AST::UiArrayMemberList::member'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiObjectMember, NoneType)):
      raise TypeException(
          'member', value, QQmlJS.AST.UiObjectMember, NoneType)
    #  writes the data member UiObjectMember *
    #      QQmlJS::AST::UiArrayMemberList::member
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiArrayMemberList6member',
        self._addressOf(value),
    )

  @commaToken.SET
  def _setCommaToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiArrayMemberList::commaToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('commaToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiArrayMemberList::commaToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiArrayMemberList10commaToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiObjectMember'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.UiObjectMember'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      member: Optional[QQmlJS.AST.UiObjectMember],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiArrayMemberList::UiArrayMemberList(UiObjectMember
    *member)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraymemberlist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[QQmlJS.AST.UiObjectMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiArrayMemberList::UiArrayMemberList(UiObjectMember
    #      *member)
    self._noteCreation(UiArrayMemberList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17UiArrayMemberListC1EPNS0_14UiObjectMemberE',
        self._addressOf(pool), self._addressOf(member),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], THIS, WAIT['QQmlJS.AST.UiObjectMember'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], THIS, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.UiObjectMember'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, THIS, WAIT['QQmlJS.AST.UiObjectMember'])
  @overload(NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.UiObjectMember'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[UiArrayMemberList],
      member: Optional[QQmlJS.AST.UiObjectMember],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiArrayMemberList::UiArrayMemberList(UiArrayMemberList
    *previous, UiObjectMember *member)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraymemberlist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[UiArrayMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[QQmlJS.AST.UiObjectMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiArrayMemberList::UiArrayMemberList(UiArrayMemberList
    #      *previous, UiObjectMember *member)
    self._noteCreation(UiArrayMemberList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17UiArrayMemberListC1EPS1_PNS0_14UiObjectMembe'
        'rE',
        self._addressOf(pool), self._addressOf(previous),
        self._addressOf(member),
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
    Calls Qt's 'void QQmlJS::AST::UiArrayMemberList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraymemberlist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiArrayMemberList::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST17UiArrayMemberList7accept0EPNS0_11BaseVisitor'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST17UiArrayMemberList7accept0EPNS0_11BaseV'
          'isitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[UiArrayMemberList]:
    """
    Calls Qt's 'UiArrayMemberList *QQmlJS::AST::UiArrayMemberList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiarraymemberlist.html#finish

    Returns
    -------

    Optional[UiArrayMemberList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  UiArrayMemberList *QQmlJS::AST::UiArrayMemberList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST17UiArrayMemberList6finishEv',
    )
    return UiArrayMemberList._cuteAt(address)
