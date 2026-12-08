"""
QQmlJS::AST::Node binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::Node to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Node(QQmlJS.Managed):
  """
  The cute side of Qt's QQmlJS::AST::Node: a plain Python object standing in
  front of one C++ QQmlJS::AST::Node.

  It is built on the cute 'QQmlJS::Managed', as Qt's QQmlJS::AST::Node is
  built on Qt's QQmlJS::Managed, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::Node that has a ritual and that Python
  can call so far, 13 names in all: 'expressionCast', 'binaryExpressionCast',
  'statementCast', 'uiObjectMemberCast', 'leftHandSideExpressionCast',
  'patternCast', 'asFunctionDefinition', 'asClassDefinition',
  'ignoreRecursionDepth', 'accept', 'accept0', 'firstSourceLocation',
  'lastSourceLocation'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQmlJS::AST::Node that Python can read are
  attributes, 1 in all: 'kind'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::Node::~Node()': the destructor: Python never removes a
    C++ QQmlJS::AST::Node.

  What to expect
  --------------

  - The C++ QQmlJS::AST::Node is created at the first use, not by
    'QQmlJS::AST::Node(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::Node.
  - Qt's QQmlJS::AST::Node has static functions beside functions of the
    object at 'accept'. Through an object, as in C++, a call only a static
    function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QQmlJS::AST::Node, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Kind(CuteNum):
    """
    The enum 'QQmlJS::AST::Node::Kind' of Qt, with the 126 names Qt gives in
    it.
    """

    Kind_Undefined = Kee[int](0)
    Kind_ArgumentList = Kee[int](1)
    Kind_ArrayPattern = Kee[int](2)
    Kind_ArrayMemberExpression = Kee[int](3)
    Kind_BinaryExpression = Kee[int](4)
    Kind_Block = Kee[int](5)
    Kind_BreakStatement = Kee[int](6)
    Kind_CallExpression = Kee[int](7)
    Kind_CaseBlock = Kee[int](8)
    Kind_CaseClause = Kee[int](9)
    Kind_CaseClauses = Kee[int](10)
    Kind_Catch = Kee[int](11)
    Kind_ConditionalExpression = Kee[int](12)
    Kind_ContinueStatement = Kee[int](13)
    Kind_DebuggerStatement = Kee[int](14)
    Kind_DefaultClause = Kee[int](15)
    Kind_DeleteExpression = Kee[int](16)
    Kind_DoWhileStatement = Kee[int](17)
    Kind_ElementList = Kee[int](18)
    Kind_Elision = Kee[int](19)
    Kind_EmptyStatement = Kee[int](20)
    Kind_Expression = Kee[int](21)
    Kind_ExpressionStatement = Kee[int](22)
    Kind_FalseLiteral = Kee[int](23)
    Kind_SuperLiteral = Kee[int](24)
    Kind_FieldMemberExpression = Kee[int](25)
    Kind_Finally = Kee[int](26)
    Kind_ForEachStatement = Kee[int](27)
    Kind_ForStatement = Kee[int](28)
    Kind_FormalParameterList = Kee[int](29)
    Kind_FunctionBody = Kee[int](30)
    Kind_FunctionDeclaration = Kee[int](31)
    Kind_FunctionExpression = Kee[int](32)
    Kind_ClassExpression = Kee[int](33)
    Kind_ClassDeclaration = Kee[int](34)
    Kind_IdentifierExpression = Kee[int](35)
    Kind_IdentifierPropertyName = Kee[int](36)
    Kind_InitializerExpression = Kee[int](37)
    Kind_ComputedPropertyName = Kee[int](38)
    Kind_IfStatement = Kee[int](39)
    Kind_LabelledStatement = Kee[int](40)
    Kind_NameSpaceImport = Kee[int](41)
    Kind_ImportSpecifier = Kee[int](42)
    Kind_ImportsList = Kee[int](43)
    Kind_NamedImports = Kee[int](44)
    Kind_ImportClause = Kee[int](45)
    Kind_FromClause = Kee[int](46)
    Kind_ImportDeclaration = Kee[int](47)
    Kind_Module = Kee[int](48)
    Kind_ExportSpecifier = Kee[int](49)
    Kind_ExportsList = Kee[int](50)
    Kind_ExportClause = Kee[int](51)
    Kind_ExportDeclaration = Kee[int](52)
    Kind_NewExpression = Kee[int](53)
    Kind_NewMemberExpression = Kee[int](54)
    Kind_NotExpression = Kee[int](55)
    Kind_NullExpression = Kee[int](56)
    Kind_YieldExpression = Kee[int](57)
    Kind_NumericLiteral = Kee[int](58)
    Kind_NumericLiteralPropertyName = Kee[int](59)
    Kind_ObjectPattern = Kee[int](60)
    Kind_PostDecrementExpression = Kee[int](61)
    Kind_PostIncrementExpression = Kee[int](62)
    Kind_PreDecrementExpression = Kee[int](63)
    Kind_PreIncrementExpression = Kee[int](64)
    Kind_Program = Kee[int](65)
    Kind_PropertyDefinitionList = Kee[int](66)
    Kind_PropertyGetterSetter = Kee[int](67)
    Kind_PropertyName = Kee[int](68)
    Kind_PropertyNameAndValue = Kee[int](69)
    Kind_RegExpLiteral = Kee[int](70)
    Kind_ReturnStatement = Kee[int](71)
    Kind_StatementList = Kee[int](72)
    Kind_StringLiteral = Kee[int](73)
    Kind_StringLiteralPropertyName = Kee[int](74)
    Kind_SwitchStatement = Kee[int](75)
    Kind_TemplateLiteral = Kee[int](76)
    Kind_TaggedTemplate = Kee[int](77)
    Kind_TypeExpression = Kee[int](78)
    Kind_ThisExpression = Kee[int](79)
    Kind_ThrowStatement = Kee[int](80)
    Kind_TildeExpression = Kee[int](81)
    Kind_TrueLiteral = Kee[int](82)
    Kind_TryStatement = Kee[int](83)
    Kind_TypeOfExpression = Kee[int](84)
    Kind_UnaryMinusExpression = Kee[int](85)
    Kind_UnaryPlusExpression = Kee[int](86)
    Kind_VariableDeclaration = Kee[int](87)
    Kind_VariableDeclarationList = Kee[int](88)
    Kind_VariableStatement = Kee[int](89)
    Kind_VoidExpression = Kee[int](90)
    Kind_WhileStatement = Kee[int](91)
    Kind_WithStatement = Kee[int](92)
    Kind_NestedExpression = Kee[int](93)
    Kind_ClassElementList = Kee[int](94)
    Kind_PatternElement = Kee[int](95)
    Kind_PatternElementList = Kee[int](96)
    Kind_PatternProperty = Kee[int](97)
    Kind_PatternPropertyList = Kee[int](98)
    Kind_Type = Kee[int](99)
    Kind_TypeArgument = Kee[int](100)
    Kind_TypeAnnotation = Kee[int](101)
    Kind_UiArrayBinding = Kee[int](102)
    Kind_UiImport = Kee[int](103)
    Kind_UiObjectBinding = Kee[int](104)
    Kind_UiObjectDefinition = Kee[int](105)
    Kind_UiInlineComponent = Kee[int](106)
    Kind_UiObjectInitializer = Kee[int](107)
    Kind_UiObjectMemberList = Kee[int](108)
    Kind_UiArrayMemberList = Kee[int](109)
    Kind_UiPragmaValueList = Kee[int](110)
    Kind_UiPragma = Kee[int](111)
    Kind_UiProgram = Kee[int](112)
    Kind_UiParameterList = Kee[int](113)
    Kind_UiPropertyAttributes = Kee[int](114)
    Kind_UiPublicMember = Kee[int](115)
    Kind_UiQualifiedId = Kee[int](116)
    Kind_UiScriptBinding = Kee[int](117)
    Kind_UiSourceElement = Kee[int](118)
    Kind_UiHeaderItemList = Kee[int](119)
    Kind_UiEnumDeclaration = Kee[int](120)
    Kind_UiEnumMemberList = Kee[int](121)
    Kind_UiVersionSpecifier = Kee[int](122)
    Kind_UiRequired = Kee[int](123)
    Kind_UiAnnotation = Kee[int](124)
    Kind_UiAnnotationList = Kee[int](125)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::Node'

  #  What C++ makes a QQmlJS::AST::Node of, unasked, where a
  #  QQmlJS::AST::Node is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QQmlJS::AST::Node is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  A C++ QQmlJS::AST::Node Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_Node'

  #  The functions Qt calls itself that QQmlJS::AST::Node is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'expressionCast': (
          ('_ZN6QQmlJS3AST4Node14expressionCastEv',
           ('address', 'address', 'QtQml:QQmlJS.AST.ExpressionNode'),
           ()),
      ),
      'binaryExpressionCast': (
          ('_ZN6QQmlJS3AST4Node20binaryExpressionCastEv',
           ('address', 'address', 'QtQml:QQmlJS.AST.BinaryExpression'),
           ()),
      ),
      'statementCast': (
          ('_ZN6QQmlJS3AST4Node13statementCastEv',
           ('address', 'address', 'QtQml:QQmlJS.AST.Statement'),
           ()),
      ),
      'uiObjectMemberCast': (
          ('_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv',
           ('address', 'address', 'QtQml:QQmlJS.AST.UiObjectMember'),
           ()),
      ),
      'leftHandSideExpressionCast': (
          ('_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv',
           ('address', 'address', 'QtQml:QQmlJS.AST.LeftHandSideExpression'),
           ()),
      ),
      'patternCast': (
          ('_ZN6QQmlJS3AST4Node11patternCastEv',
           ('address', 'address', 'QtQml:QQmlJS.AST.Pattern'),
           ()),
      ),
      'asFunctionDefinition': (
          ('_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv',
           ('address', 'address', 'QtQml:QQmlJS.AST.FunctionExpression'),
           ()),
      ),
      'asClassDefinition': (
          ('_ZN6QQmlJS3AST4Node17asClassDefinitionEv',
           ('address', 'address', 'QtQml:QQmlJS.AST.ClassExpression'),
           ()),
      ),
      'accept0': (
          ('_ZN6QQmlJS3AST4Node7accept0EPNS0_11BaseVisitorE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.BaseVisitor'),
           )),
      ),
      'firstSourceLocation': (
          ('_ZNK6QQmlJS3AST4Node19firstSourceLocationEv',
           ('address', 'value', 'QtQml:QQmlJS.SourceLocation'),
           ()),
      ),
      'lastSourceLocation': (
          ('_ZNK6QQmlJS3AST4Node18lastSourceLocationEv',
           ('address', 'value', 'QtQml:QQmlJS.SourceLocation'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::Node, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  kind = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @kind.GET
  def _getKind(self) -> int:
    """
    Reads Qt's data member 'int QQmlJS::AST::Node::kind'.
    """
    #  reads the data member int QQmlJS::AST::Node::kind
    return self.uglySide.call('ritual_get_6QQmlJS3AST4Node4kind')

  def ignoreRecursionDepth(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::Node::ignoreRecursionDepth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#ignoreRecursionDepth
    """
    #  bool QQmlJS::AST::Node::ignoreRecursionDepth() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST4Node20ignoreRecursionDepthEv',
    )

  @abstract
  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Qt's 'SourceLocation QQmlJS::AST::Node::firstSourceLocation() const', an
    abstract method: a class built on Node writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#firstSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """

  @abstract
  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Qt's 'SourceLocation QQmlJS::AST::Node::lastSourceLocation() const', an
    abstract method: a class built on Node writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @kind.SET
  def _setKind(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJS::AST::Node::kind'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('kind', value, int)
    #  writes the data member int QQmlJS::AST::Node::kind
    self.uglySide.call('ritual_set_6QQmlJS3AST4Node4kind', value)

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
    Notes what was given, for Qt's 'QQmlJS::AST::Node::Node()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-node.html#Node

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::Node::Node()
    self._noteCreation(Node, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST4NodeC1Ev', self._addressOf(pool),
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

  def expressionCast(self) -> Optional[QQmlJS.AST.ExpressionNode]:
    """
    Calls Qt's 'ExpressionNode *QQmlJS::AST::Node::expressionCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#expressionCast

    Returns
    -------

    Optional[QQmlJS.AST.ExpressionNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ExpressionNode *QQmlJS::AST::Node::expressionCast()
    ritual = 'ritual_ZN6QQmlJS3AST4Node14expressionCastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Node14expressionCastEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.ExpressionNode._cuteAt(address)

  def binaryExpressionCast(self) -> Optional[QQmlJS.AST.BinaryExpression]:
    """
    Calls Qt's 'BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#binaryExpressionCast

    Returns
    -------

    Optional[QQmlJS.AST.BinaryExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  BinaryExpression *QQmlJS::AST::Node::binaryExpressionCast()
    ritual = 'ritual_ZN6QQmlJS3AST4Node20binaryExpressionCastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Node20binaryExpressionCastEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.BinaryExpression._cuteAt(address)

  def statementCast(self) -> Optional[QQmlJS.AST.Statement]:
    """
    Calls Qt's 'Statement *QQmlJS::AST::Node::statementCast()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-node.html#statementCast

    Returns
    -------

    Optional[QQmlJS.AST.Statement]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Statement *QQmlJS::AST::Node::statementCast()
    ritual = 'ritual_ZN6QQmlJS3AST4Node13statementCastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Node13statementCastEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.Statement._cuteAt(address)

  def uiObjectMemberCast(self) -> Optional[QQmlJS.AST.UiObjectMember]:
    """
    Calls Qt's 'UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#uiObjectMemberCast

    Returns
    -------

    Optional[QQmlJS.AST.UiObjectMember]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  UiObjectMember *QQmlJS::AST::Node::uiObjectMemberCast()
    ritual = 'ritual_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Node18uiObjectMemberCastEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.UiObjectMember._cuteAt(address)

  def leftHandSideExpressionCast(
      self,
  ) -> Optional[QQmlJS.AST.LeftHandSideExpression]:
    """
    Calls Qt's 'LeftHandSideExpression
    *QQmlJS::AST::Node::leftHandSideExpressionCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#leftHandSideExpressionCast

    Returns
    -------

    Optional[QQmlJS.AST.LeftHandSideExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  LeftHandSideExpression
    #      *QQmlJS::AST::Node::leftHandSideExpressionCast()
    ritual = 'ritual_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Node26leftHandSideExpressionCastEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.LeftHandSideExpression._cuteAt(address)

  def patternCast(self) -> Optional[QQmlJS.AST.Pattern]:
    """
    Calls Qt's 'Pattern *QQmlJS::AST::Node::patternCast()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-node.html#patternCast

    Returns
    -------

    Optional[QQmlJS.AST.Pattern]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Pattern *QQmlJS::AST::Node::patternCast()
    ritual = 'ritual_ZN6QQmlJS3AST4Node11patternCastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Node11patternCastEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.Pattern._cuteAt(address)

  def asFunctionDefinition(self) -> Optional[QQmlJS.AST.FunctionExpression]:
    """
    Calls Qt's 'FunctionExpression
    *QQmlJS::AST::Node::asFunctionDefinition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#asFunctionDefinition

    Returns
    -------

    Optional[QQmlJS.AST.FunctionExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  FunctionExpression *QQmlJS::AST::Node::asFunctionDefinition()
    ritual = 'ritual_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Node20asFunctionDefinitionEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.FunctionExpression._cuteAt(address)

  def asClassDefinition(self) -> Optional[QQmlJS.AST.ClassExpression]:
    """
    Calls Qt's 'ClassExpression *QQmlJS::AST::Node::asClassDefinition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-node.html#asClassDefinition

    Returns
    -------

    Optional[QQmlJS.AST.ClassExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ClassExpression *QQmlJS::AST::Node::asClassDefinition()
    ritual = 'ritual_ZN6QQmlJS3AST4Node17asClassDefinitionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST4Node17asClassDefinitionEv'
    address = self.uglySide.call(ritual)
    return QQmlJS.AST.ClassExpression._cuteAt(address)

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::Node::accept(BaseVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-node.html#accept

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::Node::accept(BaseVisitor *visitor)
    self.uglySide.call(
        'ritual_ZN6QQmlJS3AST4Node6acceptEPNS0_11BaseVisitorE',
        self._addressOf(visitor),
    )

  @staticmethod
  @overload(THIS, WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(THIS, NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType, NoneType)
  def accept(
      node: Optional[Node],
      visitor: Optional[QQmlJS.AST.BaseVisitor],
  ) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::Node::accept(Node *node, BaseVisitor
    *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-node.html#accept

    Parameters
    ----------

    node : Optional[Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::Node::accept(Node *node, BaseVisitor *visitor)
    Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST4Node6acceptEPS1_PNS0_11BaseVisitorE',
        CuteMixin._addressOf(node), CuteMixin._addressOf(visitor),
    )

  @overload(THIS, WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(THIS, NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType, NoneType)
  def accept(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQmlJS.AST.Node.accept(...)', which
    calls Qt's 'static void QQmlJS::AST::Node::accept(Node *node, BaseVisitor
    *visitor)'.
    """
    return QQmlJS.AST.Node.accept(*args, **kwargs)

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  @abstract
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Qt's 'void QQmlJS::AST::Node::accept0(BaseVisitor *visitor)', an abstract
    method: a class built on Node writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-node.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """


#  Qt's 'QSet<QQmlJS::AST::Node *>': the set of QQmlJS::AST::Node, which
#  'QSet[Node]' gives. It is made here, so that there is one as soon as there
#  can be a QQmlJS::AST::Node.
QSet.createSpecialization(
    Node, 'address',
    make='ritual_qset_make_QQmlJS__AST__Node_ptr',
    add='ritual_qset_add_QQmlJS__AST__Node_ptr',
    size='ritual_qset_size_QQmlJS__AST__Node_ptr',
    at='ritual_qset_at_QQmlJS__AST__Node_ptr',
    drop='ritual_qset_drop_QQmlJS__AST__Node_ptr',
)
