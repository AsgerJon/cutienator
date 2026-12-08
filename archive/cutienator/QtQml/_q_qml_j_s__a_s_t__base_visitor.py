"""
QQmlJS::AST::BaseVisitor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsastvisitor_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlJS::AST::BaseVisitor to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BaseVisitor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AST::BaseVisitor: a plain Python object
  standing in front of one C++ QQmlJS::AST::BaseVisitor.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::BaseVisitor that has a ritual and that
  Python can call so far, 6 names in all: 'preVisit', 'postVisit', 'visit',
  'endVisit', 'throwRecursionDepthError', 'recursionDepth'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::BaseVisitor that Python can read are attributes, 1 in all:
  'm_recursionDepth'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::BaseVisitor::~BaseVisitor()': the destructor: Python
    never removes a C++ QQmlJS::AST::BaseVisitor.

  What to expect
  --------------

  - The C++ QQmlJS::AST::BaseVisitor is created at the first use, not by
    'QQmlJS::AST::BaseVisitor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::BaseVisitor.
  """

  #  The classes Qt writes inside QQmlJS::AST::BaseVisitor, each a class in
  #  here as in C++.

  class RecursionDepthCheck(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJS::AST::BaseVisitor::RecursionDepthCheck: a
    plain Python object standing in front of one C++
    QQmlJS::AST::BaseVisitor::RecursionDepthCheck.

    What exists
    -----------

    Every function of Qt's QQmlJS::AST::BaseVisitor::RecursionDepthCheck that
    has a ritual and that Python can call so far, 1 name in all: '__call__'.
    It can be made from Python, in 1 way; see '__init__'. The data members of
    Qt's QQmlJS::AST::BaseVisitor::RecursionDepthCheck that Python can read
    are attributes, 1 in all: 'm_visitor'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlJS::AST::BaseVisitor::RecursionDepthCheck::~RecursionDepthCheck(
      )': the destructor: Python never removes a C++
      QQmlJS::AST::BaseVisitor::RecursionDepthCheck.

    What has no ritual
    ------------------

    4 of the 7 functions Qt declares: 4 forbidden.

    What to expect
    --------------

    - The C++ QQmlJS::AST::BaseVisitor::RecursionDepthCheck is created at the
      first use, not by 'QQmlJS::AST::BaseVisitor::RecursionDepthCheck(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++
      QQmlJS::AST::BaseVisitor::RecursionDepthCheck.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      BaseVisitor = WAIT['QQmlJS.AST.BaseVisitor']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJS::AST::BaseVisitor::RecursionDepthCheck'

    #  What C++ makes a QQmlJS::AST::BaseVisitor::RecursionDepthCheck of,
    #  unasked, where a QQmlJS::AST::BaseVisitor::RecursionDepthCheck is
    #  taken: the one argument of each constructor Qt does not declare
    #  'explicit'. A call given one of these where a
    #  QQmlJS::AST::BaseVisitor::RecursionDepthCheck is taken makes one of
    #  it; see 'CuteSpace'.
    __implicit_from__ = ('QQmlJS.AST.BaseVisitor',)

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQmlJS::AST::BaseVisitor::RecursionDepthCheck, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    m_visitor = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_visitor.GET
    def _getM_visitor(self) -> Optional[BaseVisitor]:
      """
      Reads Qt's data member 'QQmlJS::AST::BaseVisitor *
      QQmlJS::AST::BaseVisitor::RecursionDepthCheck::m_visitor'.
      """
      #  reads the data member BaseVisitor *
      #      QQmlJS::AST::BaseVisitor::RecursionDepthCheck::m_visitor
      address = self.uglySide.call(
          'ritual_get_6QQmlJS3AST11BaseVisitor19RecursionDepthCheck9m_visit'
          'or',
      )
      return BaseVisitor._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_visitor.SET
    def _setM_visitor(self, value: BaseVisitor) -> None:
      """
      Writes Qt's data member 'QQmlJS::AST::BaseVisitor *
      QQmlJS::AST::BaseVisitor::RecursionDepthCheck::m_visitor'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (BaseVisitor, NoneType)):
        raise TypeException('m_visitor', value, BaseVisitor, NoneType)
      #  writes the data member BaseVisitor *
      #      QQmlJS::AST::BaseVisitor::RecursionDepthCheck::m_visitor
      self.uglySide.call(
          'ritual_set_6QQmlJS3AST11BaseVisitor19RecursionDepthCheck9m_visit'
          'or',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __call__(self) -> bool:
      """
      Calls Qt's 'bool
      QQmlJS::AST::BaseVisitor::RecursionDepthCheck::operator()() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljs-ast-basevisitor-recursiondepthcheck.html
      """
      #  bool QQmlJS::AST::BaseVisitor::RecursionDepthCheck::operator()()
      #      const
      return self.uglySide.call(
          'ritual_ZNK6QQmlJS3AST11BaseVisitor19RecursionDepthCheckclEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(BaseVisitor)
    @overload(NoneType)
    def __init__(self, visitor: Optional[BaseVisitor]) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJS::AST::BaseVisitor::RecursionDepthCheck::RecursionDepthCheck(
      BaseVisitor *visitor)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljs-ast-basevisitor-recursiondepthcheck.html

      Parameters
      ----------

      visitor : Optional[BaseVisitor]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQmlJS::AST::BaseVisitor::RecursionDepthCheck::
      #      RecursionDepthCheck(BaseVisitor *visitor)
      self._noteCreation(
          BaseVisitor.RecursionDepthCheck, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN6QQmlJS3AST11BaseVisitor19RecursionDepthCheckC1EPS1'
              '_',
              self._addressOf(visitor),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::BaseVisitor'

  #  What C++ makes a QQmlJS::AST::BaseVisitor of, unasked, where a
  #  QQmlJS::AST::BaseVisitor is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQmlJS::AST::BaseVisitor is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  A C++ QQmlJS::AST::BaseVisitor Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_BaseVisitor'

  #  The functions Qt calls itself that QQmlJS::AST::BaseVisitor is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'preVisit': (
          ('_ZN6QQmlJS3AST11BaseVisitor8preVisitEPNS0_4NodeE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Node'),
           )),
      ),
      'postVisit': (
          ('_ZN6QQmlJS3AST11BaseVisitor9postVisitEPNS0_4NodeE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Node'),
           )),
      ),
      'visit': (
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_9UiProgramE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiProgram'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16UiHeaderItemListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiHeaderItemList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17UiPragmaValueListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiPragmaValueList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_8UiPragmaE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiPragma'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_8UiImportE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiImport'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14UiPublicMemberE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiPublicMember'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15UiSourceElementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiSourceElement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_18UiObjectDefinitionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiObjectDefinition'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_19UiObjectInitializerE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.UiObjectInitializer'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15UiObjectBindingE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiObjectBinding'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15UiScriptBindingE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiScriptBinding'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14UiArrayBindingE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiArrayBinding'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15UiParameterListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiParameterList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_18UiObjectMemberListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiObjectMemberList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17UiArrayMemberListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiArrayMemberList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13UiQualifiedIdE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiQualifiedId'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17UiEnumDeclarationE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiEnumDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16UiEnumMemberListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiEnumMemberList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_18UiVersionSpecifierE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiVersionSpecifier'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17UiInlineComponentE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiInlineComponent'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12UiAnnotationE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiAnnotation'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16UiAnnotationListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiAnnotationList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_10UiRequiredE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiRequired'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14TypeExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TypeExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14ThisExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ThisExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_20IdentifierExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.IdentifierExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14NullExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NullExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_11TrueLiteralE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TrueLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12FalseLiteralE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.FalseLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12SuperLiteralE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.SuperLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13StringLiteralE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.StringLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15TemplateLiteralE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TemplateLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14NumericLiteralE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NumericLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13RegExpLiteralE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.RegExpLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12ArrayPatternE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ArrayPattern'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13ObjectPatternE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ObjectPattern'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_18PatternElementListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.PatternElementList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_19PatternPropertyListE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PatternPropertyList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14PatternElementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.PatternElement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15PatternPropertyE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.PatternProperty'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_7ElisionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Elision'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16NestedExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NestedExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_22IdentifierPropertyName'
           'E',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.IdentifierPropertyName'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_25StringLiteralPropertyN'
           'ameE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.StringLiteralPropertyName'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_26NumericLiteralProperty'
           'NameE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.NumericLiteralPropertyName'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_20ComputedPropertyNameE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.ComputedPropertyName'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_21ArrayMemberExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.ArrayMemberExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_21FieldMemberExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.FieldMemberExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14TaggedTemplateE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TaggedTemplate'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_19NewMemberExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.NewMemberExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13NewExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NewExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14CallExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CallExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12ArgumentListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ArgumentList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_23PostIncrementExpressio'
           'nE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PostIncrementExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_23PostDecrementExpressio'
           'nE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PostDecrementExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16DeleteExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.DeleteExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14VoidExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.VoidExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16TypeOfExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TypeOfExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_22PreIncrementExpression'
           'E',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PreIncrementExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_22PreDecrementExpression'
           'E',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PreDecrementExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_19UnaryPlusExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.UnaryPlusExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_20UnaryMinusExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.UnaryMinusExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15TildeExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TildeExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13NotExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NotExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16BinaryExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.BinaryExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_21ConditionalExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.ConditionalExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15CommaExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CommaExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_5BlockE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Block'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13StatementListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.StatementList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17VariableStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.VariableStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_23VariableDeclarationLis'
           'tE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.VariableDeclarationList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14EmptyStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.EmptyStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_19ExpressionStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.ExpressionStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_11IfStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.IfStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16DoWhileStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.DoWhileStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14WhileStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.WhileStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12ForStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ForStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16ForEachStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ForEachStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17ContinueStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ContinueStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14BreakStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.BreakStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15ReturnStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ReturnStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15YieldExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.YieldExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13WithStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.WithStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15SwitchStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.SwitchStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_9CaseBlockE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CaseBlock'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_11CaseClausesE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CaseClauses'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_10CaseClauseE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CaseClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_13DefaultClauseE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.DefaultClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17LabelledStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.LabelledStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14ThrowStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ThrowStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12TryStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TryStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_5CatchE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Catch'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_7FinallyE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Finally'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_19FunctionDeclarationE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.FunctionDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_18FunctionExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.FunctionExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_19FormalParameterListE',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.FormalParameterList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15ClassExpressionE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ClassExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16ClassDeclarationE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ClassDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_16ClassElementListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ClassElementList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_7ProgramE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Program'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15NameSpaceImportE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NameSpaceImport'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15ImportSpecifierE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ImportSpecifier'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_11ImportsListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ImportsList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12NamedImportsE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NamedImports'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_10FromClauseE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.FromClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12ImportClauseE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ImportClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17ImportDeclarationE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ImportDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_15ExportSpecifierE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ExportSpecifier'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_11ExportsListE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ExportsList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_12ExportClauseE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ExportClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17ExportDeclarationE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ExportDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_8ESModuleE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ESModule'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_17DebuggerStatementE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.DebuggerStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_4TypeE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Type'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor5visitEPNS0_14TypeAnnotationE',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TypeAnnotation'),
           )),
      ),
      'endVisit': (
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_9UiProgramE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiProgram'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16UiHeaderItemListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiHeaderItemList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17UiPragmaValueListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiPragmaValueList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_8UiPragmaE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiPragma'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_8UiImportE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiImport'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14UiPublicMemberE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiPublicMember'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15UiSourceElementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiSourceElement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_18UiObjectDefinitionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiObjectDefinition'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_19UiObjectInitializer'
           'E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.UiObjectInitializer'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15UiObjectBindingE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiObjectBinding'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15UiScriptBindingE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiScriptBinding'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14UiArrayBindingE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiArrayBinding'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15UiParameterListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiParameterList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_18UiObjectMemberListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiObjectMemberList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17UiArrayMemberListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiArrayMemberList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13UiQualifiedIdE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiQualifiedId'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17UiEnumDeclarationE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiEnumDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16UiEnumMemberListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiEnumMemberList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_18UiVersionSpecifierE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiVersionSpecifier'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17UiInlineComponentE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiInlineComponent'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12UiAnnotationE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiAnnotation'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16UiAnnotationListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiAnnotationList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_10UiRequiredE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.UiRequired'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14TypeExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TypeExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14ThisExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ThisExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_20IdentifierExpressio'
           'nE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.IdentifierExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14NullExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NullExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_11TrueLiteralE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TrueLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12FalseLiteralE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.FalseLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12SuperLiteralE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.SuperLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13StringLiteralE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.StringLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15TemplateLiteralE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TemplateLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14NumericLiteralE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NumericLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13RegExpLiteralE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.RegExpLiteral'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12ArrayPatternE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ArrayPattern'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13ObjectPatternE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ObjectPattern'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_18PatternElementListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.PatternElementList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_19PatternPropertyList'
           'E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PatternPropertyList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14PatternElementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.PatternElement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15PatternPropertyE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.PatternProperty'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_7ElisionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Elision'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16NestedExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NestedExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_22IdentifierPropertyN'
           'ameE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.IdentifierPropertyName'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_25StringLiteralProper'
           'tyNameE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.StringLiteralPropertyName'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_26NumericLiteralPrope'
           'rtyNameE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.NumericLiteralPropertyName'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_20ComputedPropertyNam'
           'eE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.ComputedPropertyName'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_21ArrayMemberExpressi'
           'onE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.ArrayMemberExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_21FieldMemberExpressi'
           'onE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.FieldMemberExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14TaggedTemplateE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TaggedTemplate'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_19NewMemberExpression'
           'E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.NewMemberExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13NewExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NewExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14CallExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CallExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12ArgumentListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ArgumentList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_23PostIncrementExpres'
           'sionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PostIncrementExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_23PostDecrementExpres'
           'sionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PostDecrementExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16DeleteExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.DeleteExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14VoidExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.VoidExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16TypeOfExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TypeOfExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_22PreIncrementExpress'
           'ionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PreIncrementExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_22PreDecrementExpress'
           'ionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.PreDecrementExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_19UnaryPlusExpression'
           'E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.UnaryPlusExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_20UnaryMinusExpressio'
           'nE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.UnaryMinusExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15TildeExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TildeExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13NotExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NotExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16BinaryExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.BinaryExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_21ConditionalExpressi'
           'onE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.ConditionalExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15CommaExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CommaExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_5BlockE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Block'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13StatementListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.StatementList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17VariableStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.VariableStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_23VariableDeclaration'
           'ListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.VariableDeclarationList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14EmptyStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.EmptyStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_19ExpressionStatement'
           'E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.ExpressionStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_11IfStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.IfStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16DoWhileStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.DoWhileStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14WhileStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.WhileStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12ForStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ForStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16ForEachStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ForEachStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17ContinueStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ContinueStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14BreakStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.BreakStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15ReturnStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ReturnStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15YieldExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.YieldExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13WithStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.WithStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15SwitchStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.SwitchStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_9CaseBlockE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CaseBlock'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_11CaseClausesE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CaseClauses'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_10CaseClauseE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.CaseClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_13DefaultClauseE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.DefaultClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17LabelledStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.LabelledStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14ThrowStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ThrowStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12TryStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TryStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_5CatchE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Catch'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_7FinallyE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Finally'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_19FunctionDeclaration'
           'E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.FunctionDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_18FunctionExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.FunctionExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_19FormalParameterList'
           'E',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQml:QQmlJS.AST.FormalParameterList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15ClassExpressionE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ClassExpression'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16ClassDeclarationE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ClassDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_16ClassElementListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ClassElementList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_7ProgramE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Program'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15NameSpaceImportE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NameSpaceImport'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15ImportSpecifierE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ImportSpecifier'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_11ImportsListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ImportsList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12NamedImportsE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.NamedImports'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_10FromClauseE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.FromClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12ImportClauseE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ImportClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17ImportDeclarationE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ImportDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_15ExportSpecifierE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ExportSpecifier'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_11ExportsListE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ExportsList'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_12ExportClauseE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ExportClause'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17ExportDeclarationE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ExportDeclaration'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_8ESModuleE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.ESModule'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_17DebuggerStatementE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.DebuggerStatement'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_4TypeE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.Type'),
           )),
          ('_ZN6QQmlJS3AST11BaseVisitor8endVisitEPNS0_14TypeAnnotationE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.AST.TypeAnnotation'),
           )),
      ),
      'throwRecursionDepthError': (
          ('_ZN6QQmlJS3AST11BaseVisitor24throwRecursionDepthErrorEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::BaseVisitor, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_recursionDepth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_recursionDepth.GET
  def _getM_recursionDepth(self) -> int:
    """
    Reads Qt's data member 'quint16
    QQmlJS::AST::BaseVisitor::m_recursionDepth'.
    """
    #  reads the data member quint16
    #      QQmlJS::AST::BaseVisitor::m_recursionDepth
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST11BaseVisitor16m_recursionDepth',
    )

  def recursionDepth(self) -> int:
    """
    Calls Qt's 'quint16 QQmlJS::AST::BaseVisitor::recursionDepth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#recursionDepth
    """
    #  quint16 QQmlJS::AST::BaseVisitor::recursionDepth() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST11BaseVisitor14recursionDepthEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_recursionDepth.SET
  def _setM_recursionDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QQmlJS::AST::BaseVisitor::m_recursionDepth'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_recursionDepth', value, int)
    #  writes the data member quint16
    #      QQmlJS::AST::BaseVisitor::m_recursionDepth
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST11BaseVisitor16m_recursionDepth', value,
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

  @overload()
  @overload(int)
  def __init__(self, parentRecursionDepth: int = 0) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::BaseVisitor::BaseVisitor(quint16 parentRecursionDepth)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#BaseVisitor

    Parameters
    ----------

    parentRecursionDepth : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QQmlJS::AST::BaseVisitor::BaseVisitor(quint16 parentRecursionDepth)
    self._noteCreation(BaseVisitor, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST11BaseVisitorC1Et',
        parentRecursionDepth,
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

  @overload(WAIT['QQmlJS.AST.Node'])
  @overload(NoneType)
  @abstract
  def preVisit(self, a0: Optional[QQmlJS.AST.Node]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::preVisit(Node *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#preVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Node'])
  @overload(NoneType)
  @abstract
  def postVisit(self, a0: Optional[QQmlJS.AST.Node]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::postVisit(Node *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#postVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiProgram'])
  @overload(NoneType)
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiProgram]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiProgram *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiProgram]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiHeaderItemList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiHeaderItemList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiHeaderItemList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiHeaderItemList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiPragmaValueList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiPragmaValueList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiPragmaValueList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiPragmaValueList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiPragma'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiPragma]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiPragma *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiPragma]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiImport'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiImport]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiImport *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiImport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiPublicMember'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiPublicMember]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiPublicMember *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiPublicMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiSourceElement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiSourceElement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiSourceElement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiSourceElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiObjectDefinition]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiObjectDefinition *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiObjectInitializer'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiObjectInitializer]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiObjectInitializer *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiObjectInitializer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiObjectBinding'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiObjectBinding]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiObjectBinding *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiObjectBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiScriptBinding]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiScriptBinding *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiArrayBinding'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiArrayBinding]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiArrayBinding *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiArrayBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiParameterList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiParameterList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiParameterList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiObjectMemberList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiObjectMemberList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiObjectMemberList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiObjectMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiArrayMemberList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiArrayMemberList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiArrayMemberList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiArrayMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiQualifiedId'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiQualifiedId]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiQualifiedId *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiEnumDeclaration'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiEnumDeclaration]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiEnumDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiEnumDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiEnumMemberList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiEnumMemberList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiEnumMemberList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiEnumMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiVersionSpecifier'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiVersionSpecifier]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiVersionSpecifier *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiVersionSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiInlineComponent'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiInlineComponent]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiInlineComponent *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiInlineComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiAnnotation'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiAnnotation]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiAnnotation *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiAnnotationList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiAnnotationList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiAnnotationList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiAnnotationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiRequired'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UiRequired]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UiRequired *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiRequired]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TypeExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.TypeExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(TypeExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.TypeExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ThisExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ThisExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ThisExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ThisExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.IdentifierExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.IdentifierExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(IdentifierExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.IdentifierExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NullExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.NullExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NullExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NullExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TrueLiteral'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.TrueLiteral]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(TrueLiteral *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.TrueLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FalseLiteral'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.FalseLiteral]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(FalseLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FalseLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.SuperLiteral'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.SuperLiteral]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(SuperLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.SuperLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.StringLiteral'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.StringLiteral]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(StringLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.StringLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TemplateLiteral'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.TemplateLiteral]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(TemplateLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.TemplateLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NumericLiteral'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.NumericLiteral]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NumericLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NumericLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.RegExpLiteral'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.RegExpLiteral]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(RegExpLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.RegExpLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ArrayPattern'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ArrayPattern]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ArrayPattern *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ArrayPattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ObjectPattern'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ObjectPattern]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ObjectPattern *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ObjectPattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PatternElementList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.PatternElementList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(PatternElementList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PatternElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PatternPropertyList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.PatternPropertyList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(PatternPropertyList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PatternPropertyList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PatternElement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.PatternElement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(PatternElement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PatternProperty'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.PatternProperty]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(PatternProperty *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PatternProperty]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Elision'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.Elision]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(Elision *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.Elision]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NestedExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.NestedExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NestedExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NestedExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.IdentifierPropertyName'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.IdentifierPropertyName]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(IdentifierPropertyName *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.IdentifierPropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.StringLiteralPropertyName'])
  @abstract
  def visit(
      self,
      a0: Optional[QQmlJS.AST.StringLiteralPropertyName],
  ) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(StringLiteralPropertyName
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.StringLiteralPropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NumericLiteralPropertyName'])
  @abstract
  def visit(
      self,
      a0: Optional[QQmlJS.AST.NumericLiteralPropertyName],
  ) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NumericLiteralPropertyName
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NumericLiteralPropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ComputedPropertyName'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ComputedPropertyName]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ComputedPropertyName *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ComputedPropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ArrayMemberExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ArrayMemberExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ArrayMemberExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ArrayMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FieldMemberExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.FieldMemberExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(FieldMemberExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FieldMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TaggedTemplate'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.TaggedTemplate]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(TaggedTemplate *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.TaggedTemplate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NewMemberExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.NewMemberExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NewMemberExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NewMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NewExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.NewExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NewExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NewExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CallExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.CallExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(CallExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.CallExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ArgumentList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ArgumentList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ArgumentList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ArgumentList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PostIncrementExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.PostIncrementExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(PostIncrementExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PostIncrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PostDecrementExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.PostDecrementExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(PostDecrementExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PostDecrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.DeleteExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.DeleteExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(DeleteExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.DeleteExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.VoidExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.VoidExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(VoidExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.VoidExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TypeOfExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.TypeOfExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(TypeOfExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.TypeOfExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PreIncrementExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.PreIncrementExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(PreIncrementExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PreIncrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PreDecrementExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.PreDecrementExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(PreDecrementExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PreDecrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UnaryPlusExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UnaryPlusExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UnaryPlusExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UnaryPlusExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UnaryMinusExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.UnaryMinusExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(UnaryMinusExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UnaryMinusExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TildeExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.TildeExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(TildeExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.TildeExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NotExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.NotExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NotExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NotExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.BinaryExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.BinaryExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(BinaryExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.BinaryExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ConditionalExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ConditionalExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ConditionalExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ConditionalExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CommaExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.CommaExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(CommaExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.CommaExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Block'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.Block]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(Block *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.Block]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.StatementList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.StatementList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(StatementList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.StatementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.VariableStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.VariableStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(VariableStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.VariableStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.VariableDeclarationList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.VariableDeclarationList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(VariableDeclarationList *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.VariableDeclarationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.EmptyStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.EmptyStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(EmptyStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.EmptyStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExpressionStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ExpressionStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ExpressionStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ExpressionStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.IfStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.IfStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(IfStatement *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.IfStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.DoWhileStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.DoWhileStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(DoWhileStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.DoWhileStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.WhileStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.WhileStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(WhileStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.WhileStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ForStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ForStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ForStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ForStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ForEachStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ForEachStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ForEachStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ForEachStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ContinueStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ContinueStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ContinueStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ContinueStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.BreakStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.BreakStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(BreakStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.BreakStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ReturnStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ReturnStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ReturnStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ReturnStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.YieldExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.YieldExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(YieldExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.YieldExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.WithStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.WithStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(WithStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.WithStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.SwitchStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.SwitchStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(SwitchStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.SwitchStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CaseBlock'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.CaseBlock]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(CaseBlock *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.CaseBlock]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CaseClauses'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.CaseClauses]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(CaseClauses *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.CaseClauses]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CaseClause'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.CaseClause]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(CaseClause *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.CaseClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.DefaultClause'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.DefaultClause]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(DefaultClause *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.DefaultClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.LabelledStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.LabelledStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(LabelledStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.LabelledStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ThrowStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ThrowStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ThrowStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ThrowStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TryStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.TryStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(TryStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.TryStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Catch'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.Catch]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(Catch *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.Catch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Finally'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.Finally]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(Finally *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.Finally]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FunctionDeclaration'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.FunctionDeclaration]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(FunctionDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FunctionDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FunctionExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.FunctionExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(FunctionExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FunctionExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FormalParameterList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.FormalParameterList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(FormalParameterList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FormalParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ClassExpression'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ClassExpression]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ClassExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ClassExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ClassDeclaration'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ClassDeclaration]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ClassDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ClassDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ClassElementList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ClassElementList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ClassElementList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ClassElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Program'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.Program]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(Program *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.Program]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NameSpaceImport'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.NameSpaceImport]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NameSpaceImport *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NameSpaceImport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ImportSpecifier'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ImportSpecifier]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ImportSpecifier *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ImportSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ImportsList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ImportsList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ImportsList *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ImportsList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NamedImports'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.NamedImports]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(NamedImports *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.NamedImports]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FromClause'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.FromClause]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(FromClause *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FromClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ImportClause'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ImportClause]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ImportClause *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ImportClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ImportDeclaration'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ImportDeclaration]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ImportDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ImportDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExportSpecifier'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ExportSpecifier]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ExportSpecifier *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ExportSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExportsList'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ExportsList]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ExportsList *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ExportsList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExportClause'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ExportClause]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ExportClause *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ExportClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExportDeclaration'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ExportDeclaration]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ExportDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ExportDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ESModule'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.ESModule]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(ESModule *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ESModule]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.DebuggerStatement'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.DebuggerStatement]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(DebuggerStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.DebuggerStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Type'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.Type]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(Type *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.Type]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TypeAnnotation'])
  @abstract
  def visit(self, a0: Optional[QQmlJS.AST.TypeAnnotation]) -> bool:
    """
    Qt's 'bool QQmlJS::AST::BaseVisitor::visit(TypeAnnotation *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.TypeAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiProgram'])
  @overload(NoneType)
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiProgram]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiProgram *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiProgram]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiHeaderItemList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiHeaderItemList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiHeaderItemList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiHeaderItemList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiPragmaValueList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiPragmaValueList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiPragmaValueList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiPragmaValueList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiPragma'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiPragma]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiPragma *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiPragma]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiImport'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiImport]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiImport *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiImport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiPublicMember'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiPublicMember]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiPublicMember *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiPublicMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiSourceElement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiSourceElement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiSourceElement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiSourceElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiObjectDefinition]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiObjectDefinition *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiObjectInitializer'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiObjectInitializer]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiObjectInitializer *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectInitializer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiObjectBinding'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiObjectBinding]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiObjectBinding *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiScriptBinding]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiScriptBinding *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiArrayBinding'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiArrayBinding]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiArrayBinding *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiArrayBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiParameterList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiParameterList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiParameterList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiObjectMemberList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiObjectMemberList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiObjectMemberList *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiArrayMemberList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiArrayMemberList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiArrayMemberList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiArrayMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiQualifiedId'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiQualifiedId]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiQualifiedId *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiEnumDeclaration'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiEnumDeclaration]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiEnumDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiEnumDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiEnumMemberList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiEnumMemberList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiEnumMemberList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiEnumMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiVersionSpecifier'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiVersionSpecifier]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiVersionSpecifier *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiVersionSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiInlineComponent'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiInlineComponent]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiInlineComponent *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiInlineComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiAnnotation'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiAnnotation]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiAnnotation *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiAnnotationList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiAnnotationList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiAnnotationList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiAnnotationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UiRequired'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UiRequired]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UiRequired *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiRequired]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TypeExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.TypeExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(TypeExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TypeExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ThisExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ThisExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ThisExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ThisExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.IdentifierExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.IdentifierExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(IdentifierExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.IdentifierExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NullExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.NullExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NullExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NullExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TrueLiteral'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.TrueLiteral]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(TrueLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TrueLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FalseLiteral'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.FalseLiteral]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(FalseLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FalseLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.SuperLiteral'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.SuperLiteral]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(SuperLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.SuperLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.StringLiteral'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.StringLiteral]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(StringLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.StringLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TemplateLiteral'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.TemplateLiteral]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(TemplateLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TemplateLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NumericLiteral'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.NumericLiteral]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NumericLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NumericLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.RegExpLiteral'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.RegExpLiteral]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(RegExpLiteral *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.RegExpLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ArrayPattern'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ArrayPattern]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ArrayPattern *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ArrayPattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ObjectPattern'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ObjectPattern]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ObjectPattern *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ObjectPattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PatternElementList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.PatternElementList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(PatternElementList *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PatternPropertyList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.PatternPropertyList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(PatternPropertyList *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternPropertyList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PatternElement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.PatternElement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(PatternElement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PatternProperty'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.PatternProperty]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(PatternProperty *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternProperty]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Elision'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.Elision]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(Elision *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Elision]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NestedExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.NestedExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NestedExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NestedExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.IdentifierPropertyName'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.IdentifierPropertyName],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(IdentifierPropertyName
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.IdentifierPropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.StringLiteralPropertyName'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.StringLiteralPropertyName],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(StringLiteralPropertyName
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.StringLiteralPropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NumericLiteralPropertyName'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.NumericLiteralPropertyName],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NumericLiteralPropertyName
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NumericLiteralPropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ComputedPropertyName'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ComputedPropertyName]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ComputedPropertyName *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ComputedPropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ArrayMemberExpression'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.ArrayMemberExpression],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ArrayMemberExpression
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ArrayMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FieldMemberExpression'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.FieldMemberExpression],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(FieldMemberExpression
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FieldMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TaggedTemplate'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.TaggedTemplate]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(TaggedTemplate *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TaggedTemplate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NewMemberExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.NewMemberExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NewMemberExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NewMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NewExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.NewExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NewExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NewExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CallExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.CallExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(CallExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CallExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ArgumentList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ArgumentList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ArgumentList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ArgumentList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PostIncrementExpression'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.PostIncrementExpression],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(PostIncrementExpression
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PostIncrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PostDecrementExpression'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.PostDecrementExpression],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(PostDecrementExpression
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PostDecrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.DeleteExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.DeleteExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(DeleteExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DeleteExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.VoidExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.VoidExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(VoidExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.VoidExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TypeOfExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.TypeOfExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(TypeOfExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TypeOfExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PreIncrementExpression'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.PreIncrementExpression],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(PreIncrementExpression
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PreIncrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.PreDecrementExpression'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.PreDecrementExpression],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(PreDecrementExpression
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PreDecrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UnaryPlusExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UnaryPlusExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UnaryPlusExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UnaryPlusExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.UnaryMinusExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.UnaryMinusExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(UnaryMinusExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UnaryMinusExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TildeExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.TildeExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(TildeExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TildeExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NotExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.NotExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NotExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NotExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.BinaryExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.BinaryExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(BinaryExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.BinaryExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ConditionalExpression'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.ConditionalExpression],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ConditionalExpression
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ConditionalExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CommaExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.CommaExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(CommaExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CommaExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Block'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.Block]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(Block *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Block]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.StatementList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.StatementList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(StatementList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.StatementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.VariableStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.VariableStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(VariableStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.VariableStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.VariableDeclarationList'])
  @abstract
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.VariableDeclarationList],
  ) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(VariableDeclarationList
    *a0)', an abstract method: a class built on BaseVisitor writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.VariableDeclarationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.EmptyStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.EmptyStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(EmptyStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.EmptyStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExpressionStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ExpressionStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ExpressionStatement *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExpressionStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.IfStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.IfStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(IfStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.IfStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.DoWhileStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.DoWhileStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(DoWhileStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DoWhileStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.WhileStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.WhileStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(WhileStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.WhileStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ForStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ForStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ForStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ForStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ForEachStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ForEachStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ForEachStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ForEachStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ContinueStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ContinueStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ContinueStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ContinueStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.BreakStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.BreakStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(BreakStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.BreakStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ReturnStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ReturnStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ReturnStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ReturnStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.YieldExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.YieldExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(YieldExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.YieldExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.WithStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.WithStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(WithStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.WithStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.SwitchStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.SwitchStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(SwitchStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.SwitchStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CaseBlock'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.CaseBlock]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(CaseBlock *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CaseBlock]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CaseClauses'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.CaseClauses]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(CaseClauses *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CaseClauses]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.CaseClause'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.CaseClause]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(CaseClause *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CaseClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.DefaultClause'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.DefaultClause]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(DefaultClause *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DefaultClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.LabelledStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.LabelledStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(LabelledStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.LabelledStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ThrowStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ThrowStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ThrowStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ThrowStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TryStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.TryStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(TryStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TryStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Catch'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.Catch]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(Catch *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Catch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Finally'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.Finally]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(Finally *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Finally]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FunctionDeclaration'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.FunctionDeclaration]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(FunctionDeclaration *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FunctionDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FunctionExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.FunctionExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(FunctionExpression *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FunctionExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FormalParameterList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.FormalParameterList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(FormalParameterList *a0)',
    an abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FormalParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ClassExpression'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ClassExpression]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ClassExpression *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ClassExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ClassDeclaration'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ClassDeclaration]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ClassDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ClassDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ClassElementList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ClassElementList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ClassElementList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ClassElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Program'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.Program]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(Program *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Program]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NameSpaceImport'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.NameSpaceImport]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NameSpaceImport *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NameSpaceImport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ImportSpecifier'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ImportSpecifier]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ImportSpecifier *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ImportSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ImportsList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ImportsList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ImportsList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ImportsList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.NamedImports'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.NamedImports]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(NamedImports *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NamedImports]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.FromClause'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.FromClause]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(FromClause *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FromClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ImportClause'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ImportClause]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ImportClause *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ImportClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ImportDeclaration'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ImportDeclaration]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ImportDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ImportDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExportSpecifier'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ExportSpecifier]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ExportSpecifier *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExportSpecifier]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExportsList'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ExportsList]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ExportsList *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExportsList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExportClause'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ExportClause]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ExportClause *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExportClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ExportDeclaration'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ExportDeclaration]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ExportDeclaration *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExportDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.ESModule'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.ESModule]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(ESModule *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ESModule]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.DebuggerStatement'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.DebuggerStatement]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(DebuggerStatement *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DebuggerStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.Type'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.Type]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(Type *a0)', an abstract
    method: a class built on BaseVisitor writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Type]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(WAIT['QQmlJS.AST.TypeAnnotation'])
  @abstract
  def endVisit(self, ast: Optional[QQmlJS.AST.TypeAnnotation]) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::endVisit(TypeAnnotation *a0)', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TypeAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def throwRecursionDepthError(self) -> None:
    """
    Qt's 'void QQmlJS::AST::BaseVisitor::throwRecursionDepthError()', an
    abstract method: a class built on BaseVisitor writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-basevisitor.html
    """
