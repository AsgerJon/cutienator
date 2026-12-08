"""
QQmlJS::AST::PatternElement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::PatternElement to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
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


class PatternElement(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::PatternElement: a plain Python object
  standing in front of one C++ QQmlJS::AST::PatternElement.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::PatternElement is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::PatternElement that has a ritual and
  that Python can call so far, 12 names in all: 'unwrapInitializer',
  'accept0', 'convertLiteralToAssignmentPattern', 'firstSourceLocation',
  'lastSourceLocation', 'destructuringTarget', 'destructuringPattern',
  'elementList', 'propertyList', 'isVariableDeclaration',
  'isLexicallyScoped', 'boundNames'. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QQmlJS::AST::PatternElement that
  Python can read are attributes, 11 in all: 'identifierToken', 'equalToken',
  'bindingIdentifier', 'bindingTarget', 'initializer', 'type',
  'typeAnnotation', 'declarationKindToken', 'scope', 'isForDeclaration',
  'isInjectedSignalParameter'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::PatternElement is created at the first use, not by
    'QQmlJS::AST::PatternElement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::PatternElement.
  """

  #  The enums Qt writes inside QQmlJS::AST::PatternElement, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Type(CuteNum):
    """
    The enum 'QQmlJS::AST::PatternElement::Type' of Qt, with the 7 names Qt
    gives in it.
    """

    Literal = Kee[int](0)
    Method = Kee[int](1)
    Getter = Kee[int](2)
    Setter = Kee[int](3)
    SpreadElement = Kee[int](4)
    RestElement = Kee[int](4)
    Binding = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::PatternElement'

  #  What C++ makes a QQmlJS::AST::PatternElement of, unasked, where a
  #  QQmlJS::AST::PatternElement is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlJS::AST::PatternElement is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  A C++ QQmlJS::AST::PatternElement Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_PatternElement'

  #  The functions Qt calls itself that QQmlJS::AST::PatternElement is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'convertLiteralToAssignmentPattern': (
          ('_ZN6QQmlJS3AST14PatternElement33convertLiteralToAssignmentPatte'
           'rnEPNS_14SourceLocationEP7QString',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.SourceLocation'),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
      'boundNames': (
          ('_ZN6QQmlJS3AST14PatternElement10boundNamesEPNS0_10BoundNamesE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.BoundNames'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::PatternElement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  identifierToken = Field()
  equalToken = Field()
  bindingIdentifier = Field()
  bindingTarget = Field()
  initializer = Field()
  type = Field()
  typeAnnotation = Field()
  declarationKindToken = Field()
  scope = Field()
  isForDeclaration = Field()
  isInjectedSignalParameter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternElement::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::PatternElement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::PatternElement::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @equalToken.GET
  def _getEqualToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternElement::equalToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::PatternElement. It keeps this object alive while it is held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::PatternElement::equalToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement10equalToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @bindingIdentifier.GET
  def _getBindingIdentifier(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::PatternElement::bindingIdentifier'.
    """
    #  reads the data member QStringView
    #      QQmlJS::AST::PatternElement::bindingIdentifier
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement17bindingIdentifier',
    )

  @bindingTarget.GET
  def _getBindingTarget(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::PatternElement::bindingTarget'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::PatternElement::bindingTarget
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement13bindingTarget',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @initializer.GET
  def _getInitializer(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Reads Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::PatternElement::initializer'.
    """
    #  reads the data member ExpressionNode *
    #      QQmlJS::AST::PatternElement::initializer
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement11initializer',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QQmlJS::AST::PatternElement::Type
    QQmlJS::AST::PatternElement::type'.
    """
    #  reads the data member Type QQmlJS::AST::PatternElement::type
    return PatternElement.Type(self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement4type',
    ))

  @typeAnnotation.GET
  def _getTypeAnnotation(self) -> Optional[QQmlJS.AST.TypeAnnotation]:
    """
    Reads Qt's data member 'QQmlJS::AST::TypeAnnotation *
    QQmlJS::AST::PatternElement::typeAnnotation'.
    """
    #  reads the data member TypeAnnotation *
    #      QQmlJS::AST::PatternElement::typeAnnotation
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement14typeAnnotation',
    )
    return QQmlJS.AST.TypeAnnotation._cuteAt(address)

  @declarationKindToken.GET
  def _getDeclarationKindToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternElement::declarationKindToken' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJS::AST::PatternElement. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::PatternElement::declarationKindToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement20declarationKindToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @scope.GET
  def _getScope(self) -> QQmlJS.AST.VariableScope:
    """
    Reads Qt's data member 'QQmlJS::AST::VariableScope
    QQmlJS::AST::PatternElement::scope'.
    """
    #  reads the data member VariableScope QQmlJS::AST::PatternElement::scope
    return QQmlJS.AST.VariableScope(self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement5scope',
    ))

  @isForDeclaration.GET
  def _getIsForDeclaration(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::PatternElement::isForDeclaration'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::PatternElement::isForDeclaration
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement16isForDeclaration',
    )

  @isInjectedSignalParameter.GET
  def _getIsInjectedSignalParameter(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJS::AST::PatternElement::isInjectedSignalParameter'.
    """
    #  reads the data member bool
    #      QQmlJS::AST::PatternElement::isInjectedSignalParameter
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST14PatternElement25isInjectedSignalParameter',
    )

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::PatternElement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::PatternElement::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST14PatternElement19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14PatternElement19firstSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::PatternElement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::PatternElement::lastSourceLocation() const
    ritual = 'ritual_ZNK6QQmlJS3AST14PatternElement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST14PatternElement18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def destructuringTarget(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Calls Qt's 'ExpressionNode
    *QQmlJS::AST::PatternElement::destructuringTarget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#destructuringTarget

    Returns
    -------

    Optional[QQmlJS.AST.ExpressionNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ExpressionNode *QQmlJS::AST::PatternElement::destructuringTarget()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14PatternElement19destructuringTargetEv',
    )
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  def destructuringPattern(self) -> Optional[QQmlJS.AST.Pattern]:
    """
    Calls Qt's 'Pattern *QQmlJS::AST::PatternElement::destructuringPattern()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html

    Returns
    -------

    Optional[QQmlJS.AST.Pattern]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Pattern *QQmlJS::AST::PatternElement::destructuringPattern() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14PatternElement20destructuringPatternEv',
    )
    return QQmlJS.AST.Pattern._cuteAt(address)

  def elementList(self) -> Optional[QQmlJS.AST.PatternElementList]:
    """
    Calls Qt's 'PatternElementList
    *QQmlJS::AST::PatternElement::elementList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#elementList

    Returns
    -------

    Optional[QQmlJS.AST.PatternElementList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PatternElementList *QQmlJS::AST::PatternElement::elementList() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14PatternElement11elementListEv',
    )
    return QQmlJS.AST.PatternElementList._cuteAt(address)

  def propertyList(self) -> Optional[QQmlJS.AST.PatternPropertyList]:
    """
    Calls Qt's 'PatternPropertyList
    *QQmlJS::AST::PatternElement::propertyList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#propertyList

    Returns
    -------

    Optional[QQmlJS.AST.PatternPropertyList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PatternPropertyList *QQmlJS::AST::PatternElement::propertyList() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14PatternElement12propertyListEv',
    )
    return QQmlJS.AST.PatternPropertyList._cuteAt(address)

  def isVariableDeclaration(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::PatternElement::isVariableDeclaration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html
    """
    #  bool QQmlJS::AST::PatternElement::isVariableDeclaration() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14PatternElement21isVariableDeclarationEv',
    )

  def isLexicallyScoped(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::PatternElement::isLexicallyScoped() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#isLexicallyScoped
    """
    #  bool QQmlJS::AST::PatternElement::isLexicallyScoped() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14PatternElement17isLexicallyScopedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternElement::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::PatternElement::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement15identifierToken',
        self._valueOf(value),
    )

  @equalToken.SET
  def _setEqualToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternElement::equalToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('equalToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::PatternElement::equalToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement10equalToken',
        self._valueOf(value),
    )

  @bindingIdentifier.SET
  def _setBindingIdentifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::PatternElement::bindingIdentifier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('bindingIdentifier', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::PatternElement::bindingIdentifier
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement17bindingIdentifier', value,
    )

  @bindingTarget.SET
  def _setBindingTarget(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::PatternElement::bindingTarget'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'bindingTarget', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::PatternElement::bindingTarget
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement13bindingTarget',
        self._addressOf(value),
    )

  @initializer.SET
  def _setInitializer(self, value: QQmlJS.AST.ExpressionNode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::ExpressionNode *
    QQmlJS::AST::PatternElement::initializer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.ExpressionNode, NoneType)):
      raise TypeException(
          'initializer', value, QQmlJS.AST.ExpressionNode, NoneType)
    #  writes the data member ExpressionNode *
    #      QQmlJS::AST::PatternElement::initializer
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement11initializer',
        self._addressOf(value),
    )

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::PatternElement::Type
    QQmlJS::AST::PatternElement::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, PatternElement.Type):
      raise TypeException('type', value, PatternElement.Type)
    #  writes the data member Type QQmlJS::AST::PatternElement::type
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement4type', value.value,
    )

  @typeAnnotation.SET
  def _setTypeAnnotation(self, value: QQmlJS.AST.TypeAnnotation) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::TypeAnnotation *
    QQmlJS::AST::PatternElement::typeAnnotation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.TypeAnnotation, NoneType)):
      raise TypeException(
          'typeAnnotation', value, QQmlJS.AST.TypeAnnotation, NoneType)
    #  writes the data member TypeAnnotation *
    #      QQmlJS::AST::PatternElement::typeAnnotation
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement14typeAnnotation',
        self._addressOf(value),
    )

  @declarationKindToken.SET
  def _setDeclarationKindToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternElement::declarationKindToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'declarationKindToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::PatternElement::declarationKindToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement20declarationKindToken',
        self._valueOf(value),
    )

  @scope.SET
  def _setScope(self, value: QQmlJS.AST.VariableScope) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::VariableScope
    QQmlJS::AST::PatternElement::scope'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.AST.VariableScope):
      raise TypeException('scope', value, QQmlJS.AST.VariableScope)
    #  writes the data member VariableScope
    #      QQmlJS::AST::PatternElement::scope
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement5scope', value.value,
    )

  @isForDeclaration.SET
  def _setIsForDeclaration(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::PatternElement::isForDeclaration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isForDeclaration', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::PatternElement::isForDeclaration
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement16isForDeclaration', value,
    )

  @isInjectedSignalParameter.SET
  def _setIsInjectedSignalParameter(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJS::AST::PatternElement::isInjectedSignalParameter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isInjectedSignalParameter', value, bool)
    #  writes the data member bool
    #      QQmlJS::AST::PatternElement::isInjectedSignalParameter
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST14PatternElement25isInjectedSignalParameter',
        value,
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
  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.ExpressionNode'], Type,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, Type)
  @overload(NoneType, WAIT['QQmlJS.AST.ExpressionNode'], Type)
  @overload(NoneType, NoneType, Type)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      i: Optional[QQmlJS.AST.ExpressionNode] = None,
      t: Type = Type.Literal,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::PatternElement::PatternElement(ExpressionNode *i, Type t)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#PatternElement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    i : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    t : Type
      Passed on as its number. May be left out, as in Qt: it is then
      Type.Literal.
    """
    #  QQmlJS::AST::PatternElement::PatternElement(ExpressionNode *i, Type t)
    self._noteCreation(PatternElement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST14PatternElementC1EPNS0_14ExpressionNodeENS1_4'
        'TypeE',
        self._addressOf(pool), self._addressOf(i), t.value,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], str)
  @overload(NoneType, str)
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.TypeAnnotation'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType)
  @overload(NoneType, str, WAIT['QQmlJS.AST.TypeAnnotation'])
  @overload(NoneType, str, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.TypeAnnotation'],
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.TypeAnnotation'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType, NoneType)
  @overload(
      NoneType, str, WAIT['QQmlJS.AST.TypeAnnotation'],
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(NoneType, str, WAIT['QQmlJS.AST.TypeAnnotation'], NoneType)
  @overload(NoneType, str, NoneType, WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType, str, NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.TypeAnnotation'],
      WAIT['QQmlJS.AST.ExpressionNode'], Type,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.TypeAnnotation'],
      NoneType, Type,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'], Type,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType, NoneType, Type)
  @overload(
      NoneType, str, WAIT['QQmlJS.AST.TypeAnnotation'],
      WAIT['QQmlJS.AST.ExpressionNode'], Type,
  )
  @overload(NoneType, str, WAIT['QQmlJS.AST.TypeAnnotation'], NoneType, Type)
  @overload(NoneType, str, NoneType, WAIT['QQmlJS.AST.ExpressionNode'], Type)
  @overload(NoneType, str, NoneType, NoneType, Type)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      n: str,
      typeAnnotation: Optional[QQmlJS.AST.TypeAnnotation] = None,
      i: Optional[QQmlJS.AST.ExpressionNode] = None,
      t: Type = Type.Binding,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::PatternElement::PatternElement(QStringView n,
    TypeAnnotation *typeAnnotation, ExpressionNode *i, Type t)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#PatternElement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : str
      Passed on as it is: a QString is made of it for the call.

    typeAnnotation : Optional[QQmlJS.AST.TypeAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    i : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    t : Type
      Passed on as its number. May be left out, as in Qt: it is then
      Type.Binding.
    """
    #  QQmlJS::AST::PatternElement::PatternElement(QStringView n,
    #      TypeAnnotation *typeAnnotation, ExpressionNode *i, Type t)
    self._noteCreation(PatternElement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST14PatternElementC1E11QStringViewPNS0_14TypeAnn'
        'otationEPNS0_14ExpressionNodeENS1_4TypeE',
        self._addressOf(pool), n, self._addressOf(typeAnnotation),
        self._addressOf(i), t.value,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.Pattern'])
  @overload(NoneType, WAIT['QQmlJS.AST.Pattern'])
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.Pattern'],
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.Pattern'], NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.Pattern'],
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.Pattern'], NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType, NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.Pattern'],
      WAIT['QQmlJS.AST.ExpressionNode'], Type,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.Pattern'], NoneType, Type,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.ExpressionNode'],
      Type,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, Type)
  @overload(
      NoneType, WAIT['QQmlJS.AST.Pattern'],
      WAIT['QQmlJS.AST.ExpressionNode'], Type,
  )
  @overload(NoneType, WAIT['QQmlJS.AST.Pattern'], NoneType, Type)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'], Type)
  @overload(NoneType, NoneType, NoneType, Type)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      pattern: Optional[QQmlJS.AST.Pattern],
      i: Optional[QQmlJS.AST.ExpressionNode] = None,
      t: Type = Type.Binding,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::PatternElement::PatternElement(Pattern *pattern,
    ExpressionNode *i, Type t)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#PatternElement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pattern : Optional[QQmlJS.AST.Pattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    i : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    t : Type
      Passed on as its number. May be left out, as in Qt: it is then
      Type.Binding.
    """
    #  QQmlJS::AST::PatternElement::PatternElement(Pattern *pattern,
    #      ExpressionNode *i, Type t)
    self._noteCreation(PatternElement, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST14PatternElementC1EPNS0_7PatternEPNS0_14Expres'
        'sionNodeENS1_4TypeE',
        self._addressOf(pool), self._addressOf(pattern), self._addressOf(i),
        t.value,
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

  def unwrapInitializer(self) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::PatternElement::unwrapInitializer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#unwrapInitializer
    """
    #  void QQmlJS::AST::PatternElement::unwrapInitializer()
    self.uglySide.call(
        'ritual_ZN6QQmlJS3AST14PatternElement17unwrapInitializerEv',
    )

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::PatternElement::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::PatternElement::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST14PatternElement7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST14PatternElement7accept0EPNS0_11BaseVisi'
          'torE')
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
    QQmlJS::AST::PatternElement::convertLiteralToAssignmentPattern(
    SourceLocation *errorLocation, QString *errorMessage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html

    Parameters
    ----------

    errorLocation : Optional[QQmlJS.SourceLocation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJS::AST::PatternElement::convertLiteralToAssignmentPattern(
    #      SourceLocation *errorLocation, QString *errorMessage)
    ritual = (
        'ritual_ZN6QQmlJS3AST14PatternElement33convertLiteralToAssignmentPa'
        'tternEPNS_14SourceLocationEP7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST14PatternElement33convertLiteralToAssign'
          'mentPatternEPNS_14SourceLocationEP7QString')
    return self.uglySide.call(
        ritual,
        self._addressOf(errorLocation), self._addressOf(errorMessage),
    )

  @overload(WAIT['QQmlJS.AST.BoundNames'])
  @overload(NoneType)
  def boundNames(self, names: Optional[QQmlJS.AST.BoundNames]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::PatternElement::boundNames(BoundNames
    *names)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternelement.html#boundNames

    Parameters
    ----------

    names : Optional[QQmlJS.AST.BoundNames]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::PatternElement::boundNames(BoundNames *names)
    ritual = (
        'ritual_ZN6QQmlJS3AST14PatternElement10boundNamesEPNS0_10BoundNames'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST14PatternElement10boundNamesEPNS0_10Boun'
          'dNamesE')
    self.uglySide.call(ritual, self._addressOf(names))
