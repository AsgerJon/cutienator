"""
QQmlJS::AST::ClassExpression binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ClassExpression to be private: it declares the class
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


class ClassExpression(QQmlJS.AST.ExpressionNode):
  """
  The cute side of Qt's QQmlJS::AST::ClassExpression: a plain Python object
  standing in front of one C++ QQmlJS::AST::ClassExpression.

  It is built on the cute 'QQmlJS::AST::ExpressionNode', as Qt's
  QQmlJS::AST::ClassExpression is built on Qt's QQmlJS::AST::ExpressionNode,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ClassExpression that has a ritual and
  that Python can call so far, 4 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'asClassDefinition'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::ClassExpression that Python can read are attributes, 7 in all:
  'name', 'heritage', 'elements', 'classToken', 'identifierToken',
  'lbraceToken', 'rbraceToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ClassExpression is created at the first use, not by
    'QQmlJS::AST::ClassExpression(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ClassExpression.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ClassExpression'

  #  A C++ QQmlJS::AST::ClassExpression Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ClassExpression'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::ClassExpression, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  heritage = Field()
  elements = Field()
  classToken = Field()
  identifierToken = Field()
  lbraceToken = Field()
  rbraceToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QStringView QQmlJS::AST::ClassExpression::name'.
    """
    #  reads the data member QStringView QQmlJS::AST::ClassExpression::name
    return self.uglySide.call('ritual_get_6QQmlJS3AST15ClassExpression4name')

  @heritage.GET
  def _getHeritage(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ClassExpression::heritage'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::ClassExpression::heritage
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ClassExpression8heritage',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @elements.GET
  def _getElements(self) -> Optional[QQmlJS.AST.ClassElementList]:
    """
    Reads Qt's data member 'QQmlJS::AST::ClassElementList *
    QQmlJS::AST::ClassExpression::elements'.
    """
    #  reads the data member ClassElementList *
    #      QQmlJS::AST::ClassExpression::elements
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ClassExpression8elements',
    )
    return QQmlJS.AST.ClassElementList._cuteAt(address)

  @classToken.GET
  def _getClassToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ClassExpression::classToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ClassExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ClassExpression::classToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ClassExpression10classToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ClassExpression::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::ClassExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ClassExpression::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ClassExpression15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @lbraceToken.GET
  def _getLbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ClassExpression::lbraceToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ClassExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ClassExpression::lbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ClassExpression11lbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @rbraceToken.GET
  def _getRbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ClassExpression::rbraceToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::ClassExpression. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::ClassExpression::rbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15ClassExpression11rbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ClassExpression::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-classexpression.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ClassExpression::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15ClassExpression19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15ClassExpression19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::ClassExpression::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-classexpression.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::ClassExpression::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15ClassExpression18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15ClassExpression18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QQmlJS::AST::ClassExpression::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QStringView QQmlJS::AST::ClassExpression::name
    self.uglySide.call('ritual_set_6QQmlJS3AST15ClassExpression4name', value)

  @heritage.SET
  def _setHeritage(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::ClassExpression::heritage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'heritage', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::ClassExpression::heritage
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ClassExpression8heritage',
        self._addressOf(value),
    )

  @elements.SET
  def _setElements(self, value: QQmlJS.AST.ClassElementList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ClassElementList *
    QQmlJS::AST::ClassExpression::elements'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ClassElementList, NoneType)):
      raise TypeException(
          'elements', value, QQmlJS.AST.ClassElementList, NoneType)
    #  writes the data member ClassElementList *
    #      QQmlJS::AST::ClassExpression::elements
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ClassExpression8elements',
        self._addressOf(value),
    )

  @classToken.SET
  def _setClassToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ClassExpression::classToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('classToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ClassExpression::classToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ClassExpression10classToken',
        self._valueOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ClassExpression::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ClassExpression::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ClassExpression15identifierToken',
        self._valueOf(value),
    )

  @lbraceToken.SET
  def _setLbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ClassExpression::lbraceToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ClassExpression::lbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ClassExpression11lbraceToken',
        self._valueOf(value),
    )

  @rbraceToken.SET
  def _setRbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::ClassExpression::rbraceToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::ClassExpression::rbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15ClassExpression11rbraceToken',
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
      WAIT['QQmlJS.MemoryPool'], str, QQmlJS.AST.ExpressionNode,
      WAIT['QQmlJS.AST.ClassElementList'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, QQmlJS.AST.ExpressionNode, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, NoneType,
      WAIT['QQmlJS.AST.ClassElementList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType, NoneType)
  @overload(
      NoneType, str, QQmlJS.AST.ExpressionNode,
      WAIT['QQmlJS.AST.ClassElementList'],
  )
  @overload(NoneType, str, QQmlJS.AST.ExpressionNode, NoneType)
  @overload(NoneType, str, NoneType, WAIT['QQmlJS.AST.ClassElementList'])
  @overload(NoneType, str, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      n: str,
      heritage: Optional[QQmlJS.AST.ExpressionNode],
      elements: Optional[QQmlJS.AST.ClassElementList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ClassExpression::ClassExpression(QStringView n,
    ExpressionNode *heritage, ClassElementList *elements)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-classexpression.html#ClassExpression

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : str
      Passed on as it is: a QString is made of it for the call.

    heritage : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elements : Optional[QQmlJS.AST.ClassElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ClassExpression::ClassExpression(QStringView n,
    #      ExpressionNode *heritage, ClassElementList *elements)
    self._noteCreation(ClassExpression, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST15ClassExpressionC1E11QStringViewPNS0_14Expres'
        'sionNodeEPNS0_16ClassElementListE',
        self._addressOf(pool), n, self._addressOf(heritage),
        self._addressOf(elements),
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
    Calls Qt's 'void QQmlJS::AST::ClassExpression::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-classexpression.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ClassExpression::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST15ClassExpression7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15ClassExpression7accept0EPNS0_11BaseVis'
          'itorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def asClassDefinition(self) -> Optional[ClassExpression]:
    """
    Calls Qt's 'ClassExpression
    *QQmlJS::AST::ClassExpression::asClassDefinition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-classexpression.html#asClassDefinition

    Returns
    -------

    Optional[ClassExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ClassExpression *QQmlJS::AST::ClassExpression::asClassDefinition()
    ritual = 'ritual_ZN6QQmlJS3AST15ClassExpression17asClassDefinitionEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15ClassExpression17asClassDefinitionEv')
    address = self.uglySide.call(ritual)
    return ClassExpression._cuteAt(address)
