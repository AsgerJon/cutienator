"""
QQmlJS::AST::Catch binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::Catch to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class Catch(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::Catch: a plain Python object standing in
  front of one C++ QQmlJS::AST::Catch.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's QQmlJS::AST::Catch is
  built on Qt's QQmlJS::AST::Node, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::Catch that has a ritual and that Python
  can call so far, 3 names in all: 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlJS::AST::Catch that Python can read are
  attributes, 6 in all: 'patternElement', 'statement', 'catchToken',
  'lparenToken', 'identifierToken', 'rparenToken'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::Catch is created at the first use, not by
    'QQmlJS::AST::Catch(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::Catch.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::Catch'

  #  A C++ QQmlJS::AST::Catch Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_Catch'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::Catch, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  patternElement = Field()
  statement = Field()
  catchToken = Field()
  lparenToken = Field()
  identifierToken = Field()
  rparenToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @patternElement.GET
  def _getPatternElement(self) -> Optional[QQmlJS.AST.PatternElement]:
    """
    Reads Qt's data member 'QQmlJS::AST::PatternElement *
    QQmlJS::AST::Catch::patternElement'.
    """
    #  reads the data member PatternElement *
    #      QQmlJS::AST::Catch::patternElement
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST5Catch14patternElement',
    )
    return QQmlJS.AST.PatternElement._cuteAt(address)

  @statement.GET
  def _getStatement(self) -> Optional[QQmlJS.AST.Block]:
    """
    Reads Qt's data member 'QQmlJS::AST::Block *
    QQmlJS::AST::Catch::statement'.
    """
    #  reads the data member Block * QQmlJS::AST::Catch::statement
    address = self.uglySide.call('ritual_get_6QQmlJS3AST5Catch9statement')
    return QQmlJS.AST.Block._cuteAt(address)

  @catchToken.GET
  def _getCatchToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Catch::catchToken' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJS::AST::Catch. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation QQmlJS::AST::Catch::catchToken
    address = self.uglySide.call('ritual_get_6QQmlJS3AST5Catch10catchToken')
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lparenToken.GET
  def _getLparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Catch::lparenToken' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJS::AST::Catch. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation QQmlJS::AST::Catch::lparenToken
    address = self.uglySide.call('ritual_get_6QQmlJS3AST5Catch11lparenToken')
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Catch::identifierToken' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlJS::AST::Catch. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::Catch::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST5Catch15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rparenToken.GET
  def _getRparenToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Catch::rparenToken' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJS::AST::Catch. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation QQmlJS::AST::Catch::rparenToken
    address = self.uglySide.call('ritual_get_6QQmlJS3AST5Catch11rparenToken')
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::Catch::firstSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-catch.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::Catch::firstSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST5Catch19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST5Catch19firstSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation QQmlJS::AST::Catch::lastSourceLocation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-catch.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::Catch::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST5Catch18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QQmlJS3AST5Catch18lastSourceLocationEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @patternElement.SET
  def _setPatternElement(self, value: QQmlJS.AST.PatternElement) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::PatternElement *
    QQmlJS::AST::Catch::patternElement'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.PatternElement, NoneType)):
      raise TypeException(
          'patternElement', value, QQmlJS.AST.PatternElement, NoneType)
    #  writes the data member PatternElement *
    #      QQmlJS::AST::Catch::patternElement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST5Catch14patternElement',
        self._addressOf(value),
    )

  @statement.SET
  def _setStatement(self, value: QQmlJS.AST.Block) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Block *
    QQmlJS::AST::Catch::statement'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Block, NoneType)):
      raise TypeException('statement', value, QQmlJS.AST.Block, NoneType)
    #  writes the data member Block * QQmlJS::AST::Catch::statement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST5Catch9statement', self._addressOf(value),
    )

  @catchToken.SET
  def _setCatchToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Catch::catchToken'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('catchToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation QQmlJS::AST::Catch::catchToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST5Catch10catchToken', self._valueOf(value),
    )

  @lparenToken.SET
  def _setLparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Catch::lparenToken'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation QQmlJS::AST::Catch::lparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST5Catch11lparenToken', self._valueOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Catch::identifierToken'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::Catch::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST5Catch15identifierToken',
        self._valueOf(value),
    )

  @rparenToken.SET
  def _setRparenToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::Catch::rparenToken'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rparenToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation QQmlJS::AST::Catch::rparenToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST5Catch11rparenToken', self._valueOf(value),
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
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PatternElement'],
      WAIT['QQmlJS.AST.Block'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PatternElement'], NoneType,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Block'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.PatternElement'], WAIT['QQmlJS.AST.Block'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.PatternElement'], NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.Block'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      p: Optional[QQmlJS.AST.PatternElement],
      stmt: Optional[QQmlJS.AST.Block],
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AST::Catch::Catch(PatternElement
    *p, Block *stmt)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-catch.html#Catch

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    p : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stmt : Optional[QQmlJS.AST.Block]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::Catch::Catch(PatternElement *p, Block *stmt)
    self._noteCreation(Catch, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST5CatchC1EPNS0_14PatternElementEPNS0_5BlockE',
        self._addressOf(pool), self._addressOf(p), self._addressOf(stmt),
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
    Calls Qt's 'void QQmlJS::AST::Catch::accept0(BaseVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-catch.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::Catch::accept0(BaseVisitor *visitor)
    ritual = 'ritual_ZN6QQmlJS3AST5Catch7accept0EPNS0_11BaseVisitorE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST5Catch7accept0EPNS0_11BaseVisitorE'
    self.uglySide.call(ritual, self._addressOf(visitor))
