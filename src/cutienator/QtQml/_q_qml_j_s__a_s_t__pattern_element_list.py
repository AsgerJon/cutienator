"""
QQmlJS::AST::PatternElementList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::PatternElementList to be private: it declares the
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


class PatternElementList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::PatternElementList: a plain Python
  object standing in front of one C++ QQmlJS::AST::PatternElementList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::PatternElementList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::PatternElementList that has a ritual
  and that Python can call so far, 6 names in all: 'append', 'finish',
  'accept0', 'boundNames', 'firstSourceLocation', 'lastSourceLocation'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::PatternElementList that Python can read are attributes, 4 in
  all: 'elision', 'element', 'next', 'commaToken'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::PatternElementList is created at the first use, not
    by 'QQmlJS::AST::PatternElementList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::PatternElementList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::PatternElementList'

  #  A C++ QQmlJS::AST::PatternElementList Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_PatternElementList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::PatternElementList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  elision = Field()
  element = Field()
  next = Field()
  commaToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elision.GET
  def _getElision(self) -> Optional[QQmlJS.AST.Elision]:
    """
    Reads Qt's data member 'QQmlJS::AST::Elision *
    QQmlJS::AST::PatternElementList::elision'.
    """
    #  reads the data member Elision *
    #      QQmlJS::AST::PatternElementList::elision
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18PatternElementList7elision',
    )
    return QQmlJS.AST.Elision._cuteAt(address)

  @element.GET
  def _getElement(self) -> Optional[QQmlJS.AST.PatternElement]:
    """
    Reads Qt's data member 'QQmlJS::AST::PatternElement *
    QQmlJS::AST::PatternElementList::element'.
    """
    #  reads the data member PatternElement *
    #      QQmlJS::AST::PatternElementList::element
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18PatternElementList7element',
    )
    return QQmlJS.AST.PatternElement._cuteAt(address)

  @next.GET
  def _getNext(self) -> Optional[PatternElementList]:
    """
    Reads Qt's data member 'QQmlJS::AST::PatternElementList *
    QQmlJS::AST::PatternElementList::next'.
    """
    #  reads the data member PatternElementList *
    #      QQmlJS::AST::PatternElementList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18PatternElementList4next',
    )
    return PatternElementList._cuteAt(address)

  @commaToken.GET
  def _getCommaToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternElementList::commaToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::PatternElementList. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::PatternElementList::commaToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18PatternElementList10commaToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::PatternElementList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelementlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::PatternElementList::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST18PatternElementList19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST18PatternElementList19firstSourceLocati'
          'onEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::PatternElementList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelementlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::PatternElementList::lastSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST18PatternElementList18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST18PatternElementList18lastSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @elision.SET
  def _setElision(self, value: QQmlJS.AST.Elision) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Elision *
    QQmlJS::AST::PatternElementList::elision'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Elision, NoneType)):
      raise TypeException('elision', value, QQmlJS.AST.Elision, NoneType)
    #  writes the data member Elision *
    #      QQmlJS::AST::PatternElementList::elision
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18PatternElementList7elision',
        self._addressOf(value),
    )

  @element.SET
  def _setElement(self, value: QQmlJS.AST.PatternElement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::PatternElement *
    QQmlJS::AST::PatternElementList::element'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.PatternElement, NoneType)):
      raise TypeException(
          'element', value, QQmlJS.AST.PatternElement, NoneType)
    #  writes the data member PatternElement *
    #      QQmlJS::AST::PatternElementList::element
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18PatternElementList7element',
        self._addressOf(value),
    )

  @next.SET
  def _setNext(self, value: PatternElementList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::PatternElementList *
    QQmlJS::AST::PatternElementList::next'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (PatternElementList, NoneType)):
      raise TypeException('next', value, PatternElementList, NoneType)
    #  writes the data member PatternElementList *
    #      QQmlJS::AST::PatternElementList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18PatternElementList4next',
        self._addressOf(value),
    )

  @commaToken.SET
  def _setCommaToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternElementList::commaToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('commaToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::PatternElementList::commaToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18PatternElementList10commaToken',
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
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.Elision'],
      WAIT['QQmlJS.AST.PatternElement'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.Elision'], NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.PatternElement'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.Elision'],
      WAIT['QQmlJS.AST.PatternElement'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.Elision'], NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.PatternElement'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      elision: Optional[QQmlJS.AST.Elision],
      element: Optional[QQmlJS.AST.PatternElement],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::PatternElementList::PatternElementList(Elision *elision,
    PatternElement *element)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelementlist.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elision : Optional[QQmlJS.AST.Elision]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    element : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::PatternElementList::PatternElementList(Elision *elision,
    #      PatternElement *element)
    self._noteCreation(PatternElementList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST18PatternElementListC1EPNS0_7ElisionEPNS0_14Pa'
        'tternElementE',
        self._addressOf(pool), self._addressOf(elision),
        self._addressOf(element),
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

  @overload(THIS)
  @overload(NoneType)
  def append(
      self,
      n: Optional[PatternElementList],
  ) -> Optional[PatternElementList]:
    """
    Calls Qt's 'PatternElementList
    *QQmlJS::AST::PatternElementList::append(PatternElementList *n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelementlist.html#append

    Parameters
    ----------

    n : Optional[PatternElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[PatternElementList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PatternElementList
    #      *QQmlJS::AST::PatternElementList::append(PatternElementList *n)
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST18PatternElementList6appendEPS1_',
        self._addressOf(n),
    )
    return PatternElementList._cuteAt(address)

  def finish(self) -> Optional[PatternElementList]:
    """
    Calls Qt's 'PatternElementList
    *QQmlJS::AST::PatternElementList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelementlist.html#finish

    Returns
    -------

    Optional[PatternElementList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PatternElementList *QQmlJS::AST::PatternElementList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST18PatternElementList6finishEv',
    )
    return PatternElementList._cuteAt(address)

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::PatternElementList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelementlist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::PatternElementList::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST18PatternElementList7accept0EPNS0_11BaseVisito'
        'rE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST18PatternElementList7accept0EPNS0_11Base'
          'VisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  @overload(WAIT['QQmlJS.AST.BoundNames'])
  @overload(NoneType)
  def boundNames(self, names: Optional[QQmlJS.AST.BoundNames]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::PatternElementList::boundNames(BoundNames
    *names)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelementlist.html#boundNames

    Parameters
    ----------

    names : Optional[QQmlJS.AST.BoundNames]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::PatternElementList::boundNames(BoundNames *names)
    self.uglySide.call(
        'ritual_ZN6QQmlJS3AST18PatternElementList10boundNamesEPNS0_10BoundN'
        'amesE',
        self._addressOf(names),
    )
