"""
QQmlJS::AST::ObjectPattern binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ObjectPattern to be private: it declares the class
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

  from ..QtCore import QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ObjectPattern(QQmlJS.AST.Pattern):
  """
  The cute side of Qt's QQmlJS::AST::ObjectPattern: a plain Python object
  standing in front of one C++ QQmlJS::AST::ObjectPattern.

  It is built on the cute 'QQmlJS::AST::Pattern', as Qt's
  QQmlJS::AST::ObjectPattern is built on Qt's QQmlJS::AST::Pattern, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ObjectPattern that has a ritual and
  that Python can call so far, 4 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation',
  'convertLiteralToAssignmentPattern'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QQmlJS::AST::ObjectPattern that
  Python can read are attributes, 3 in all: 'properties', 'lbraceToken',
  'rbraceToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ObjectPattern is created at the first use, not by
    'QQmlJS::AST::ObjectPattern(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ObjectPattern.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ObjectPattern'

  #  What C++ makes a QQmlJS::AST::ObjectPattern of, unasked, where a
  #  QQmlJS::AST::ObjectPattern is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlJS::AST::ObjectPattern is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  A C++ QQmlJS::AST::ObjectPattern Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ObjectPattern'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ObjectPattern, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  properties = Field()
  lbraceToken = Field()
  rbraceToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @properties.GET
  def _getProperties(self) -> Optional[QQmlJS.AST.PatternPropertyList]:
    """
    Reads Qt's data member 'QQmlJS::AST::PatternPropertyList *
    QQmlJS::AST::ObjectPattern::properties'.
    """
    #  reads the data member PatternPropertyList *
    #      QQmlJS::AST::ObjectPattern::properties
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13ObjectPattern10properties',
    )
    return QQmlJS.AST.PatternPropertyList._cuteAt(address)

  @lbraceToken.GET
  def _getLbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ObjectPattern::lbraceToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ObjectPattern. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ObjectPattern::lbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13ObjectPattern11lbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rbraceToken.GET
  def _getRbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ObjectPattern::rbraceToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ObjectPattern. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ObjectPattern::rbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST13ObjectPattern11rbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ObjectPattern::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-objectpattern.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ObjectPattern::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST13ObjectPattern19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST13ObjectPattern19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ObjectPattern::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-objectpattern.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ObjectPattern::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST13ObjectPattern18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST13ObjectPattern18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @properties.SET
  def _setProperties(self, value: QQmlJS.AST.PatternPropertyList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::PatternPropertyList *
    QQmlJS::AST::ObjectPattern::properties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.PatternPropertyList, NoneType)):
      raise TypeException(
          'properties', value, QQmlJS.AST.PatternPropertyList, NoneType)
    #  writes the data member PatternPropertyList *
    #      QQmlJS::AST::ObjectPattern::properties
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13ObjectPattern10properties',
        self._addressOf(value),
    )

  @lbraceToken.SET
  def _setLbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ObjectPattern::lbraceToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ObjectPattern::lbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13ObjectPattern11lbraceToken',
        self._valueOf(value),
    )

  @rbraceToken.SET
  def _setRbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ObjectPattern::rbraceToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ObjectPattern::rbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST13ObjectPattern11rbraceToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'])
  @overload(NoneType)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ObjectPattern::ObjectPattern()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-objectpattern.html#ObjectPattern

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ObjectPattern::ObjectPattern()
    self._noteCreation(ObjectPattern, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST13ObjectPatternC1Ev',
        self._addressOf(pool),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PatternPropertyList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.PatternPropertyList'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      plist: Optional[QQmlJS.AST.PatternPropertyList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ObjectPattern::ObjectPattern(PatternPropertyList *plist)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-objectpattern.html#ObjectPattern

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    plist : Optional[QQmlJS.AST.PatternPropertyList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ObjectPattern::ObjectPattern(PatternPropertyList *plist)
    self._noteCreation(ObjectPattern, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST13ObjectPatternC1EPNS0_19PatternPropertyListE',
        self._addressOf(pool), self._addressOf(plist),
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
    Calls Qt's 'void QQmlJS::AST::ObjectPattern::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-objectpattern.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ObjectPattern::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST13ObjectPattern7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST13ObjectPattern7accept0EPNS0_11BaseVisit'
          'orE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  @overload(WAIT['QQmlJS.SourceLocation'], QString)
  @overload(WAIT['QQmlJS.SourceLocation'], NoneType)
  @overload(NoneType, QString)
  @overload(NoneType, NoneType)
  def convertLiteralToAssignmentPattern(
      self,
      errorLocation: Optional[QQmlJS.SourceLocation],
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlJS::AST::ObjectPattern::convertLiteralToAssignmentPattern(
    SourceLocation *errorLocation, QString *errorMessage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-objectpattern.html

    Parameters
    ----------

    errorLocation : Optional[QQmlJS.SourceLocation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJS::AST::ObjectPattern::convertLiteralToAssignmentPattern(
    #      SourceLocation *errorLocation, QString *errorMessage)
    ritual = (
        'ritual_ZN6QQmlJS3AST13ObjectPattern33convertLiteralToAssignmentPat'
        'ternEPNS_14SourceLocationEP7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST13ObjectPattern33convertLiteralToAssignm'
          'entPatternEPNS_14SourceLocationEP7QString')
    return self.uglySide.call(
        ritual,
        self._addressOf(errorLocation), self._addressOf(errorMessage),
    )
