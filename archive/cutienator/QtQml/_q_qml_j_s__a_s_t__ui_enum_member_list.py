"""
QQmlJS::AST::UiEnumMemberList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiEnumMemberList to be private: it declares the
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


class UiEnumMemberList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiEnumMemberList: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiEnumMemberList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiEnumMemberList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiEnumMemberList that has a ritual and
  that Python can call so far, 4 names in all: 'firstSourceLocation',
  'lastSourceLocation', 'accept0', 'finish'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::UiEnumMemberList that Python can read are attributes, 7 in
  all: 'next', 'member', 'value', 'commaToken', 'memberToken', 'equalToken',
  'valueToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiEnumMemberList is created at the first use, not by
    'QQmlJS::AST::UiEnumMemberList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiEnumMemberList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiEnumMemberList'

  #  A C++ QQmlJS::AST::UiEnumMemberList Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiEnumMemberList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiEnumMemberList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  next = Field()
  member = Field()
  value = Field()
  commaToken = Field()
  memberToken = Field()
  equalToken = Field()
  valueToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[UiEnumMemberList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiEnumMemberList *
    QQmlJS::AST::UiEnumMemberList::next'.
    """
    #  reads the data member UiEnumMemberList *
    #      QQmlJS::AST::UiEnumMemberList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiEnumMemberList4next',
    )
    return UiEnumMemberList._cuteAt(address)

  @member.GET
  def _getMember(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::UiEnumMemberList::member'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::UiEnumMemberList::member
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiEnumMemberList6member',
    )

  @value.GET
  def _getValue(self) -> float:
    """
    Reads Qt's data member 'double QQmlJS::AST::UiEnumMemberList::value'.
    """
    #  reads the data member double QQmlJS::AST::UiEnumMemberList::value
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiEnumMemberList5value',
    )

  @commaToken.GET
  def _getCommaToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumMemberList::commaToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiEnumMemberList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiEnumMemberList::commaToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiEnumMemberList10commaToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @memberToken.GET
  def _getMemberToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumMemberList::memberToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiEnumMemberList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiEnumMemberList::memberToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiEnumMemberList11memberToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @equalToken.GET
  def _getEqualToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumMemberList::equalToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiEnumMemberList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiEnumMemberList::equalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiEnumMemberList10equalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @valueToken.GET
  def _getValueToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumMemberList::valueToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiEnumMemberList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiEnumMemberList::valueToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiEnumMemberList10valueToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiEnumMemberList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienummemberlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiEnumMemberList::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16UiEnumMemberList19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16UiEnumMemberList19firstSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiEnumMemberList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienummemberlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiEnumMemberList::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16UiEnumMemberList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16UiEnumMemberList18lastSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: UiEnumMemberList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiEnumMemberList *
    QQmlJS::AST::UiEnumMemberList::next'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (UiEnumMemberList, NoneType)):
      raise TypeException('next', value, UiEnumMemberList, NoneType)
    #  writes the data member UiEnumMemberList *
    #      QQmlJS::AST::UiEnumMemberList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiEnumMemberList4next',
        self._addressOf(value),
    )

  @member.SET
  def _setMember(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::UiEnumMemberList::member'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('member', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::UiEnumMemberList::member
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiEnumMemberList6member', value,
    )

  @value.SET
  def _setValue(self, value: float) -> None:
    """
    Writes Qt's data member 'double QQmlJS::AST::UiEnumMemberList::value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('value', value, int, float)
    #  writes the data member double QQmlJS::AST::UiEnumMemberList::value
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiEnumMemberList5value', value,
    )

  @commaToken.SET
  def _setCommaToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumMemberList::commaToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('commaToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiEnumMemberList::commaToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiEnumMemberList10commaToken',
        self._valueOf(value),
    )

  @memberToken.SET
  def _setMemberToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumMemberList::memberToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('memberToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiEnumMemberList::memberToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiEnumMemberList11memberToken',
        self._valueOf(value),
    )

  @equalToken.SET
  def _setEqualToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumMemberList::equalToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('equalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiEnumMemberList::equalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiEnumMemberList10equalToken',
        self._valueOf(value),
    )

  @valueToken.SET
  def _setValueToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiEnumMemberList::valueToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('valueToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiEnumMemberList::valueToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiEnumMemberList10valueToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], str)
  @overload(NoneType, str)
  @overload(WAIT['QQmlJS.MemoryPool'], str, float)
  @overload(NoneType, str, float)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      member: str,
      v: float = 0.0,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(QStringView member,
    double v)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienummemberlist.html#UiEnumMemberList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : str
      Passed on as it is: a QString is made of it for the call.

    v : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(QStringView member,
    #      double v)
    self._noteCreation(UiEnumMemberList, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST16UiEnumMemberListC1E11QStringViewd',
        self._addressOf(pool), member, v,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], THIS, str)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, str)
  @overload(NoneType, THIS, str)
  @overload(NoneType, NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[UiEnumMemberList],
      member: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(UiEnumMemberList
    *previous, QStringView member)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienummemberlist.html#UiEnumMemberList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[UiEnumMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(UiEnumMemberList
    #      *previous, QStringView member)
    self._noteCreation(UiEnumMemberList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST16UiEnumMemberListC1EPS1_11QStringView',
        self._addressOf(pool), self._addressOf(previous), member,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], THIS, str, float)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, str, float)
  @overload(NoneType, THIS, str, float)
  @overload(NoneType, NoneType, str, float)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[UiEnumMemberList],
      member: str,
      v: float,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(UiEnumMemberList
    *previous, QStringView member, double v)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienummemberlist.html#UiEnumMemberList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[UiEnumMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : str
      Passed on as it is: a QString is made of it for the call.

    v : float
      Passed on as it is.
    """
    #  QQmlJS::AST::UiEnumMemberList::UiEnumMemberList(UiEnumMemberList
    #      *previous, QStringView member, double v)
    self._noteCreation(UiEnumMemberList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST16UiEnumMemberListC1EPS1_11QStringViewd',
        self._addressOf(pool), self._addressOf(previous), member, v,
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
    Calls Qt's 'void QQmlJS::AST::UiEnumMemberList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienummemberlist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiEnumMemberList::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST16UiEnumMemberList7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST16UiEnumMemberList7accept0EPNS0_11BaseVi'
          'sitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[UiEnumMemberList]:
    """
    Calls Qt's 'UiEnumMemberList *QQmlJS::AST::UiEnumMemberList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uienummemberlist.html#finish

    Returns
    -------

    Optional[UiEnumMemberList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  UiEnumMemberList *QQmlJS::AST::UiEnumMemberList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST16UiEnumMemberList6finishEv',
    )
    return UiEnumMemberList._cuteAt(address)
