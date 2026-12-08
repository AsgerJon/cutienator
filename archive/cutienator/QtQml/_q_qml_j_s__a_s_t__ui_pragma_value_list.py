"""
QQmlJS::AST::UiPragmaValueList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiPragmaValueList to be private: it declares the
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


class UiPragmaValueList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiPragmaValueList: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiPragmaValueList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiPragmaValueList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiPragmaValueList that has a ritual and
  that Python can call so far, 4 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'finish'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::UiPragmaValueList that Python can read are attributes, 3 in
  all: 'value', 'next', 'location'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiPragmaValueList is created at the first use, not
    by 'QQmlJS::AST::UiPragmaValueList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiPragmaValueList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiPragmaValueList'

  #  A C++ QQmlJS::AST::UiPragmaValueList Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiPragmaValueList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiPragmaValueList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  value = Field()
  next = Field()
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::UiPragmaValueList::value'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::UiPragmaValueList::value
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiPragmaValueList5value',
    )

  @next.GET
  def _getNext(self) -> Optional[UiPragmaValueList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiPragmaValueList *
    QQmlJS::AST::UiPragmaValueList::next'.
    """
    #  reads the data member UiPragmaValueList *
    #      QQmlJS::AST::UiPragmaValueList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiPragmaValueList4next',
    )
    return UiPragmaValueList._cuteAt(address)

  @location.GET
  def _getLocation(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPragmaValueList::location' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiPragmaValueList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiPragmaValueList::location
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiPragmaValueList8location',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPragmaValueList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipragmavaluelist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPragmaValueList::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST17UiPragmaValueList19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17UiPragmaValueList19firstSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiPragmaValueList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipragmavaluelist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiPragmaValueList::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST17UiPragmaValueList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17UiPragmaValueList18lastSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::UiPragmaValueList::value'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('value', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::UiPragmaValueList::value
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiPragmaValueList5value', value,
    )

  @next.SET
  def _setNext(self, value: UiPragmaValueList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiPragmaValueList *
    QQmlJS::AST::UiPragmaValueList::next'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (UiPragmaValueList, NoneType)):
      raise TypeException('next', value, UiPragmaValueList, NoneType)
    #  writes the data member UiPragmaValueList *
    #      QQmlJS::AST::UiPragmaValueList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiPragmaValueList4next',
        self._addressOf(value),
    )

  @location.SET
  def _setLocation(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiPragmaValueList::location'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('location', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiPragmaValueList::location
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiPragmaValueList8location',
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
  def __init__(self, pool: Optional[QQmlJS.MemoryPool], value: str) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiPragmaValueList::UiPragmaValueList(QStringView value)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipragmavaluelist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::UiPragmaValueList::UiPragmaValueList(QStringView value)
    self._noteCreation(UiPragmaValueList, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST17UiPragmaValueListC1E11QStringView',
        self._addressOf(pool), value,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], THIS, str)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, str)
  @overload(NoneType, THIS, str)
  @overload(NoneType, NoneType, str)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[UiPragmaValueList],
      value: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiPragmaValueList::UiPragmaValueList(UiPragmaValueList
    *previous, QStringView value)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipragmavaluelist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[UiPragmaValueList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJS::AST::UiPragmaValueList::UiPragmaValueList(UiPragmaValueList
    #      *previous, QStringView value)
    self._noteCreation(UiPragmaValueList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17UiPragmaValueListC1EPS1_11QStringView',
        self._addressOf(pool), self._addressOf(previous), value,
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
    Calls Qt's 'void QQmlJS::AST::UiPragmaValueList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipragmavaluelist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiPragmaValueList::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST17UiPragmaValueList7accept0EPNS0_11BaseVisitor'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST17UiPragmaValueList7accept0EPNS0_11BaseV'
          'isitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[UiPragmaValueList]:
    """
    Calls Qt's 'UiPragmaValueList *QQmlJS::AST::UiPragmaValueList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uipragmavaluelist.html#finish

    Returns
    -------

    Optional[UiPragmaValueList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  UiPragmaValueList *QQmlJS::AST::UiPragmaValueList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST17UiPragmaValueList6finishEv',
    )
    return UiPragmaValueList._cuteAt(address)
