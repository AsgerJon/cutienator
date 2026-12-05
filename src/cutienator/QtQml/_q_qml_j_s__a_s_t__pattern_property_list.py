"""
QQmlJS::AST::PatternPropertyList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::PatternPropertyList to be private: it declares the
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


class PatternPropertyList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::PatternPropertyList: a plain Python
  object standing in front of one C++ QQmlJS::AST::PatternPropertyList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::PatternPropertyList is built on Qt's QQmlJS::AST::Node, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::PatternPropertyList that has a ritual
  and that Python can call so far, 5 names in all: 'accept0', 'boundNames',
  'finish', 'firstSourceLocation', 'lastSourceLocation'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::PatternPropertyList that Python can read are attributes, 2 in
  all: 'property', 'next'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::PatternPropertyList is created at the first use, not
    by 'QQmlJS::AST::PatternPropertyList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::PatternPropertyList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::PatternPropertyList'

  #  A C++ QQmlJS::AST::PatternPropertyList Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_PatternPropertyList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::PatternPropertyList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  property = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.GET
  def _getProperty(self) -> Optional[QQmlJS.AST.PatternProperty]:
    """
    Reads Qt's data member 'QQmlJS::AST::PatternProperty *
    QQmlJS::AST::PatternPropertyList::property'.
    """
    #  reads the data member PatternProperty *
    #      QQmlJS::AST::PatternPropertyList::property
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST19PatternPropertyList8property',
    )
    return QQmlJS.AST.PatternProperty._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[PatternPropertyList]:
    """
    Reads Qt's data member 'QQmlJS::AST::PatternPropertyList *
    QQmlJS::AST::PatternPropertyList::next'.
    """
    #  reads the data member PatternPropertyList *
    #      QQmlJS::AST::PatternPropertyList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST19PatternPropertyList4next',
    )
    return PatternPropertyList._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::PatternPropertyList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternpropertylist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::PatternPropertyList::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST19PatternPropertyList19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST19PatternPropertyList19firstSourceLocat'
          'ionEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::PatternPropertyList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternpropertylist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::PatternPropertyList::lastSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST19PatternPropertyList18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST19PatternPropertyList18lastSourceLocati'
          'onEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property.SET
  def _setProperty(self, value: QQmlJS.AST.PatternProperty) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::PatternProperty *
    QQmlJS::AST::PatternPropertyList::property'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.PatternProperty, NoneType)):
      raise TypeException(
          'property', value, QQmlJS.AST.PatternProperty, NoneType)
    #  writes the data member PatternProperty *
    #      QQmlJS::AST::PatternPropertyList::property
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST19PatternPropertyList8property',
        self._addressOf(value),
    )

  @next.SET
  def _setNext(self, value: PatternPropertyList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::PatternPropertyList *
    QQmlJS::AST::PatternPropertyList::next'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (PatternPropertyList, NoneType)):
      raise TypeException('next', value, PatternPropertyList, NoneType)
    #  writes the data member PatternPropertyList *
    #      QQmlJS::AST::PatternPropertyList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST19PatternPropertyList4next',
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PatternProperty'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.PatternProperty'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      property: Optional[QQmlJS.AST.PatternProperty],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::PatternPropertyList::PatternPropertyList(PatternProperty
    *property)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternpropertylist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : Optional[QQmlJS.AST.PatternProperty]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::PatternPropertyList::PatternPropertyList(PatternProperty
    #      *property)
    self._noteCreation(PatternPropertyList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST19PatternPropertyListC1EPNS0_15PatternProperty'
        'E',
        self._addressOf(pool), self._addressOf(property),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], THIS, WAIT['QQmlJS.AST.PatternProperty'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], THIS, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType,
      WAIT['QQmlJS.AST.PatternProperty'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, THIS, WAIT['QQmlJS.AST.PatternProperty'])
  @overload(NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.PatternProperty'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[PatternPropertyList],
      property: Optional[QQmlJS.AST.PatternProperty],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::PatternPropertyList::PatternPropertyList(
    PatternPropertyList *previous, PatternProperty *property)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternpropertylist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[PatternPropertyList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : Optional[QQmlJS.AST.PatternProperty]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::PatternPropertyList::PatternPropertyList(
    #      PatternPropertyList *previous, PatternProperty *property)
    self._noteCreation(PatternPropertyList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST19PatternPropertyListC1EPS1_PNS0_15PatternProp'
        'ertyE',
        self._addressOf(pool), self._addressOf(previous),
        self._addressOf(property),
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
    Calls Qt's 'void QQmlJS::AST::PatternPropertyList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternpropertylist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::PatternPropertyList::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST19PatternPropertyList7accept0EPNS0_11BaseVisit'
        'orE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST19PatternPropertyList7accept0EPNS0_11Bas'
          'eVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  @overload(WAIT['QQmlJS.AST.BoundNames'])
  @overload(NoneType)
  def boundNames(self, names: Optional[QQmlJS.AST.BoundNames]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::PatternPropertyList::boundNames(BoundNames
    *names)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternpropertylist.html#boundNames

    Parameters
    ----------

    names : Optional[QQmlJS.AST.BoundNames]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::PatternPropertyList::boundNames(BoundNames *names)
    self.uglySide.call(
        'ritual_ZN6QQmlJS3AST19PatternPropertyList10boundNamesEPNS0_10Bound'
        'NamesE',
        self._addressOf(names),
    )

  def finish(self) -> Optional[PatternPropertyList]:
    """
    Calls Qt's 'PatternPropertyList
    *QQmlJS::AST::PatternPropertyList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternpropertylist.html#finish

    Returns
    -------

    Optional[PatternPropertyList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PatternPropertyList *QQmlJS::AST::PatternPropertyList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST19PatternPropertyList6finishEv',
    )
    return PatternPropertyList._cuteAt(address)
