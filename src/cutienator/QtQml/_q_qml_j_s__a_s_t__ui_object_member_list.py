"""
QQmlJS::AST::UiObjectMemberList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiObjectMemberList to be private: it declares the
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


class UiObjectMemberList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiObjectMemberList: a plain Python
  object standing in front of one C++ QQmlJS::AST::UiObjectMemberList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiObjectMemberList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiObjectMemberList that has a ritual
  and that Python can call so far, 4 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'finish'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::UiObjectMemberList that Python can read are attributes, 2 in
  all: 'next', 'member'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiObjectMemberList is created at the first use, not
    by 'QQmlJS::AST::UiObjectMemberList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiObjectMemberList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiObjectMemberList'

  #  A C++ QQmlJS::AST::UiObjectMemberList Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiObjectMemberList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiObjectMemberList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  next = Field()
  member = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[UiObjectMemberList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiObjectMemberList *
    QQmlJS::AST::UiObjectMemberList::next'.
    """
    #  reads the data member UiObjectMemberList *
    #      QQmlJS::AST::UiObjectMemberList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18UiObjectMemberList4next',
    )
    return UiObjectMemberList._cuteAt(address)

  @member.GET
  def _getMember(self) -> Optional[QQmlJS.AST.UiObjectMember]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiObjectMember *
    QQmlJS::AST::UiObjectMemberList::member'.
    """
    #  reads the data member UiObjectMember *
    #      QQmlJS::AST::UiObjectMemberList::member
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18UiObjectMemberList6member',
    )
    return QQmlJS.AST.UiObjectMember._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiObjectMemberList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmemberlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiObjectMemberList::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST18UiObjectMemberList19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST18UiObjectMemberList19firstSourceLocati'
          'onEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiObjectMemberList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmemberlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiObjectMemberList::lastSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST18UiObjectMemberList18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST18UiObjectMemberList18lastSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: UiObjectMemberList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiObjectMemberList *
    QQmlJS::AST::UiObjectMemberList::next'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (UiObjectMemberList, NoneType)):
      raise TypeException('next', value, UiObjectMemberList, NoneType)
    #  writes the data member UiObjectMemberList *
    #      QQmlJS::AST::UiObjectMemberList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18UiObjectMemberList4next',
        self._addressOf(value),
    )

  @member.SET
  def _setMember(self, value: QQmlJS.AST.UiObjectMember) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiObjectMember *
    QQmlJS::AST::UiObjectMemberList::member'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiObjectMember, NoneType)):
      raise TypeException(
          'member', value, QQmlJS.AST.UiObjectMember, NoneType)
    #  writes the data member UiObjectMember *
    #      QQmlJS::AST::UiObjectMemberList::member
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18UiObjectMemberList6member',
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
    'QQmlJS::AST::UiObjectMemberList::UiObjectMemberList(UiObjectMember
    *member)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmemberlist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[QQmlJS.AST.UiObjectMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiObjectMemberList::UiObjectMemberList(UiObjectMember
    #      *member)
    self._noteCreation(UiObjectMemberList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST18UiObjectMemberListC1EPNS0_14UiObjectMemberE',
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
      previous: Optional[UiObjectMemberList],
      member: Optional[QQmlJS.AST.UiObjectMember],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiObjectMemberList::UiObjectMemberList(UiObjectMemberList
    *previous, UiObjectMember *member)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmemberlist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[UiObjectMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[QQmlJS.AST.UiObjectMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiObjectMemberList::UiObjectMemberList(UiObjectMemberList
    #      *previous, UiObjectMember *member)
    self._noteCreation(UiObjectMemberList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST18UiObjectMemberListC1EPS1_PNS0_14UiObjectMemb'
        'erE',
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
    Calls Qt's 'void QQmlJS::AST::UiObjectMemberList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmemberlist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiObjectMemberList::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST18UiObjectMemberList7accept0EPNS0_11BaseVisito'
        'rE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST18UiObjectMemberList7accept0EPNS0_11Base'
          'VisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[UiObjectMemberList]:
    """
    Calls Qt's 'UiObjectMemberList
    *QQmlJS::AST::UiObjectMemberList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectmemberlist.html#finish

    Returns
    -------

    Optional[UiObjectMemberList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  UiObjectMemberList *QQmlJS::AST::UiObjectMemberList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST18UiObjectMemberList6finishEv',
    )
    return UiObjectMemberList._cuteAt(address)
