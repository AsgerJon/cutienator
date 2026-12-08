"""
QQmlJSImportVisitor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimportvisitor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSImportVisitor to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QSet, QStringList
from ..QtQml import QQmlJS
from . import QQmlSA, QQmlJSImporter, QQmlJSScope

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlJSAnnotation, QQmlJSFixSuggestion, QQmlJSLogger
  from . import QQmlJSMetaPropertyBinding, QQmlJSMetaSignalHandler
  from . import QQmlJSResourceFileMapper, QQmlJSScopesById
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSFixSuggestion = WAIT['QQmlJSFixSuggestion']
  QQmlJSLogger = WAIT['QQmlJSLogger']
  QQmlJSMetaPropertyBinding = WAIT['QQmlJSMetaPropertyBinding']
  QQmlJSResourceFileMapper = WAIT['QQmlJSResourceFileMapper']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSImportVisitor(QQmlJS.AST.Visitor):
  """
  The cute side of Qt's QQmlJSImportVisitor: a plain Python object standing
  in front of one C++ QQmlJSImportVisitor.

  It is built on the cute 'QQmlJS::AST::Visitor', as Qt's QQmlJSImportVisitor
  is built on Qt's QQmlJS::AST::Visitor, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJSImportVisitor that has a ritual and that
  Python can call so far, 45 names in all: 'logger', 'imports',
  'addressableScopes', 'knownUnresolvedTypes', 'signalHandlers',
  'implicitImportDirectory', 'importer', 'seenModuleQualifiers', 'visit',
  'endVisit', 'throwRecursionDepthError', 'createAttachedAndGroupedScopes',
  'openAttachedAndGroupedScopes', 'forgetFunctionExpression',
  'populateRuntimeFunctionIndicesForDocument', 'enterEnvironment',
  'enterEnvironmentNonUnique', 'leaveEnvironment',
  'warnMissingPropertyForBinding', 'parseAnnotations', 'setAllBindings',
  'addDefaultProperties', 'processDefaultProperties',
  'processPropertyBindings', 'checkRequiredProperties',
  'processPropertyTypes', 'processMethodTypes',
  'processPropertyBindingObjects', 'flushPendingSignalParameters',
  'rootScopeIsValid', 'parseBindingExpression', 'isImportPrefix',
  'importBaseModules', 'resolveAliases', 'populatePropertyAliases',
  'resolveGroupProperties', 'handleIdDeclaration', 'handleLiteralBinding',
  'visitFunctionExpressionHelper', 'processImportWarnings',
  'addImportWithLocation', 'populateCurrentScope', 'enterRootScope',
  'importFromHost', 'importFromQrc'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQmlJSImportVisitor that Python
  can read are attributes, 20 in all: 'm_implicitImportDirectory',
  'm_qmldirFiles', 'm_importer', 'm_logger', 'm_nextIsInlineComponent',
  'm_rootIsSingleton', 'm_scopesById', 'm_rootScopeImports',
  'm_importLocations', 'm_usedTypes', 'm_bindings',
  'm_thisScriptBindingIsJavaScript', 'm_pendingMethodAnnotations',
  'm_pendingPropertyTypes', 'm_pendingMethodTypeAnnotations',
  'm_pendingPropertyObjectBindings', 'm_requiredProperties',
  'm_signalHandlers', 'm_pendingSignalHandler', 'm_seenModuleQualifiers'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSImportVisitor::~QQmlJSImportVisitor()': the destructor:
    Python never removes a C++ QQmlJSImportVisitor.
  - Qt's 'QQmlJSScope::Ptr QQmlJSImportVisitor::result() const': gives a type
    Python has no way to take yet.
  - Qt's 'QQmlJSLogger *QQmlJSImportVisitor::logger()': takes in Python what
    'const QQmlJSLogger *QQmlJSImportVisitor::logger() const' takes.
  - Qt's 'QList<QQmlJSScope::ConstPtr> QQmlJSImportVisitor::qmlTypes()
    const': gives a type Python has no way to take yet.
  - Qt's 'QHash<QV4::CompiledData::Location, QQmlJSScope::ConstPtr>
    QQmlJSImportVisitor::scopesBylocation() const': gives a type Python has
    no way to take yet.
  - Qt's 'const QQmlJSImporter *QQmlJSImportVisitor::importer() const': takes
    in Python what 'QQmlJSImporter *QQmlJSImportVisitor::importer()' takes.
  - Qt's 'bool QQmlJSImportVisitor::checkCustomParser(const
    QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
  - Qt's 'void QQmlJSImportVisitor::setScopeName(QQmlJSScope::Ptr &scope,
    QQmlJSScope::ScopeType type, const QString &name)': names
    'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'bool QQmlJSImportVisitor::safeInsertJSIdentifier(QQmlJSScope::Ptr
    &scope, const QString &name, const QQmlJSScope::JavaScriptIdentifier
    &identifier)': names 'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'QQmlJSMetaMethod::RelativeFunctionIndex
    QQmlJSImportVisitor::addFunctionOrExpression(const QQmlJSScope::ConstPtr
    &scope, const QString &name)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
  - Qt's 'int
    QQmlJSImportVisitor::synthesizeCompilationUnitRuntimeFunctionIndices(
    const QQmlJSScope::Ptr &scope, int count) const': names
    'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'bool QQmlJSImportVisitor::checkTypeResolved(const
    QQmlJSScope::ConstPtr &type)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
  - Qt's 'void QQmlJSImportVisitor::warnUnresolvedType(const
    QQmlJSScope::ConstPtr &type) const': names 'QQmlJSScope::ConstPtr', which
    has no cute class yet.
  - Qt's 'void QQmlJSImportVisitor::breakInheritanceCycles(const
    QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which has no cute
    class yet.
  - Qt's 'void QQmlJSImportVisitor::checkDeprecation(const
    QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
  - Qt's 'void
    QQmlJSImportVisitor::checkGroupedAndAttachedScopes(QQmlJSScope::ConstPtr
    scope)': takes a type Python has no way to hand over yet.
  - Qt's 'void QQmlJSImportVisitor::checkForComponentTypeWithProperties(const
    QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
  - Qt's 'void QQmlJSImportVisitor::checkSignal(const QQmlJSScope::ConstPtr
    &signalScope, const QQmlJS::SourceLocation &location, const QString
    &handlerName, const QStringList &handlerParameters)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 116 functions Qt declares: 1 a template; 1 not a gap.

  What to expect
  --------------

  - The C++ QQmlJSImportVisitor is created at the first use, not by
    'QQmlJSImportVisitor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJSImportVisitor.
  - Each name of Qt's QQmlJSImportVisitor that has no cute function yet,
    'addFunctionOrExpression', 'breakInheritanceCycles', 'checkCustomParser',
    'checkDeprecation', 'checkForComponentTypeWithProperties',
    'checkGroupedAndAttachedScopes', 'checkSignal', 'checkTypeResolved',
    'qmlTypes', 'result', 'safeInsertJSIdentifier', 'scopesBylocation',
    'setScopeName', 'synthesizeCompilationUnitRuntimeFunctionIndices',
    'warnUnresolvedType', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QQmlJSImportVisitor, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class BindingExpressionParseResult(CuteNum, scoped=True):
    """
    The enum 'QQmlJSImportVisitor::BindingExpressionParseResult' of Qt, with
    the 4 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    Invalid = Kee[int](0)
    Script = Kee[int](1)
    Literal = Kee[int](2)
    Translation = Kee[int](3)

  class BindingForPropertyDefintion(CuteNum, scoped=True):
    """
    The enum 'QQmlJSImportVisitor::BindingForPropertyDefintion' of Qt, with
    the 2 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    Yes = Kee[int](0)
    No = Kee[int](1)

  #  The classes Qt writes inside QQmlJSImportVisitor, each a class in here
  #  as in C++.

  class PendingMethodTypeAnnotations(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImportVisitor::PendingMethodTypeAnnotations:
    a plain Python object standing in front of one C++
    QQmlJSImportVisitor::PendingMethodTypeAnnotations.

    C++ hands a QQmlJSImportVisitor::PendingMethodTypeAnnotations around as a
    copy, so every C++ QQmlJSImportVisitor::PendingMethodTypeAnnotations
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSImportVisitor::PendingMethodTypeAnnotations
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QQmlJSImportVisitor::PendingMethodTypeAnnotations that
    Python can read are attributes, 1 in all: 'methodName'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSImportVisitor::PendingMethodTypeAnnotations::
      ~PendingMethodTypeAnnotations()': the destructor: Python removes its
      C++ QQmlJSImportVisitor::PendingMethodTypeAnnotations by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQmlJSImportVisitor::PendingMethodTypeAnnotations is created at
      the first use, not by
      'QQmlJSImportVisitor::PendingMethodTypeAnnotations(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImportVisitor::PendingMethodTypeAnnotations
      back gives a copy the ritual made for Python, in a new cute
      QQmlJSImportVisitor::PendingMethodTypeAnnotations.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImportVisitor::PendingMethodTypeAnnotations'

    #  Qt's '~QQmlJSImportVisitor::PendingMethodTypeAnnotations()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQmlJSImportVisitor::PendingMethodTypeAnnotations behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QQmlJSImportVisitor28PendingMethodTypeAnnotationsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQmlJSImportVisitor::PendingMethodTypeAnnotations, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    methodName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @methodName.GET
    def _getMethodName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSImportVisitor::PendingMethodTypeAnnotations::methodName'.
      """
      #  reads the data member QString
      #      QQmlJSImportVisitor::PendingMethodTypeAnnotations::methodName
      return self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor28PendingMethodTypeAnnotations10'
          'methodName',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @methodName.SET
    def _setMethodName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSImportVisitor::PendingMethodTypeAnnotations::methodName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('methodName', value, str)
      #  writes the data member QString
      #      QQmlJSImportVisitor::PendingMethodTypeAnnotations::methodName
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor28PendingMethodTypeAnnotations10'
          'methodName',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PendingMethodTypeAnnotations:
      """
      Gives a new QQmlJSImportVisitor::PendingMethodTypeAnnotations made by
      Qt's copy constructor: a C++
      QQmlJSImportVisitor::PendingMethodTypeAnnotations of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSImportVisitor.PendingMethodTypeAnnotations(self)

    def __deepcopy__(self, memo: dict) -> PendingMethodTypeAnnotations:
      """As '__copy__': C++ copies a QQmlJSImportVisitor::PendingMethodTypeAnnotations whole."""
      return QQmlJSImportVisitor.PendingMethodTypeAnnotations(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::PendingMethodTypeAnnotations::
      PendingMethodTypeAnnotations()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-pendingmethodtypeannotations.html
      """
      #  QQmlJSImportVisitor::PendingMethodTypeAnnotations::
      #      PendingMethodTypeAnnotations()
      self._noteCreation(
          QQmlJSImportVisitor.PendingMethodTypeAnnotations,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor28PendingMethodTypeAnnotations'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJSImportVisitor.PendingMethodTypeAnnotations,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::PendingMethodTypeAnnotations::
      PendingMethodTypeAnnotations(const
      QQmlJSImportVisitor::PendingMethodTypeAnnotations &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-pendingmethodtypeannotations.html

      Parameters
      ----------

      other : QQmlJSImportVisitor.PendingMethodTypeAnnotations
        Passed on as a value: Qt reads the C++
        QQmlJSImportVisitor::PendingMethodTypeAnnotations, which stays
        Python's own.
      """
      #  QQmlJSImportVisitor::PendingMethodTypeAnnotations::
      #      PendingMethodTypeAnnotations(const
      #      QQmlJSImportVisitor::PendingMethodTypeAnnotations &other)
      self._noteCreation(
          QQmlJSImportVisitor.PendingMethodTypeAnnotations,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor28PendingMethodTypeAnnotations'
              'C1ERKS0_',
              self._valueOf(other),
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

  #  Qt's 'QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>': the
  #  list of QQmlJSImportVisitor::PendingMethodTypeAnnotations, which
  #  'QList[PendingMethodTypeAnnotations]' gives. It is made here, so that
  #  there is one as soon as there can be a
  #  QQmlJSImportVisitor::PendingMethodTypeAnnotations.
  QList.createSpecialization(
      PendingMethodTypeAnnotations, 'value',
      make='ritual_list_make_QQmlJSImportVisitor__PendingMethodTypeAnnotations',
      add='ritual_list_add_QQmlJSImportVisitor__PendingMethodTypeAnnotations',
      size='ritual_list_size_QQmlJSImportVisitor__PendingMethodTypeAnnotations',
      at='ritual_list_at_QQmlJSImportVisitor__PendingMethodTypeAnnotations',
      drop='ritual_list_drop_QQmlJSImportVisitor__PendingMethodTypeAnnotations',
  )

  class PendingPropertyObjectBinding(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImportVisitor::PendingPropertyObjectBinding:
    a plain Python object standing in front of one C++
    QQmlJSImportVisitor::PendingPropertyObjectBinding.

    C++ hands a QQmlJSImportVisitor::PendingPropertyObjectBinding around as a
    copy, so every C++ QQmlJSImportVisitor::PendingPropertyObjectBinding
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSImportVisitor::PendingPropertyObjectBinding
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QQmlJSImportVisitor::PendingPropertyObjectBinding that
    Python can read are attributes, 3 in all: 'name', 'location', 'onToken';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSImportVisitor::PendingPropertyObjectBinding::
      ~PendingPropertyObjectBinding()': the destructor: Python removes its
      C++ QQmlJSImportVisitor::PendingPropertyObjectBinding by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQmlJSImportVisitor::PendingPropertyObjectBinding is created at
      the first use, not by
      'QQmlJSImportVisitor::PendingPropertyObjectBinding(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImportVisitor::PendingPropertyObjectBinding
      back gives a copy the ritual made for Python, in a new cute
      QQmlJSImportVisitor::PendingPropertyObjectBinding.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImportVisitor::PendingPropertyObjectBinding'

    #  Qt's '~QQmlJSImportVisitor::PendingPropertyObjectBinding()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQmlJSImportVisitor::PendingPropertyObjectBinding behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QQmlJSImportVisitor28PendingPropertyObjectBindingD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQmlJSImportVisitor::PendingPropertyObjectBinding, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    location = Field()
    onToken = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSImportVisitor::PendingPropertyObjectBinding::name'.
      """
      #  reads the data member QString
      #      QQmlJSImportVisitor::PendingPropertyObjectBinding::name
      return self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor28PendingPropertyObjectBinding4n'
          'ame',
      )

    @location.GET
    def _getLocation(self) -> QQmlJS.SourceLocation:
      """
      Reads Qt's data member 'QQmlJS::SourceLocation
      QQmlJSImportVisitor::PendingPropertyObjectBinding::location' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQmlJSImportVisitor::PendingPropertyObjectBinding. It
      keeps this object alive while it is held.
      """
      #  reads the data member QQmlJS::SourceLocation
      #      QQmlJSImportVisitor::PendingPropertyObjectBinding::location
      address = self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor28PendingPropertyObjectBinding8l'
          'ocation',
      )
      return QQmlJS.SourceLocation._cuteInside(address, self)

    @onToken.GET
    def _getOnToken(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSImportVisitor::PendingPropertyObjectBinding::onToken'.
      """
      #  reads the data member bool
      #      QQmlJSImportVisitor::PendingPropertyObjectBinding::onToken
      return self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor28PendingPropertyObjectBinding7o'
          'nToken',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSImportVisitor::PendingPropertyObjectBinding::name'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QQmlJSImportVisitor::PendingPropertyObjectBinding::name
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor28PendingPropertyObjectBinding4n'
          'ame',
          value,
      )

    @location.SET
    def _setLocation(self, value: QQmlJS.SourceLocation) -> None:
      """
      Writes Qt's data member 'QQmlJS::SourceLocation
      QQmlJSImportVisitor::PendingPropertyObjectBinding::location'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.SourceLocation):
        raise TypeException('location', value, QQmlJS.SourceLocation)
      #  writes the data member QQmlJS::SourceLocation
      #      QQmlJSImportVisitor::PendingPropertyObjectBinding::location
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor28PendingPropertyObjectBinding8l'
          'ocation',
          self._valueOf(value),
      )

    @onToken.SET
    def _setOnToken(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSImportVisitor::PendingPropertyObjectBinding::onToken'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('onToken', value, bool)
      #  writes the data member bool
      #      QQmlJSImportVisitor::PendingPropertyObjectBinding::onToken
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor28PendingPropertyObjectBinding7o'
          'nToken',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PendingPropertyObjectBinding:
      """
      Gives a new QQmlJSImportVisitor::PendingPropertyObjectBinding made by
      Qt's copy constructor: a C++
      QQmlJSImportVisitor::PendingPropertyObjectBinding of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSImportVisitor.PendingPropertyObjectBinding(self)

    def __deepcopy__(self, memo: dict) -> PendingPropertyObjectBinding:
      """As '__copy__': C++ copies a QQmlJSImportVisitor::PendingPropertyObjectBinding whole."""
      return QQmlJSImportVisitor.PendingPropertyObjectBinding(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::PendingPropertyObjectBinding::
      PendingPropertyObjectBinding()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-pendingpropertyobjectbinding.html
      """
      #  QQmlJSImportVisitor::PendingPropertyObjectBinding::
      #      PendingPropertyObjectBinding()
      self._noteCreation(
          QQmlJSImportVisitor.PendingPropertyObjectBinding,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor28PendingPropertyObjectBinding'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJSImportVisitor.PendingPropertyObjectBinding,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::PendingPropertyObjectBinding::
      PendingPropertyObjectBinding(const
      QQmlJSImportVisitor::PendingPropertyObjectBinding &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-pendingpropertyobjectbinding.html

      Parameters
      ----------

      other : QQmlJSImportVisitor.PendingPropertyObjectBinding
        Passed on as a value: Qt reads the C++
        QQmlJSImportVisitor::PendingPropertyObjectBinding, which stays
        Python's own.
      """
      #  QQmlJSImportVisitor::PendingPropertyObjectBinding::
      #      PendingPropertyObjectBinding(const
      #      QQmlJSImportVisitor::PendingPropertyObjectBinding &other)
      self._noteCreation(
          QQmlJSImportVisitor.PendingPropertyObjectBinding,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor28PendingPropertyObjectBinding'
              'C1ERKS0_',
              self._valueOf(other),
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

  #  Qt's 'QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>': the
  #  list of QQmlJSImportVisitor::PendingPropertyObjectBinding, which
  #  'QList[PendingPropertyObjectBinding]' gives. It is made here, so that
  #  there is one as soon as there can be a
  #  QQmlJSImportVisitor::PendingPropertyObjectBinding.
  QList.createSpecialization(
      PendingPropertyObjectBinding, 'value',
      make='ritual_list_make_QQmlJSImportVisitor__PendingPropertyObjectBinding',
      add='ritual_list_add_QQmlJSImportVisitor__PendingPropertyObjectBinding',
      size='ritual_list_size_QQmlJSImportVisitor__PendingPropertyObjectBinding',
      at='ritual_list_at_QQmlJSImportVisitor__PendingPropertyObjectBinding',
      drop='ritual_list_drop_QQmlJSImportVisitor__PendingPropertyObjectBinding',
  )

  class PendingPropertyType(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImportVisitor::PendingPropertyType: a plain
    Python object standing in front of one C++
    QQmlJSImportVisitor::PendingPropertyType.

    C++ hands a QQmlJSImportVisitor::PendingPropertyType around as a copy, so
    every C++ QQmlJSImportVisitor::PendingPropertyType behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSImportVisitor::PendingPropertyType yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSImportVisitor::PendingPropertyType that Python can read are
    attributes, 2 in all: 'name', 'location'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlJSImportVisitor::PendingPropertyType::~PendingPropertyType()': the
      destructor: Python removes its C++
      QQmlJSImportVisitor::PendingPropertyType by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlJSImportVisitor::PendingPropertyType is created at the
      first use, not by 'QQmlJSImportVisitor::PendingPropertyType(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImportVisitor::PendingPropertyType back gives
      a copy the ritual made for Python, in a new cute
      QQmlJSImportVisitor::PendingPropertyType.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImportVisitor::PendingPropertyType'

    #  Qt's '~QQmlJSImportVisitor::PendingPropertyType()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlJSImportVisitor::PendingPropertyType behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QQmlJSImportVisitor19PendingPropertyTypeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSImportVisitor::PendingPropertyType,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    location = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSImportVisitor::PendingPropertyType::name'.
      """
      #  reads the data member QString
      #      QQmlJSImportVisitor::PendingPropertyType::name
      return self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor19PendingPropertyType4name',
      )

    @location.GET
    def _getLocation(self) -> QQmlJS.SourceLocation:
      """
      Reads Qt's data member 'QQmlJS::SourceLocation
      QQmlJSImportVisitor::PendingPropertyType::location' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQmlJSImportVisitor::PendingPropertyType. It keeps this
      object alive while it is held.
      """
      #  reads the data member QQmlJS::SourceLocation
      #      QQmlJSImportVisitor::PendingPropertyType::location
      address = self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor19PendingPropertyType8location',
      )
      return QQmlJS.SourceLocation._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSImportVisitor::PendingPropertyType::name'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QQmlJSImportVisitor::PendingPropertyType::name
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor19PendingPropertyType4name',
          value,
      )

    @location.SET
    def _setLocation(self, value: QQmlJS.SourceLocation) -> None:
      """
      Writes Qt's data member 'QQmlJS::SourceLocation
      QQmlJSImportVisitor::PendingPropertyType::location'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.SourceLocation):
        raise TypeException('location', value, QQmlJS.SourceLocation)
      #  writes the data member QQmlJS::SourceLocation
      #      QQmlJSImportVisitor::PendingPropertyType::location
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor19PendingPropertyType8location',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PendingPropertyType:
      """
      Gives a new QQmlJSImportVisitor::PendingPropertyType made by Qt's copy
      constructor: a C++ QQmlJSImportVisitor::PendingPropertyType of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlJSImportVisitor.PendingPropertyType(self)

    def __deepcopy__(self, memo: dict) -> PendingPropertyType:
      """As '__copy__': C++ copies a QQmlJSImportVisitor::PendingPropertyType whole."""
      return QQmlJSImportVisitor.PendingPropertyType(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::PendingPropertyType::PendingPropertyType()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-pendingpropertytype.html
      """
      #  QQmlJSImportVisitor::PendingPropertyType::PendingPropertyType()
      self._noteCreation(
          QQmlJSImportVisitor.PendingPropertyType, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor19PendingPropertyTypeC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJSImportVisitor.PendingPropertyType,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::PendingPropertyType::PendingPropertyType(const
      QQmlJSImportVisitor::PendingPropertyType &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-pendingpropertytype.html

      Parameters
      ----------

      other : QQmlJSImportVisitor.PendingPropertyType
        Passed on as a value: Qt reads the C++
        QQmlJSImportVisitor::PendingPropertyType, which stays Python's own.
      """
      #  QQmlJSImportVisitor::PendingPropertyType::PendingPropertyType(const
      #      QQmlJSImportVisitor::PendingPropertyType &other)
      self._noteCreation(
          QQmlJSImportVisitor.PendingPropertyType, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor19PendingPropertyTypeC1ERKS0_',
              self._valueOf(other),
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

  #  Qt's 'QList<QQmlJSImportVisitor::PendingPropertyType>': the list of
  #  QQmlJSImportVisitor::PendingPropertyType, which
  #  'QList[PendingPropertyType]' gives. It is made here, so that there is
  #  one as soon as there can be a QQmlJSImportVisitor::PendingPropertyType.
  QList.createSpecialization(
      PendingPropertyType, 'value',
      make='ritual_list_make_QQmlJSImportVisitor__PendingPropertyType',
      add='ritual_list_add_QQmlJSImportVisitor__PendingPropertyType',
      size='ritual_list_size_QQmlJSImportVisitor__PendingPropertyType',
      at='ritual_list_at_QQmlJSImportVisitor__PendingPropertyType',
      drop='ritual_list_drop_QQmlJSImportVisitor__PendingPropertyType',
  )

  class RequiredProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImportVisitor::RequiredProperty: a plain
    Python object standing in front of one C++
    QQmlJSImportVisitor::RequiredProperty.

    C++ hands a QQmlJSImportVisitor::RequiredProperty around as a copy, so
    every C++ QQmlJSImportVisitor::RequiredProperty behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSImportVisitor::RequiredProperty yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSImportVisitor::RequiredProperty that Python can read are
    attributes, 2 in all: 'name', 'location'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSImportVisitor::RequiredProperty::~RequiredProperty()': the
      destructor: Python removes its C++
      QQmlJSImportVisitor::RequiredProperty by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQmlJSImportVisitor::RequiredProperty is created at the first
      use, not by 'QQmlJSImportVisitor::RequiredProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImportVisitor::RequiredProperty back gives a
      copy the ritual made for Python, in a new cute
      QQmlJSImportVisitor::RequiredProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImportVisitor::RequiredProperty'

    #  Qt's '~QQmlJSImportVisitor::RequiredProperty()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQmlJSImportVisitor::RequiredProperty behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QQmlJSImportVisitor16RequiredPropertyD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSImportVisitor::RequiredProperty, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    name = Field()
    location = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSImportVisitor::RequiredProperty::name'.
      """
      #  reads the data member QString
      #      QQmlJSImportVisitor::RequiredProperty::name
      return self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor16RequiredProperty4name',
      )

    @location.GET
    def _getLocation(self) -> QQmlJS.SourceLocation:
      """
      Reads Qt's data member 'QQmlJS::SourceLocation
      QQmlJSImportVisitor::RequiredProperty::location' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQmlJSImportVisitor::RequiredProperty. It keeps this
      object alive while it is held.
      """
      #  reads the data member QQmlJS::SourceLocation
      #      QQmlJSImportVisitor::RequiredProperty::location
      address = self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor16RequiredProperty8location',
      )
      return QQmlJS.SourceLocation._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSImportVisitor::RequiredProperty::name'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QQmlJSImportVisitor::RequiredProperty::name
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor16RequiredProperty4name', value,
      )

    @location.SET
    def _setLocation(self, value: QQmlJS.SourceLocation) -> None:
      """
      Writes Qt's data member 'QQmlJS::SourceLocation
      QQmlJSImportVisitor::RequiredProperty::location'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.SourceLocation):
        raise TypeException('location', value, QQmlJS.SourceLocation)
      #  writes the data member QQmlJS::SourceLocation
      #      QQmlJSImportVisitor::RequiredProperty::location
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor16RequiredProperty8location',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RequiredProperty:
      """
      Gives a new QQmlJSImportVisitor::RequiredProperty made by Qt's copy
      constructor: a C++ QQmlJSImportVisitor::RequiredProperty of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlJSImportVisitor.RequiredProperty(self)

    def __deepcopy__(self, memo: dict) -> RequiredProperty:
      """As '__copy__': C++ copies a QQmlJSImportVisitor::RequiredProperty whole."""
      return QQmlJSImportVisitor.RequiredProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::RequiredProperty::RequiredProperty()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-requiredproperty.html
      """
      #  QQmlJSImportVisitor::RequiredProperty::RequiredProperty()
      self._noteCreation(
          QQmlJSImportVisitor.RequiredProperty, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor16RequiredPropertyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSImportVisitor.RequiredProperty) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::RequiredProperty::RequiredProperty(const
      QQmlJSImportVisitor::RequiredProperty &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-requiredproperty.html

      Parameters
      ----------

      other : QQmlJSImportVisitor.RequiredProperty
        Passed on as a value: Qt reads the C++
        QQmlJSImportVisitor::RequiredProperty, which stays Python's own.
      """
      #  QQmlJSImportVisitor::RequiredProperty::RequiredProperty(const
      #      QQmlJSImportVisitor::RequiredProperty &other)
      self._noteCreation(
          QQmlJSImportVisitor.RequiredProperty, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor16RequiredPropertyC1ERKS0_',
              self._valueOf(other),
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

  #  Qt's 'QList<QQmlJSImportVisitor::RequiredProperty>': the list of
  #  QQmlJSImportVisitor::RequiredProperty, which 'QList[RequiredProperty]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQmlJSImportVisitor::RequiredProperty.
  QList.createSpecialization(
      RequiredProperty, 'value',
      make='ritual_list_make_QQmlJSImportVisitor__RequiredProperty',
      add='ritual_list_add_QQmlJSImportVisitor__RequiredProperty',
      size='ritual_list_size_QQmlJSImportVisitor__RequiredProperty',
      at='ritual_list_at_QQmlJSImportVisitor__RequiredProperty',
      drop='ritual_list_drop_QQmlJSImportVisitor__RequiredProperty',
  )

  class UnfinishedBinding(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImportVisitor::UnfinishedBinding: a plain
    Python object standing in front of one C++
    QQmlJSImportVisitor::UnfinishedBinding.

    C++ hands a QQmlJSImportVisitor::UnfinishedBinding around as a copy, so
    every C++ QQmlJSImportVisitor::UnfinishedBinding behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSImportVisitor::UnfinishedBinding yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSImportVisitor::UnfinishedBinding that Python can read are
    attributes, 1 in all: 'specifier'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSImportVisitor::UnfinishedBinding::~UnfinishedBinding()':
      the destructor: Python removes its C++
      QQmlJSImportVisitor::UnfinishedBinding by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQmlJSImportVisitor::UnfinishedBinding is created at the first
      use, not by 'QQmlJSImportVisitor::UnfinishedBinding(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImportVisitor::UnfinishedBinding back gives a
      copy the ritual made for Python, in a new cute
      QQmlJSImportVisitor::UnfinishedBinding.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImportVisitor::UnfinishedBinding'

    #  Qt's '~QQmlJSImportVisitor::UnfinishedBinding()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQmlJSImportVisitor::UnfinishedBinding behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QQmlJSImportVisitor17UnfinishedBindingD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSImportVisitor::UnfinishedBinding, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    specifier = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @specifier.GET
    def _getSpecifier(self) -> QQmlJSScope.BindingTargetSpecifier:
      """
      Reads Qt's data member 'QQmlJSScope::BindingTargetSpecifier
      QQmlJSImportVisitor::UnfinishedBinding::specifier'.
      """
      #  reads the data member QQmlJSScope::BindingTargetSpecifier
      #      QQmlJSImportVisitor::UnfinishedBinding::specifier
      return QQmlJSScope.BindingTargetSpecifier(self.uglySide.call(
          'ritual_get_19QQmlJSImportVisitor17UnfinishedBinding9specifier',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @specifier.SET
    def _setSpecifier(
        self,
        value: QQmlJSScope.BindingTargetSpecifier,
    ) -> None:
      """
      Writes Qt's data member 'QQmlJSScope::BindingTargetSpecifier
      QQmlJSImportVisitor::UnfinishedBinding::specifier'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJSScope.BindingTargetSpecifier):
        raise TypeException(
            'specifier', value, QQmlJSScope.BindingTargetSpecifier)
      #  writes the data member QQmlJSScope::BindingTargetSpecifier
      #      QQmlJSImportVisitor::UnfinishedBinding::specifier
      self.uglySide.call(
          'ritual_set_19QQmlJSImportVisitor17UnfinishedBinding9specifier',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UnfinishedBinding:
      """
      Gives a new QQmlJSImportVisitor::UnfinishedBinding made by Qt's copy
      constructor: a C++ QQmlJSImportVisitor::UnfinishedBinding of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlJSImportVisitor.UnfinishedBinding(self)

    def __deepcopy__(self, memo: dict) -> UnfinishedBinding:
      """As '__copy__': C++ copies a QQmlJSImportVisitor::UnfinishedBinding whole."""
      return QQmlJSImportVisitor.UnfinishedBinding(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::UnfinishedBinding::UnfinishedBinding()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-unfinishedbinding.html
      """
      #  QQmlJSImportVisitor::UnfinishedBinding::UnfinishedBinding()
      self._noteCreation(
          QQmlJSImportVisitor.UnfinishedBinding, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor17UnfinishedBindingC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSImportVisitor.UnfinishedBinding) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImportVisitor::UnfinishedBinding::UnfinishedBinding(const
      QQmlJSImportVisitor::UnfinishedBinding &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimportvisitor-unfinishedbinding.html

      Parameters
      ----------

      other : QQmlJSImportVisitor.UnfinishedBinding
        Passed on as a value: Qt reads the C++
        QQmlJSImportVisitor::UnfinishedBinding, which stays Python's own.
      """
      #  QQmlJSImportVisitor::UnfinishedBinding::UnfinishedBinding(const
      #      QQmlJSImportVisitor::UnfinishedBinding &other)
      self._noteCreation(
          QQmlJSImportVisitor.UnfinishedBinding, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN19QQmlJSImportVisitor17UnfinishedBindingC1ERKS0_',
              self._valueOf(other),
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

  #  Qt's 'QList<QQmlJSImportVisitor::UnfinishedBinding>': the list of
  #  QQmlJSImportVisitor::UnfinishedBinding, which 'QList[UnfinishedBinding]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QQmlJSImportVisitor::UnfinishedBinding.
  QList.createSpecialization(
      UnfinishedBinding, 'value',
      make='ritual_list_make_QQmlJSImportVisitor__UnfinishedBinding',
      add='ritual_list_add_QQmlJSImportVisitor__UnfinishedBinding',
      size='ritual_list_size_QQmlJSImportVisitor__UnfinishedBinding',
      at='ritual_list_at_QQmlJSImportVisitor__UnfinishedBinding',
      drop='ritual_list_drop_QQmlJSImportVisitor__UnfinishedBinding',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, QQmlJSResourceFileMapper)
  @overload(str, NoneType)
  def implicitImportDirectory(
      localFile: str,
      mapper: Optional[QQmlJSResourceFileMapper],
  ) -> str:
    """
    Calls Qt's 'QString QQmlJSImportVisitor::implicitImportDirectory(const
    QString &localFile, const QQmlJSResourceFileMapper *mapper)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#implicitImportDirectory

    Parameters
    ----------

    localFile : str
      Passed on as it is: a QString is made of it for the call.

    mapper : Optional[QQmlJSResourceFileMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSImportVisitor::implicitImportDirectory(const QString
    #      &localFile, const QQmlJSResourceFileMapper *mapper)
    return Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN19QQmlJSImportVisitor23implicitImportDirectoryERK7QString'
        'PK24QQmlJSResourceFileMapper',
        localFile, CuteMixin._addressOf(mapper),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSImportVisitor'

  #  A C++ QQmlJSImportVisitor Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJSImportVisitor'

  #  The functions Qt calls itself that QQmlJSImportVisitor is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'checkCustomParser': (
          'bool QQmlJSImportVisitor::checkCustomParser(const '
          'QQmlJSScope::ConstPtr &)',
      ),
      'safeInsertJSIdentifier': (
          'bool '
          'QQmlJSImportVisitor::safeInsertJSIdentifier(QQmlJSScope::Ptr &, '
          'const QString &, const QQmlJSScope::JavaScriptIdentifier &)',
      ),
  }

  #  The functions Qt calls itself that QQmlJSImportVisitor is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'leaveEnvironment': (
          ('_ZN19QQmlJSImportVisitor16leaveEnvironmentEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'parseBindingExpression': (
          ('_ZN19QQmlJSImportVisitor22parseBindingExpressionERK7QStringPKN6'
           'QQmlJS3AST9StatementEPKNS4_14UiPublicMemberE',
           ('int', 'enum',
            'QtQmlCompiler:QQmlJSImportVisitor.BindingExpressionParseResult'),
           (
               ('address', 'text', ''),
               ('address', 'address', 'QtQml:QQmlJS.AST.Statement'),
               ('address', 'address', 'QtQml:QQmlJS.AST.UiPublicMember'),
           )),
      ),
      'handleLiteralBinding': (
          ('_ZN19QQmlJSImportVisitor20handleLiteralBindingERK25QQmlJSMetaPr'
           'opertyBindingPKN6QQmlJS3AST14UiPublicMemberE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value',
                'QtQmlCompiler:QQmlJSMetaPropertyBinding'),
               ('address', 'address', 'QtQml:QQmlJS.AST.UiPublicMember'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSImportVisitor, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_implicitImportDirectory = Field()
  m_qmldirFiles = Field()
  m_importer = Field()
  m_logger = Field()
  m_nextIsInlineComponent = Field()
  m_rootIsSingleton = Field()
  m_scopesById = Field()
  m_rootScopeImports = Field()
  m_importLocations = Field()
  m_usedTypes = Field()
  m_bindings = Field()
  m_thisScriptBindingIsJavaScript = Field()
  m_pendingMethodAnnotations = Field()
  m_pendingPropertyTypes = Field()
  m_pendingMethodTypeAnnotations = Field()
  m_pendingPropertyObjectBindings = Field()
  m_requiredProperties = Field()
  m_signalHandlers = Field()
  m_pendingSignalHandler = Field()
  m_seenModuleQualifiers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_implicitImportDirectory.GET
  def _getM_implicitImportDirectory(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlJSImportVisitor::m_implicitImportDirectory'.
    """
    #  reads the data member QString
    #      QQmlJSImportVisitor::m_implicitImportDirectory
    return self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor25m_implicitImportDirectory',
    )

  @m_qmldirFiles.GET
  def _getM_qmldirFiles(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSImportVisitor::m_qmldirFiles'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSImportVisitor. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QQmlJSImportVisitor::m_qmldirFiles
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor13m_qmldirFiles',
    )
    return QStringList._cuteInside(address, self)

  @m_importer.GET
  def _getM_importer(self) -> Optional[QQmlJSImporter]:
    """
    Reads Qt's data member 'QQmlJSImporter *
    QQmlJSImportVisitor::m_importer'.
    """
    #  reads the data member QQmlJSImporter * QQmlJSImportVisitor::m_importer
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor10m_importer',
    )
    return QQmlJSImporter._cuteAt(address)

  @m_logger.GET
  def _getM_logger(self) -> Optional[QQmlJSLogger]:
    """
    Reads Qt's data member 'QQmlJSLogger * QQmlJSImportVisitor::m_logger'.
    """
    #  reads the data member QQmlJSLogger * QQmlJSImportVisitor::m_logger
    address = self.uglySide.call('ritual_get_19QQmlJSImportVisitor8m_logger')
    from . import QQmlJSLogger
    return QQmlJSLogger._cuteAt(address)

  @m_nextIsInlineComponent.GET
  def _getM_nextIsInlineComponent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJSImportVisitor::m_nextIsInlineComponent'.
    """
    #  reads the data member bool
    #      QQmlJSImportVisitor::m_nextIsInlineComponent
    return self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor23m_nextIsInlineComponent',
    )

  @m_rootIsSingleton.GET
  def _getM_rootIsSingleton(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSImportVisitor::m_rootIsSingleton'.
    """
    #  reads the data member bool QQmlJSImportVisitor::m_rootIsSingleton
    return self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor17m_rootIsSingleton',
    )

  @m_scopesById.GET
  def _getM_scopesById(self) -> QQmlJSScopesById:
    """
    Reads Qt's data member 'QQmlJSScopesById
    QQmlJSImportVisitor::m_scopesById' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJSScopesById
    #      QQmlJSImportVisitor::m_scopesById
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor12m_scopesById',
    )
    from . import QQmlJSScopesById
    return QQmlJSScopesById._cuteInside(address, self)

  @m_rootScopeImports.GET
  def _getM_rootScopeImports(self) -> QQmlJSImporter.ImportedTypes:
    """
    Reads Qt's data member 'QQmlJSImporter::ImportedTypes
    QQmlJSImportVisitor::m_rootScopeImports' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJSImporter::ImportedTypes
    #      QQmlJSImportVisitor::m_rootScopeImports
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor18m_rootScopeImports',
    )
    return QQmlJSImporter.ImportedTypes._cuteInside(address, self)

  @m_importLocations.GET
  def _getM_importLocations(self) -> QSet[QQmlJS.SourceLocation]:
    """
    Reads Qt's data member 'QSet<QQmlJS::SourceLocation>
    QQmlJSImportVisitor::m_importLocations' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQmlJS::SourceLocation>
    #      QQmlJSImportVisitor::m_importLocations
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor17m_importLocations',
    )
    return QSet[QQmlJS.SourceLocation]._cuteInside(address, self)

  @m_usedTypes.GET
  def _getM_usedTypes(self) -> QSet[str]:
    """
    Reads Qt's data member 'QSet<QString> QQmlJSImportVisitor::m_usedTypes'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSImportVisitor. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSet<QString> QQmlJSImportVisitor::m_usedTypes
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor11m_usedTypes',
    )
    return QSet[str]._cuteInside(address, self)

  @m_bindings.GET
  def _getM_bindings(self) -> QList[UnfinishedBinding]:
    """
    Reads Qt's data member 'QList<QQmlJSImportVisitor::UnfinishedBinding>
    QQmlJSImportVisitor::m_bindings' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QList<UnfinishedBinding>
    #      QQmlJSImportVisitor::m_bindings
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor10m_bindings',
    )
    return QList[QQmlJSImportVisitor.UnfinishedBinding]._cuteInside(address, self)

  @m_thisScriptBindingIsJavaScript.GET
  def _getM_thisScriptBindingIsJavaScript(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlJSImportVisitor::m_thisScriptBindingIsJavaScript'.
    """
    #  reads the data member bool
    #      QQmlJSImportVisitor::m_thisScriptBindingIsJavaScript
    return self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor31m_thisScriptBindingIsJavaScript',
    )

  @m_pendingMethodAnnotations.GET
  def _getM_pendingMethodAnnotations(self) -> QList[QQmlJSAnnotation]:
    """
    Reads Qt's data member 'QList<QQmlJSAnnotation>
    QQmlJSImportVisitor::m_pendingMethodAnnotations' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlJSAnnotation>
    #      QQmlJSImportVisitor::m_pendingMethodAnnotations
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor26m_pendingMethodAnnotations',
    )
    from . import QQmlJSAnnotation
    return QList[QQmlJSAnnotation]._cuteInside(address, self)

  @m_pendingPropertyTypes.GET
  def _getM_pendingPropertyTypes(self) -> QList[PendingPropertyType]:
    """
    Reads Qt's data member 'QList<QQmlJSImportVisitor::PendingPropertyType>
    QQmlJSImportVisitor::m_pendingPropertyTypes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QList<PendingPropertyType>
    #      QQmlJSImportVisitor::m_pendingPropertyTypes
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor22m_pendingPropertyTypes',
    )
    return QList[QQmlJSImportVisitor.PendingPropertyType]._cuteInside(address, self)

  @m_pendingMethodTypeAnnotations.GET
  def _getM_pendingMethodTypeAnnotations(
      self,
  ) -> QList[PendingMethodTypeAnnotations]:
    """
    Reads Qt's data member
    'QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>
    QQmlJSImportVisitor::m_pendingMethodTypeAnnotations' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QList<PendingMethodTypeAnnotations>
    #      QQmlJSImportVisitor::m_pendingMethodTypeAnnotations
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor30m_pendingMethodTypeAnnotations',
    )
    return QList[QQmlJSImportVisitor.PendingMethodTypeAnnotations]._cuteInside(address, self)

  @m_pendingPropertyObjectBindings.GET
  def _getM_pendingPropertyObjectBindings(
      self,
  ) -> QList[PendingPropertyObjectBinding]:
    """
    Reads Qt's data member
    'QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>
    QQmlJSImportVisitor::m_pendingPropertyObjectBindings' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QList<PendingPropertyObjectBinding>
    #      QQmlJSImportVisitor::m_pendingPropertyObjectBindings
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor31m_pendingPropertyObjectBindings',
    )
    return QList[QQmlJSImportVisitor.PendingPropertyObjectBinding]._cuteInside(address, self)

  @m_requiredProperties.GET
  def _getM_requiredProperties(self) -> QList[RequiredProperty]:
    """
    Reads Qt's data member 'QList<QQmlJSImportVisitor::RequiredProperty>
    QQmlJSImportVisitor::m_requiredProperties' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QList<RequiredProperty>
    #      QQmlJSImportVisitor::m_requiredProperties
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor20m_requiredProperties',
    )
    return QList[QQmlJSImportVisitor.RequiredProperty]._cuteInside(address, self)

  @m_signalHandlers.GET
  def _getM_signalHandlers(
      self,
  ) -> QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler]:
    """
    Reads Qt's data member 'QHash<QQmlJS::SourceLocation,
    QQmlJSMetaSignalHandler> QQmlJSImportVisitor::m_signalHandlers' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlJSImportVisitor. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<QQmlJS::SourceLocation,
    #      QQmlJSMetaSignalHandler> QQmlJSImportVisitor::m_signalHandlers
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor16m_signalHandlers',
    )
    from . import QQmlJSMetaSignalHandler
    return QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler]._cuteInside(address, self)

  @m_pendingSignalHandler.GET
  def _getM_pendingSignalHandler(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJSImportVisitor::m_pendingSignalHandler' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QQmlJSImportVisitor::m_pendingSignalHandler
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor22m_pendingSignalHandler',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_seenModuleQualifiers.GET
  def _getM_seenModuleQualifiers(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QQmlJSImportVisitor::m_seenModuleQualifiers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJSImportVisitor. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QQmlJSImportVisitor::m_seenModuleQualifiers
    address = self.uglySide.call(
        'ritual_get_19QQmlJSImportVisitor22m_seenModuleQualifiers',
    )
    return QStringList._cuteInside(address, self)

  def logger(self) -> Optional[QQmlJSLogger]:
    """
    Calls Qt's 'const QQmlJSLogger *QQmlJSImportVisitor::logger() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#logger

    Returns
    -------

    Optional[QQmlJSLogger]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQmlJSLogger *QQmlJSImportVisitor::logger() const
    address = self.uglySide.call('ritual_ZNK19QQmlJSImportVisitor6loggerEv')
    from . import QQmlJSLogger
    return QQmlJSLogger._cuteAt(address)

  def imports(self) -> QQmlJSImporter.ImportedTypes:
    """
    Calls Qt's 'QQmlJSImporter::ImportedTypes QQmlJSImportVisitor::imports()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#imports

    Returns
    -------

    QQmlJSImporter.ImportedTypes
      A new cute QQmlJSImporter::ImportedTypes around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlJSImporter::ImportedTypes QQmlJSImportVisitor::imports() const
    address = self.uglySide.call('ritual_ZNK19QQmlJSImportVisitor7importsEv')
    return QQmlJSImporter.ImportedTypes._cuteOwning(address)

  def addressableScopes(self) -> QQmlJSScopesById:
    """
    Calls Qt's 'QQmlJSScopesById QQmlJSImportVisitor::addressableScopes()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#addressableScopes

    Returns
    -------

    QQmlJSScopesById
      A new cute QQmlJSScopesById around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlJSScopesById QQmlJSImportVisitor::addressableScopes() const
    address = self.uglySide.call(
        'ritual_ZNK19QQmlJSImportVisitor17addressableScopesEv',
    )
    from . import QQmlJSScopesById
    return QQmlJSScopesById._cuteOwning(address)

  def signalHandlers(
      self,
  ) -> QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler]:
    """
    Calls Qt's 'QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>
    QQmlJSImportVisitor::signalHandlers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#signalHandlers

    Returns
    -------

    QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<QQmlJS::SourceLocation, QQmlJSMetaSignalHandler>
    #      QQmlJSImportVisitor::signalHandlers() const
    address = self.uglySide.call(
        'ritual_ZNK19QQmlJSImportVisitor14signalHandlersEv',
    )
    from . import QQmlJSMetaSignalHandler
    return QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler]._cuteOwning(address)

  def seenModuleQualifiers(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSImportVisitor::seenModuleQualifiers()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#seenModuleQualifiers

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSImportVisitor::seenModuleQualifiers() const
    address = self.uglySide.call(
        'ritual_ZNK19QQmlJSImportVisitor20seenModuleQualifiersEv',
    )
    return QStringList._cuteOwning(address)

  def rootScopeIsValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::rootScopeIsValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#rootScopeIsValid
    """
    #  bool QQmlJSImportVisitor::rootScopeIsValid() const
    return self.uglySide.call(
        'ritual_ZNK19QQmlJSImportVisitor16rootScopeIsValidEv',
    )

  @overload(str)
  def isImportPrefix(self, prefix: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::isImportPrefix(QString prefix)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#isImportPrefix

    Parameters
    ----------

    prefix : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSImportVisitor::isImportPrefix(QString prefix) const
    return self.uglySide.call(
        'ritual_ZNK19QQmlJSImportVisitor14isImportPrefixE7QString', prefix,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_implicitImportDirectory.SET
  def _setM_implicitImportDirectory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlJSImportVisitor::m_implicitImportDirectory'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_implicitImportDirectory', value, str)
    #  writes the data member QString
    #      QQmlJSImportVisitor::m_implicitImportDirectory
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor25m_implicitImportDirectory', value,
    )

  @m_qmldirFiles.SET
  def _setM_qmldirFiles(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJSImportVisitor::m_qmldirFiles'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_qmldirFiles', value, QStringList)
    #  writes the data member QStringList QQmlJSImportVisitor::m_qmldirFiles
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor13m_qmldirFiles',
        self._valueOf(value),
    )

  @m_importer.SET
  def _setM_importer(self, value: QQmlJSImporter) -> None:
    """
    Writes Qt's data member 'QQmlJSImporter *
    QQmlJSImportVisitor::m_importer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJSImporter, NoneType)):
      raise TypeException('m_importer', value, QQmlJSImporter, NoneType)
    #  writes the data member QQmlJSImporter *
    #      QQmlJSImportVisitor::m_importer
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor10m_importer',
        self._addressOf(value),
    )

  @m_logger.SET
  def _setM_logger(self, value: QQmlJSLogger) -> None:
    """
    Writes Qt's data member 'QQmlJSLogger * QQmlJSImportVisitor::m_logger'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlJSLogger
    if not isinstance(value, (QQmlJSLogger, NoneType)):
      raise TypeException('m_logger', value, QQmlJSLogger, NoneType)
    #  writes the data member QQmlJSLogger * QQmlJSImportVisitor::m_logger
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor8m_logger', self._addressOf(value),
    )

  @m_nextIsInlineComponent.SET
  def _setM_nextIsInlineComponent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJSImportVisitor::m_nextIsInlineComponent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_nextIsInlineComponent', value, bool)
    #  writes the data member bool
    #      QQmlJSImportVisitor::m_nextIsInlineComponent
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor23m_nextIsInlineComponent', value,
    )

  @m_rootIsSingleton.SET
  def _setM_rootIsSingleton(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSImportVisitor::m_rootIsSingleton'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rootIsSingleton', value, bool)
    #  writes the data member bool QQmlJSImportVisitor::m_rootIsSingleton
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor17m_rootIsSingleton', value,
    )

  @m_scopesById.SET
  def _setM_scopesById(self, value: QQmlJSScopesById) -> None:
    """
    Writes Qt's data member 'QQmlJSScopesById
    QQmlJSImportVisitor::m_scopesById'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSScopesById
    if not isinstance(value, QQmlJSScopesById):
      raise TypeException('m_scopesById', value, QQmlJSScopesById)
    #  writes the data member QQmlJSScopesById
    #      QQmlJSImportVisitor::m_scopesById
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor12m_scopesById',
        self._valueOf(value),
    )

  @m_rootScopeImports.SET
  def _setM_rootScopeImports(
      self,
      value: QQmlJSImporter.ImportedTypes,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJSImporter::ImportedTypes
    QQmlJSImportVisitor::m_rootScopeImports'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJSImporter.ImportedTypes):
      raise TypeException(
          'm_rootScopeImports', value, QQmlJSImporter.ImportedTypes)
    #  writes the data member QQmlJSImporter::ImportedTypes
    #      QQmlJSImportVisitor::m_rootScopeImports
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor18m_rootScopeImports',
        self._valueOf(value),
    )

  @m_importLocations.SET
  def _setM_importLocations(
      self,
      value: QSet[QQmlJS.SourceLocation],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QQmlJS::SourceLocation>
    QQmlJSImportVisitor::m_importLocations'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QQmlJS.SourceLocation](value)
    if not isinstance(value, QSet[QQmlJS.SourceLocation]):
      raise TypeException(
          'm_importLocations', value, QSet[QQmlJS.SourceLocation])
    #  writes the data member QSet<QQmlJS::SourceLocation>
    #      QQmlJSImportVisitor::m_importLocations
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor17m_importLocations',
        self._valueOf(value),
    )

  @m_usedTypes.SET
  def _setM_usedTypes(self, value: QSet[str]) -> None:
    """
    Writes Qt's data member 'QSet<QString> QQmlJSImportVisitor::m_usedTypes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[str](value)
    if not isinstance(value, QSet[str]):
      raise TypeException('m_usedTypes', value, QSet[str])
    #  writes the data member QSet<QString> QQmlJSImportVisitor::m_usedTypes
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor11m_usedTypes',
        self._valueOf(value),
    )

  @m_bindings.SET
  def _setM_bindings(self, value: QList[UnfinishedBinding]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSImportVisitor::UnfinishedBinding>
    QQmlJSImportVisitor::m_bindings'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSImportVisitor.UnfinishedBinding](value)
    if not isinstance(value, QList[QQmlJSImportVisitor.UnfinishedBinding]):
      raise TypeException(
          'm_bindings', value, QList[QQmlJSImportVisitor.UnfinishedBinding])
    #  writes the data member QList<UnfinishedBinding>
    #      QQmlJSImportVisitor::m_bindings
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor10m_bindings', self._valueOf(value),
    )

  @m_thisScriptBindingIsJavaScript.SET
  def _setM_thisScriptBindingIsJavaScript(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlJSImportVisitor::m_thisScriptBindingIsJavaScript'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_thisScriptBindingIsJavaScript', value, bool)
    #  writes the data member bool
    #      QQmlJSImportVisitor::m_thisScriptBindingIsJavaScript
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor31m_thisScriptBindingIsJavaScript',
        value,
    )

  @m_pendingMethodAnnotations.SET
  def _setM_pendingMethodAnnotations(
      self,
      value: QList[QQmlJSAnnotation],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSAnnotation>
    QQmlJSImportVisitor::m_pendingMethodAnnotations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlJSAnnotation
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSAnnotation](value)
    if not isinstance(value, QList[QQmlJSAnnotation]):
      raise TypeException(
          'm_pendingMethodAnnotations', value, QList[QQmlJSAnnotation])
    #  writes the data member QList<QQmlJSAnnotation>
    #      QQmlJSImportVisitor::m_pendingMethodAnnotations
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor26m_pendingMethodAnnotations',
        self._valueOf(value),
    )

  @m_pendingPropertyTypes.SET
  def _setM_pendingPropertyTypes(
      self,
      value: QList[PendingPropertyType],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSImportVisitor::PendingPropertyType>
    QQmlJSImportVisitor::m_pendingPropertyTypes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSImportVisitor.PendingPropertyType](value)
    if not isinstance(value, QList[QQmlJSImportVisitor.PendingPropertyType]):
      raise TypeException(
          'm_pendingPropertyTypes', value, QList[QQmlJSImportVisitor.PendingPropertyType])
    #  writes the data member QList<PendingPropertyType>
    #      QQmlJSImportVisitor::m_pendingPropertyTypes
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor22m_pendingPropertyTypes',
        self._valueOf(value),
    )

  @m_pendingMethodTypeAnnotations.SET
  def _setM_pendingMethodTypeAnnotations(
      self,
      value: QList[PendingMethodTypeAnnotations],
  ) -> None:
    """
    Writes Qt's data member
    'QList<QQmlJSImportVisitor::PendingMethodTypeAnnotations>
    QQmlJSImportVisitor::m_pendingMethodTypeAnnotations'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSImportVisitor.PendingMethodTypeAnnotations](value)
    if not isinstance(value, QList[QQmlJSImportVisitor.PendingMethodTypeAnnotations]):
      raise TypeException(
          'm_pendingMethodTypeAnnotations', value, QList[QQmlJSImportVisitor.PendingMethodTypeAnnotations])
    #  writes the data member QList<PendingMethodTypeAnnotations>
    #      QQmlJSImportVisitor::m_pendingMethodTypeAnnotations
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor30m_pendingMethodTypeAnnotations',
        self._valueOf(value),
    )

  @m_pendingPropertyObjectBindings.SET
  def _setM_pendingPropertyObjectBindings(
      self,
      value: QList[PendingPropertyObjectBinding],
  ) -> None:
    """
    Writes Qt's data member
    'QList<QQmlJSImportVisitor::PendingPropertyObjectBinding>
    QQmlJSImportVisitor::m_pendingPropertyObjectBindings'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSImportVisitor.PendingPropertyObjectBinding](value)
    if not isinstance(value, QList[QQmlJSImportVisitor.PendingPropertyObjectBinding]):
      raise TypeException(
          'm_pendingPropertyObjectBindings', value, QList[QQmlJSImportVisitor.PendingPropertyObjectBinding])
    #  writes the data member QList<PendingPropertyObjectBinding>
    #      QQmlJSImportVisitor::m_pendingPropertyObjectBindings
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor31m_pendingPropertyObjectBindings',
        self._valueOf(value),
    )

  @m_requiredProperties.SET
  def _setM_requiredProperties(self, value: QList[RequiredProperty]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSImportVisitor::RequiredProperty>
    QQmlJSImportVisitor::m_requiredProperties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSImportVisitor.RequiredProperty](value)
    if not isinstance(value, QList[QQmlJSImportVisitor.RequiredProperty]):
      raise TypeException(
          'm_requiredProperties', value, QList[QQmlJSImportVisitor.RequiredProperty])
    #  writes the data member QList<RequiredProperty>
    #      QQmlJSImportVisitor::m_requiredProperties
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor20m_requiredProperties',
        self._valueOf(value),
    )

  @m_signalHandlers.SET
  def _setM_signalHandlers(
      self,
      value: QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QQmlJS::SourceLocation,
    QQmlJSMetaSignalHandler> QQmlJSImportVisitor::m_signalHandlers'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlJSMetaSignalHandler
    if isinstance(value, (list, tuple)):
      value = QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler](value)
    if not isinstance(value, QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler]):
      raise TypeException(
          'm_signalHandlers', value, QHash[QQmlJS.SourceLocation, QQmlJSMetaSignalHandler])
    #  writes the data member QHash<QQmlJS::SourceLocation,
    #      QQmlJSMetaSignalHandler> QQmlJSImportVisitor::m_signalHandlers
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor16m_signalHandlers',
        self._valueOf(value),
    )

  @m_pendingSignalHandler.SET
  def _setM_pendingSignalHandler(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJSImportVisitor::m_pendingSignalHandler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'm_pendingSignalHandler', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QQmlJSImportVisitor::m_pendingSignalHandler
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor22m_pendingSignalHandler',
        self._valueOf(value),
    )

  @m_seenModuleQualifiers.SET
  def _setM_seenModuleQualifiers(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQmlJSImportVisitor::m_seenModuleQualifiers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_seenModuleQualifiers', value, QStringList)
    #  writes the data member QStringList
    #      QQmlJSImportVisitor::m_seenModuleQualifiers
    self.uglySide.call(
        'ritual_set_19QQmlJSImportVisitor22m_seenModuleQualifiers',
        self._valueOf(value),
    )

  def setAllBindings(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::setAllBindings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#setAllBindings
    """
    #  void QQmlJSImportVisitor::setAllBindings()
    self.uglySide.call('ritual_ZN19QQmlJSImportVisitor14setAllBindingsEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlJSImporter, QQmlJSLogger, str)
  @overload(QQmlJSImporter, NoneType, str)
  @overload(NoneType, QQmlJSLogger, str)
  @overload(NoneType, NoneType, str)
  @overload(QQmlJSImporter, QQmlJSLogger, str, QStringList)
  @overload(QQmlJSImporter, NoneType, str, QStringList)
  @overload(NoneType, QQmlJSLogger, str, QStringList)
  @overload(NoneType, NoneType, str, QStringList)
  def __init__(
      self,
      importer: Optional[QQmlJSImporter],
      logger: Optional[QQmlJSLogger],
      implicitImportDirectory: str,
      qmldirFiles: Optional[QStringList] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJSImportVisitor::QQmlJSImportVisitor(QQmlJSImporter *importer,
    QQmlJSLogger *logger, const QString &implicitImportDirectory, const
    QStringList &qmldirFiles)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#QQmlJSImportVisitor

    Parameters
    ----------

    importer : Optional[QQmlJSImporter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    logger : Optional[QQmlJSLogger]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    implicitImportDirectory : str
      Passed on as it is: a QString is made of it for the call.

    qmldirFiles : Optional[QStringList]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit. May be left out, as in Qt: a new
      'QStringList()' is then passed on.
    """
    #  QQmlJSImportVisitor::QQmlJSImportVisitor(QQmlJSImporter *importer,
    #      QQmlJSLogger *logger, const QString &implicitImportDirectory,
    #      const QStringList &qmldirFiles)
    if qmldirFiles is None:
      qmldirFiles = QStringList()
    self._noteCreation(QQmlJSImportVisitor, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN19QQmlJSImportVisitorC1EP14QQmlJSImporterP12QQmlJSLoggerR'
        'K7QStringRK5QListIS4_E',
        self._addressOf(importer), self._addressOf(logger),
        implicitImportDirectory, self._valueOf(qmldirFiles),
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

  def knownUnresolvedTypes(self) -> Optional[int]:
    """
    Calls Qt's 'QDuplicateTracker<QQmlJSScope::ConstPtr>
    *QQmlJSImportVisitor::knownUnresolvedTypes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#knownUnresolvedTypes

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QDuplicateTracker<QQmlJSScope::ConstPtr>
      *', as a number; None when Qt gave back no address.
    """
    #  QDuplicateTracker<QQmlJSScope::ConstPtr>
    #      *QQmlJSImportVisitor::knownUnresolvedTypes()
    return self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor20knownUnresolvedTypesEv',
    )

  def importer(self) -> Optional[QQmlJSImporter]:
    """
    Calls Qt's 'QQmlJSImporter *QQmlJSImportVisitor::importer()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#importer

    Returns
    -------

    Optional[QQmlJSImporter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlJSImporter *QQmlJSImportVisitor::importer()
    address = self.uglySide.call('ritual_ZN19QQmlJSImportVisitor8importerEv')
    return QQmlJSImporter._cuteAt(address)

  @overload(WAIT['QQmlJS.AST.ExpressionStatement'])
  @overload(NoneType)
  def visit(self, ast: Optional[QQmlJS.AST.ExpressionStatement]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::ExpressionStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExpressionStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::ExpressionStatement *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST19ExpressionStat'
        'ementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST19Expressi'
          'onStatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiProgram'])
  def visit(self, a0: Optional[QQmlJS.AST.UiProgram]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiProgram *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiProgram]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiProgram *a0)
    ritual = 'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST9UiProgramE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST9UiProgram'
          'E')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'])
  def visit(self, a0: Optional[QQmlJS.AST.UiObjectDefinition]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::UiObjectDefinition *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiObjectDefinition *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST18UiObjectDefini'
        'tionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST18UiObject'
          'DefinitionE')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiInlineComponent'])
  def visit(self, a0: Optional[QQmlJS.AST.UiInlineComponent]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::UiInlineComponent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiInlineComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiInlineComponent *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST17UiInlineCompon'
        'entE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST17UiInline'
          'ComponentE')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiPublicMember'])
  def visit(self, a0: Optional[QQmlJS.AST.UiPublicMember]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiPublicMember
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiPublicMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiPublicMember *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST14UiPublicMember'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST14UiPublic'
          'MemberE')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiRequired'])
  def visit(self, required: Optional[QQmlJS.AST.UiRequired]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiRequired
    *required)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    required : Optional[QQmlJS.AST.UiRequired]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiRequired *required)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST10UiRequiredE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST10UiRequir'
          'edE')
    return self.uglySide.call(ritual, self._addressOf(required))

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  def visit(self, a0: Optional[QQmlJS.AST.UiScriptBinding]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiScriptBinding
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiScriptBinding *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST15UiScriptBindin'
        'gE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST15UiScript'
          'BindingE')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiArrayBinding'])
  def visit(self, a0: Optional[QQmlJS.AST.UiArrayBinding]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiArrayBinding
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiArrayBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiArrayBinding *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST14UiArrayBinding'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST14UiArrayB'
          'indingE')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiEnumDeclaration'])
  def visit(self, uied: Optional[QQmlJS.AST.UiEnumDeclaration]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::UiEnumDeclaration *uied)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    uied : Optional[QQmlJS.AST.UiEnumDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiEnumDeclaration *uied)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST17UiEnumDeclarat'
        'ionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST17UiEnumDe'
          'clarationE')
    return self.uglySide.call(ritual, self._addressOf(uied))

  @overload(WAIT['QQmlJS.AST.FunctionExpression'])
  def visit(self, fexpr: Optional[QQmlJS.AST.FunctionExpression]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::FunctionExpression *fexpr)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    fexpr : Optional[QQmlJS.AST.FunctionExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::FunctionExpression
    #      *fexpr)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST18FunctionExpres'
        'sionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST18Function'
          'ExpressionE')
    return self.uglySide.call(ritual, self._addressOf(fexpr))

  @overload(WAIT['QQmlJS.AST.UiSourceElement'])
  def visit(self, a0: Optional[QQmlJS.AST.UiSourceElement]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiSourceElement
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiSourceElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiSourceElement *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST15UiSourceElemen'
        'tE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST15UiSource'
          'ElementE')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.FunctionDeclaration'])
  def visit(self, fdecl: Optional[QQmlJS.AST.FunctionDeclaration]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::FunctionDeclaration *fdecl)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    fdecl : Optional[QQmlJS.AST.FunctionDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::FunctionDeclaration
    #      *fdecl)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST19FunctionDeclar'
        'ationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST19Function'
          'DeclarationE')
    return self.uglySide.call(ritual, self._addressOf(fdecl))

  @overload(WAIT['QQmlJS.AST.ClassExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.ClassExpression]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::ClassExpression
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ClassExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::ClassExpression *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST15ClassExpressio'
        'nE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST15ClassExp'
          'ressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiImport'])
  def visit(self, import_: Optional[QQmlJS.AST.UiImport]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiImport
    *import)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    import_ : Optional[QQmlJS.AST.UiImport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiImport *import)
    ritual = 'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST8UiImportE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST8UiImportE')
    return self.uglySide.call(ritual, self._addressOf(import_))

  @overload(WAIT['QQmlJS.AST.UiPragma'])
  def visit(self, pragma: Optional[QQmlJS.AST.UiPragma]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiPragma
    *pragma)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    pragma : Optional[QQmlJS.AST.UiPragma]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiPragma *pragma)
    ritual = 'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST8UiPragmaE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST8UiPragmaE')
    return self.uglySide.call(ritual, self._addressOf(pragma))

  @overload(WAIT['QQmlJS.AST.ClassDeclaration'])
  def visit(self, ast: Optional[QQmlJS.AST.ClassDeclaration]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::ClassDeclaration
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ClassDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::ClassDeclaration *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST16ClassDeclarati'
        'onE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST16ClassDec'
          'larationE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ForStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.ForStatement]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::ForStatement
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ForStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::ForStatement *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST12ForStatementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST12ForState'
          'mentE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ForEachStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.ForEachStatement]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::ForEachStatement
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ForEachStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::ForEachStatement *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST16ForEachStateme'
        'ntE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST16ForEachS'
          'tatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Block'])
  def visit(self, ast: Optional[QQmlJS.AST.Block]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::Block *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Block]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::Block *ast)
    ritual = 'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST5BlockE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST5BlockE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.CaseBlock'])
  def visit(self, ast: Optional[QQmlJS.AST.CaseBlock]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::CaseBlock
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CaseBlock]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::CaseBlock *ast)
    ritual = 'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST9CaseBlockE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST9CaseBlock'
          'E')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Catch'])
  def visit(self, ast: Optional[QQmlJS.AST.Catch]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::Catch *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Catch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::Catch *ast)
    ritual = 'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST5CatchE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST5CatchE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.WithStatement'])
  def visit(self, withStatement: Optional[QQmlJS.AST.WithStatement]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::WithStatement
    *withStatement)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    withStatement : Optional[QQmlJS.AST.WithStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::WithStatement
    #      *withStatement)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST13WithStatementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST13WithStat'
          'ementE')
    return self.uglySide.call(ritual, self._addressOf(withStatement))

  @overload(WAIT['QQmlJS.AST.FormalParameterList'])
  def visit(self, fpl: Optional[QQmlJS.AST.FormalParameterList]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::FormalParameterList *fpl)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    fpl : Optional[QQmlJS.AST.FormalParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::FormalParameterList *fpl)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST19FormalParamete'
        'rListE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST19FormalPa'
          'rameterListE')
    return self.uglySide.call(ritual, self._addressOf(fpl))

  @overload(WAIT['QQmlJS.AST.UiObjectBinding'])
  def visit(self, uiob: Optional[QQmlJS.AST.UiObjectBinding]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiObjectBinding
    *uiob)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    uiob : Optional[QQmlJS.AST.UiObjectBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::UiObjectBinding *uiob)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST15UiObjectBindin'
        'gE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST15UiObject'
          'BindingE')
    return self.uglySide.call(ritual, self._addressOf(uiob))

  @overload(WAIT['QQmlJS.AST.ExportDeclaration'])
  def visit(self, exp: Optional[QQmlJS.AST.ExportDeclaration]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::ExportDeclaration *exp)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    exp : Optional[QQmlJS.AST.ExportDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::ExportDeclaration *exp)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST17ExportDeclarat'
        'ionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST17ExportDe'
          'clarationE')
    return self.uglySide.call(ritual, self._addressOf(exp))

  @overload(WAIT['QQmlJS.AST.ESModule'])
  def visit(self, module: Optional[QQmlJS.AST.ESModule]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::ESModule
    *module)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    module : Optional[QQmlJS.AST.ESModule]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::ESModule *module)
    ritual = 'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST8ESModuleE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST8ESModuleE')
    return self.uglySide.call(ritual, self._addressOf(module))

  @overload(WAIT['QQmlJS.AST.Program'])
  def visit(self, program: Optional[QQmlJS.AST.Program]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::Program
    *program)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    program : Optional[QQmlJS.AST.Program]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::Program *program)
    ritual = 'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST7ProgramE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST7ProgramE')
    return self.uglySide.call(ritual, self._addressOf(program))

  @overload(WAIT['QQmlJS.AST.IdentifierExpression'])
  def visit(self, idexp: Optional[QQmlJS.AST.IdentifierExpression]) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::visit(QQmlJS::AST::IdentifierExpression *idexp)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    idexp : Optional[QQmlJS.AST.IdentifierExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::IdentifierExpression
    #      *idexp)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST20IdentifierExpr'
        'essionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST20Identifi'
          'erExpressionE')
    return self.uglySide.call(ritual, self._addressOf(idexp))

  @overload(WAIT['QQmlJS.AST.PatternElement'])
  def visit(self, a0: Optional[QQmlJS.AST.PatternElement]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::PatternElement
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::PatternElement *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST14PatternElement'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST14PatternE'
          'lementE')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.IfStatement'])
  def visit(self, a0: Optional[QQmlJS.AST.IfStatement]) -> bool:
    """
    Calls Qt's 'bool QQmlJSImportVisitor::visit(QQmlJS::AST::IfStatement
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#visit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.IfStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJSImportVisitor::visit(QQmlJS::AST::IfStatement *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST11IfStatementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor5visitEPN6QQmlJS3AST11IfStatem'
          'entE')
    return self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.ExpressionStatement'])
  @overload(NoneType)
  def endVisit(self, ast: Optional[QQmlJS.AST.ExpressionStatement]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::ExpressionStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExpressionStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ExpressionStatement
    #      *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST19ExpressionS'
        'tatementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST19Expre'
          'ssionStatementE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiProgram'])
  def endVisit(self, a0: Optional[QQmlJS.AST.UiProgram]) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiProgram
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiProgram]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiProgram *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST9UiProgramE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST9UiProg'
          'ramE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'])
  def endVisit(self, a0: Optional[QQmlJS.AST.UiObjectDefinition]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiObjectDefinition *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiObjectDefinition
    #      *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST18UiObjectDef'
        'initionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST18UiObj'
          'ectDefinitionE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiInlineComponent'])
  def endVisit(self, a0: Optional[QQmlJS.AST.UiInlineComponent]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiInlineComponent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiInlineComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiInlineComponent *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST17UiInlineCom'
        'ponentE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST17UiInl'
          'ineComponentE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiPublicMember'])
  def endVisit(self, a0: Optional[QQmlJS.AST.UiPublicMember]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiPublicMember *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiPublicMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiPublicMember *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST14UiPublicMem'
        'berE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST14UiPub'
          'licMemberE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  def endVisit(self, a0: Optional[QQmlJS.AST.UiScriptBinding]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiScriptBinding *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiScriptBinding *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST15UiScriptBin'
        'dingE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST15UiScr'
          'iptBindingE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.UiArrayBinding'])
  def endVisit(self, a0: Optional[QQmlJS.AST.UiArrayBinding]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiArrayBinding *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.UiArrayBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiArrayBinding *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST14UiArrayBind'
        'ingE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST14UiArr'
          'ayBindingE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.FunctionExpression'])
  def endVisit(self, a0: Optional[QQmlJS.AST.FunctionExpression]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::FunctionExpression *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FunctionExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::FunctionExpression
    #      *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST18FunctionExp'
        'ressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST18Funct'
          'ionExpressionE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.FunctionDeclaration'])
  def endVisit(self, a0: Optional[QQmlJS.AST.FunctionDeclaration]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::FunctionDeclaration *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FunctionDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::FunctionDeclaration
    #      *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST19FunctionDec'
        'larationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST19Funct'
          'ionDeclarationE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.ClassExpression'])
  def endVisit(self, a0: Optional[QQmlJS.AST.ClassExpression]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::ClassExpression *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.ClassExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ClassExpression *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST15ClassExpres'
        'sionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST15Class'
          'ExpressionE')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(WAIT['QQmlJS.AST.ClassDeclaration'])
  def endVisit(self, ast: Optional[QQmlJS.AST.ClassDeclaration]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::ClassDeclaration *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ClassDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ClassDeclaration *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST16ClassDeclar'
        'ationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST16Class'
          'DeclarationE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ForStatement'])
  def endVisit(self, ast: Optional[QQmlJS.AST.ForStatement]) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ForStatement
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ForStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ForStatement *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST12ForStatemen'
        'tE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST12ForSt'
          'atementE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ForEachStatement'])
  def endVisit(self, ast: Optional[QQmlJS.AST.ForEachStatement]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::ForEachStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ForEachStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ForEachStatement *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST16ForEachStat'
        'ementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST16ForEa'
          'chStatementE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Block'])
  def endVisit(self, ast: Optional[QQmlJS.AST.Block]) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::endVisit(QQmlJS::AST::Block *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Block]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::Block *ast)
    ritual = 'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST5BlockE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST5BlockE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.CaseBlock'])
  def endVisit(self, ast: Optional[QQmlJS.AST.CaseBlock]) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::endVisit(QQmlJS::AST::CaseBlock
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CaseBlock]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::CaseBlock *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST9CaseBlockE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST9CaseBl'
          'ockE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Catch'])
  def endVisit(self, ast: Optional[QQmlJS.AST.Catch]) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::endVisit(QQmlJS::AST::Catch *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Catch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::Catch *ast)
    ritual = 'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST5CatchE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST5CatchE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.WithStatement'])
  def endVisit(self, ast: Optional[QQmlJS.AST.WithStatement]) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::endVisit(QQmlJS::AST::WithStatement
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.WithStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::WithStatement *ast)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST13WithStateme'
        'ntE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST13WithS'
          'tatementE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiObjectBinding'])
  def endVisit(self, uiob: Optional[QQmlJS.AST.UiObjectBinding]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiObjectBinding *uiob)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    uiob : Optional[QQmlJS.AST.UiObjectBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::UiObjectBinding *uiob)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST15UiObjectBin'
        'dingE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST15UiObj'
          'ectBindingE')
    self.uglySide.call(ritual, self._addressOf(uiob))

  @overload(WAIT['QQmlJS.AST.ExportDeclaration'])
  def endVisit(self, exp: Optional[QQmlJS.AST.ExportDeclaration]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::ExportDeclaration *exp)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    exp : Optional[QQmlJS.AST.ExportDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ExportDeclaration
    #      *exp)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST17ExportDecla'
        'rationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST17Expor'
          'tDeclarationE')
    self.uglySide.call(ritual, self._addressOf(exp))

  @overload(WAIT['QQmlJS.AST.ESModule'])
  def endVisit(self, module: Optional[QQmlJS.AST.ESModule]) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ESModule
    *module)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    module : Optional[QQmlJS.AST.ESModule]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::ESModule *module)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST8ESModuleE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST8ESModu'
          'leE')
    self.uglySide.call(ritual, self._addressOf(module))

  @overload(WAIT['QQmlJS.AST.Program'])
  def endVisit(self, program: Optional[QQmlJS.AST.Program]) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::endVisit(QQmlJS::AST::Program
    *program)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    program : Optional[QQmlJS.AST.Program]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::Program *program)
    ritual = 'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST7ProgramE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST7Progra'
          'mE')
    self.uglySide.call(ritual, self._addressOf(program))

  @overload(WAIT['QQmlJS.AST.FieldMemberExpression'])
  def endVisit(self, a0: Optional[QQmlJS.AST.FieldMemberExpression]) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::endVisit(QQmlJS::AST::FieldMemberExpression *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimportvisitor.html#endVisit

    Parameters
    ----------

    a0 : Optional[QQmlJS.AST.FieldMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::endVisit(QQmlJS::AST::FieldMemberExpression
    #      *a0)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST21FieldMember'
        'ExpressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor8endVisitEPN6QQmlJS3AST21Field'
          'MemberExpressionE')
    self.uglySide.call(ritual, self._addressOf(a0))

  def throwRecursionDepthError(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::throwRecursionDepthError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#throwRecursionDepthError
    """
    #  void QQmlJSImportVisitor::throwRecursionDepthError()
    ritual = 'ritual_ZN19QQmlJSImportVisitor24throwRecursionDepthErrorEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor24throwRecursionDepthErrorEv')
    self.uglySide.call(ritual)

  @overload(WAIT['QQmlJS.AST.UiQualifiedId'])
  @overload(NoneType)
  def createAttachedAndGroupedScopes(
      self,
      propertyName: Optional[QQmlJS.AST.UiQualifiedId],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::createAttachedAndGroupedScopes(QQmlJS::AST::
    UiQualifiedId *propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html

    Parameters
    ----------

    propertyName : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::createAttachedAndGroupedScopes(QQmlJS::AST::
    #      UiQualifiedId *propertyName)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor30createAttachedAndGroupedScopesEPN6'
        'QQmlJS3AST13UiQualifiedIdE',
        self._addressOf(propertyName),
    )

  @overload(WAIT['QQmlJS.AST.UiQualifiedId'])
  @overload(NoneType)
  def openAttachedAndGroupedScopes(
      self,
      propertyName: Optional[QQmlJS.AST.UiQualifiedId],
  ) -> int:
    """
    Calls Qt's 'int
    QQmlJSImportVisitor::openAttachedAndGroupedScopes(QQmlJS::AST::
    UiQualifiedId *propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html

    Parameters
    ----------

    propertyName : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQmlJSImportVisitor::openAttachedAndGroupedScopes(QQmlJS::AST::
    #      UiQualifiedId *propertyName)
    return self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor28openAttachedAndGroupedScopesEPN6QQ'
        'mlJS3AST13UiQualifiedIdE',
        self._addressOf(propertyName),
    )

  @overload(str)
  def forgetFunctionExpression(self, name: str) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::forgetFunctionExpression(const
    QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#forgetFunctionExpression

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSImportVisitor::forgetFunctionExpression(const QString
    #      &name)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor24forgetFunctionExpressionERK7QStrin'
        'g',
        name,
    )

  def populateRuntimeFunctionIndicesForDocument(self) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::populateRuntimeFunctionIndicesForDocument() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html
    """
    #  void QQmlJSImportVisitor::populateRuntimeFunctionIndicesForDocument()
    #      const
    self.uglySide.call(
        'ritual_ZNK19QQmlJSImportVisitor41populateRuntimeFunctionIndicesFor'
        'DocumentEv',
    )

  @overload(QQmlSA.ScopeType, str, WAIT['QQmlJS.SourceLocation'])
  def enterEnvironment(
      self,
      type: QQmlSA.ScopeType,
      name: str,
      location: QQmlJS.SourceLocation,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::enterEnvironment(QQmlJSScope::ScopeType type, const
    QString &name, const QQmlJS::SourceLocation &location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#enterEnvironment

    Parameters
    ----------

    type : QQmlSA.ScopeType
      Passed on as its number.

    name : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSImportVisitor::enterEnvironment(QQmlJSScope::ScopeType
    #      type, const QString &name, const QQmlJS::SourceLocation &location)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor16enterEnvironmentEN6QQmlSA9ScopeTyp'
        'eERK7QStringRKN6QQmlJS14SourceLocationE',
        type.value, name, self._valueOf(location),
    )

  @overload(QQmlSA.ScopeType, str, WAIT['QQmlJS.SourceLocation'])
  def enterEnvironmentNonUnique(
      self,
      type: QQmlSA.ScopeType,
      name: str,
      location: QQmlJS.SourceLocation,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSImportVisitor::enterEnvironmentNonUnique(QQmlJSScope::ScopeType
    type, const QString &name, const QQmlJS::SourceLocation &location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#enterEnvironmentNonUnique

    Parameters
    ----------

    type : QQmlSA.ScopeType
      Passed on as its number.

    name : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  bool QQmlJSImportVisitor::enterEnvironmentNonUnique(QQmlJSScope::
    #      ScopeType type, const QString &name, const QQmlJS::SourceLocation
    #      &location)
    return self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor25enterEnvironmentNonUniqueEN6QQmlSA'
        '9ScopeTypeERK7QStringRKN6QQmlJS14SourceLocationE',
        type.value, name, self._valueOf(location),
    )

  def leaveEnvironment(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::leaveEnvironment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#leaveEnvironment
    """
    #  void QQmlJSImportVisitor::leaveEnvironment()
    ritual = 'ritual_ZN19QQmlJSImportVisitor16leaveEnvironmentEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQmlJSImportVisitor16leaveEnvironmentEv'
    self.uglySide.call(ritual)

  @overload(str, WAIT['QQmlJS.SourceLocation'])
  @overload(str, WAIT['QQmlJS.SourceLocation'], QQmlJSFixSuggestion)
  @overload(str, WAIT['QQmlJS.SourceLocation'], NoneType)
  def warnMissingPropertyForBinding(
      self,
      property: str,
      location: QQmlJS.SourceLocation,
      fixSuggestion: Optional[QQmlJSFixSuggestion] = None,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::warnMissingPropertyForBinding(const
    QString &property, const QQmlJS::SourceLocation &location, const
    std::optional<QQmlJSFixSuggestion> &fixSuggestion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html

    Parameters
    ----------

    property : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    fixSuggestion : Optional[QQmlJSFixSuggestion]
      Passed on as a value: Qt reads the C++ QQmlJSFixSuggestion, which stays
      Python's own. None is passed on as no value. May be left out, as in Qt:
      it is then None.
    """
    #  void QQmlJSImportVisitor::warnMissingPropertyForBinding(const QString
    #      &property, const QQmlJS::SourceLocation &location, const
    #      std::optional<QQmlJSFixSuggestion> &fixSuggestion)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor29warnMissingPropertyForBindingERK7Q'
        'StringRKN6QQmlJS14SourceLocationERKSt8optionalI19QQmlJSFixSuggesti'
        'onE',
        property, self._valueOf(location), None if fixSuggestion is None else
        self._valueOf(fixSuggestion),
    )

  @overload(WAIT['QQmlJS.AST.UiAnnotationList'])
  @overload(NoneType)
  def parseAnnotations(
      self,
      list: Optional[QQmlJS.AST.UiAnnotationList],
  ) -> QList[QQmlJSAnnotation]:
    """
    Calls Qt's 'QList<QQmlJSAnnotation>
    QQmlJSImportVisitor::parseAnnotations(QQmlJS::AST::UiAnnotationList
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#parseAnnotations

    Parameters
    ----------

    list : Optional[QQmlJS.AST.UiAnnotationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QQmlJSAnnotation]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSAnnotation>
    #      QQmlJSImportVisitor::parseAnnotations(QQmlJS::AST::
    #      UiAnnotationList *list)
    address = self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor16parseAnnotationsEPN6QQmlJS3AST16Ui'
        'AnnotationListE',
        self._addressOf(list),
    )
    from . import QQmlJSAnnotation
    return QList[QQmlJSAnnotation]._cuteOwning(address)

  def addDefaultProperties(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::addDefaultProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#addDefaultProperties
    """
    #  void QQmlJSImportVisitor::addDefaultProperties()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor20addDefaultPropertiesEv',
    )

  def processDefaultProperties(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::processDefaultProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#processDefaultProperties
    """
    #  void QQmlJSImportVisitor::processDefaultProperties()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor24processDefaultPropertiesEv',
    )

  def processPropertyBindings(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::processPropertyBindings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#processPropertyBindings
    """
    #  void QQmlJSImportVisitor::processPropertyBindings()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor23processPropertyBindingsEv',
    )

  def checkRequiredProperties(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::checkRequiredProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#checkRequiredProperties
    """
    #  void QQmlJSImportVisitor::checkRequiredProperties()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor23checkRequiredPropertiesEv',
    )

  def processPropertyTypes(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::processPropertyTypes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#processPropertyTypes
    """
    #  void QQmlJSImportVisitor::processPropertyTypes()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor20processPropertyTypesEv',
    )

  def processMethodTypes(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::processMethodTypes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#processMethodTypes
    """
    #  void QQmlJSImportVisitor::processMethodTypes()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor18processMethodTypesEv',
    )

  def processPropertyBindingObjects(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::processPropertyBindingObjects()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html
    """
    #  void QQmlJSImportVisitor::processPropertyBindingObjects()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor29processPropertyBindingObjectsEv',
    )

  def flushPendingSignalParameters(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::flushPendingSignalParameters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html
    """
    #  void QQmlJSImportVisitor::flushPendingSignalParameters()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor28flushPendingSignalParametersEv',
    )

  @overload(str, WAIT['QQmlJS.AST.Statement'])
  @overload(str, NoneType)
  @overload(
      str, WAIT['QQmlJS.AST.Statement'], WAIT['QQmlJS.AST.UiPublicMember'],
  )
  @overload(str, WAIT['QQmlJS.AST.Statement'], NoneType)
  @overload(str, NoneType, WAIT['QQmlJS.AST.UiPublicMember'])
  @overload(str, NoneType, NoneType)
  def parseBindingExpression(
      self,
      name: str,
      statement: Optional[QQmlJS.AST.Statement],
      associatedPropertyDefinition: Optional[QQmlJS.AST.UiPublicMember] = (
          None),
  ) -> BindingExpressionParseResult:
    """
    Calls Qt's 'BindingExpressionParseResult
    QQmlJSImportVisitor::parseBindingExpression(const QString &name, const
    QQmlJS::AST::Statement *statement, const QQmlJS::AST::UiPublicMember
    *associatedPropertyDefinition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#parseBindingExpression

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    statement : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    associatedPropertyDefinition : Optional[QQmlJS.AST.UiPublicMember]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    BindingExpressionParseResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'BindingExpressionParseResult(number)' gives.
    """
    #  BindingExpressionParseResult
    #      QQmlJSImportVisitor::parseBindingExpression(const QString &name,
    #      const QQmlJS::AST::Statement *statement, const
    #      QQmlJS::AST::UiPublicMember *associatedPropertyDefinition)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor22parseBindingExpressionERK7QStringP'
        'KN6QQmlJS3AST9StatementEPKNS4_14UiPublicMemberE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor22parseBindingExpressionERK7QS'
          'tringPKN6QQmlJS3AST9StatementEPKNS4_14UiPublicMemberE')
    return QQmlJSImportVisitor.BindingExpressionParseResult(
        self.uglySide.call(
            'ritual_ZN19QQmlJSImportVisitor22parseBindingExpressionERK7QStr'
            'ingPKN6QQmlJS3AST9StatementEPKNS4_14UiPublicMemberE',
            name, self._addressOf(statement),
            self._addressOf(associatedPropertyDefinition),
        ))

  def importBaseModules(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::importBaseModules()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#importBaseModules
    """
    #  void QQmlJSImportVisitor::importBaseModules()
    self.uglySide.call('ritual_ZN19QQmlJSImportVisitor17importBaseModulesEv')

  def resolveAliases(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::resolveAliases()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#resolveAliases
    """
    #  void QQmlJSImportVisitor::resolveAliases()
    self.uglySide.call('ritual_ZN19QQmlJSImportVisitor14resolveAliasesEv')

  def populatePropertyAliases(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::populatePropertyAliases()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#populatePropertyAliases
    """
    #  void QQmlJSImportVisitor::populatePropertyAliases()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor23populatePropertyAliasesEv',
    )

  def resolveGroupProperties(self) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::resolveGroupProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#resolveGroupProperties
    """
    #  void QQmlJSImportVisitor::resolveGroupProperties()
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor22resolveGroupPropertiesEv',
    )

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  @overload(NoneType)
  def handleIdDeclaration(
      self,
      scriptBinding: Optional[QQmlJS.AST.UiScriptBinding],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::handleIdDeclaration(QQmlJS::AST::UiScriptBinding
    *scriptBinding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#handleIdDeclaration

    Parameters
    ----------

    scriptBinding : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::handleIdDeclaration(QQmlJS::AST::
    #      UiScriptBinding *scriptBinding)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor19handleIdDeclarationEPN6QQmlJS3AST1'
        '5UiScriptBindingE',
        self._addressOf(scriptBinding),
    )

  @overload(QQmlJSMetaPropertyBinding, WAIT['QQmlJS.AST.UiPublicMember'])
  @overload(QQmlJSMetaPropertyBinding, NoneType)
  def handleLiteralBinding(
      self,
      binding: QQmlJSMetaPropertyBinding,
      associatedPropertyDefinition: Optional[QQmlJS.AST.UiPublicMember],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::handleLiteralBinding(const
    QQmlJSMetaPropertyBinding &a0, const QQmlJS::AST::UiPublicMember *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#handleLiteralBinding

    Parameters
    ----------

    binding : QQmlJSMetaPropertyBinding
      Passed on as a value: Qt reads the C++ QQmlJSMetaPropertyBinding, which
      stays Python's own.

    associatedPropertyDefinition : Optional[QQmlJS.AST.UiPublicMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::handleLiteralBinding(const
    #      QQmlJSMetaPropertyBinding &a0, const QQmlJS::AST::UiPublicMember
    #      *a1)
    ritual = (
        'ritual_ZN19QQmlJSImportVisitor20handleLiteralBindingERK25QQmlJSMet'
        'aPropertyBindingPKN6QQmlJS3AST14UiPublicMemberE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlJSImportVisitor20handleLiteralBindingERK25QQm'
          'lJSMetaPropertyBindingPKN6QQmlJS3AST14UiPublicMemberE')
    self.uglySide.call(
        ritual,
        self._valueOf(binding),
        self._addressOf(associatedPropertyDefinition),
    )

  @overload(WAIT['QQmlJS.AST.FunctionExpression'])
  @overload(NoneType)
  def visitFunctionExpressionHelper(
      self,
      fexpr: Optional[QQmlJS.AST.FunctionExpression],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::visitFunctionExpressionHelper(QQmlJS::AST::
    FunctionExpression *fexpr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html

    Parameters
    ----------

    fexpr : Optional[QQmlJS.AST.FunctionExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImportVisitor::visitFunctionExpressionHelper(QQmlJS::AST::
    #      FunctionExpression *fexpr)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor29visitFunctionExpressionHelperEPN6Q'
        'QmlJS3AST18FunctionExpressionE',
        self._addressOf(fexpr),
    )

  @overload(
      str, QList[WAIT['QQmlJS.DiagnosticMessage']],
      WAIT['QQmlJS.SourceLocation'],
  )
  def processImportWarnings(
      self,
      what: str,
      warnings: QList[QQmlJS.DiagnosticMessage],
      srcLocation: QQmlJS.SourceLocation,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::processImportWarnings(const QString
    &what, const QList<QQmlJS::DiagnosticMessage> &warnings, const
    QQmlJS::SourceLocation &srcLocation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#processImportWarnings

    Parameters
    ----------

    what : str
      Passed on as it is: a QString is made of it for the call.

    warnings : QList[QQmlJS.DiagnosticMessage]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    srcLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSImportVisitor::processImportWarnings(const QString &what,
    #      const QList<QQmlJS::DiagnosticMessage> &warnings, const
    #      QQmlJS::SourceLocation &srcLocation)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor21processImportWarningsERK7QStringRK'
        '5QListIN6QQmlJS17DiagnosticMessageEERKNS4_14SourceLocationE',
        what, self._valueOf(warnings), self._valueOf(srcLocation),
    )

  @overload(str, WAIT['QQmlJS.SourceLocation'], bool)
  def addImportWithLocation(
      self,
      name: str,
      loc: QQmlJS.SourceLocation,
      hadWarnings: bool,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImportVisitor::addImportWithLocation(const QString
    &name, const QQmlJS::SourceLocation &loc, bool hadWarnings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#addImportWithLocation

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    loc : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    hadWarnings : bool
      Passed on as it is.
    """
    #  void QQmlJSImportVisitor::addImportWithLocation(const QString &name,
    #      const QQmlJS::SourceLocation &loc, bool hadWarnings)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor21addImportWithLocationERK7QStringRK'
        'N6QQmlJS14SourceLocationEb',
        name, self._valueOf(loc), hadWarnings,
    )

  @overload(QQmlSA.ScopeType, str, WAIT['QQmlJS.SourceLocation'])
  def populateCurrentScope(
      self,
      type: QQmlSA.ScopeType,
      name: str,
      location: QQmlJS.SourceLocation,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::populateCurrentScope(QQmlJSScope::ScopeType type,
    const QString &name, const QQmlJS::SourceLocation &location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#populateCurrentScope

    Parameters
    ----------

    type : QQmlSA.ScopeType
      Passed on as its number.

    name : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSImportVisitor::populateCurrentScope(QQmlJSScope::ScopeType
    #      type, const QString &name, const QQmlJS::SourceLocation &location)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor20populateCurrentScopeEN6QQmlSA9Scop'
        'eTypeERK7QStringRKN6QQmlJS14SourceLocationE',
        type.value, name, self._valueOf(location),
    )

  @overload(QQmlSA.ScopeType, str, WAIT['QQmlJS.SourceLocation'])
  def enterRootScope(
      self,
      type: QQmlSA.ScopeType,
      name: str,
      location: QQmlJS.SourceLocation,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSImportVisitor::enterRootScope(QQmlJSScope::ScopeType type, const
    QString &name, const QQmlJS::SourceLocation &location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#enterRootScope

    Parameters
    ----------

    type : QQmlSA.ScopeType
      Passed on as its number.

    name : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSImportVisitor::enterRootScope(QQmlJSScope::ScopeType type,
    #      const QString &name, const QQmlJS::SourceLocation &location)
    self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor14enterRootScopeEN6QQmlSA9ScopeTypeE'
        'RK7QStringRKN6QQmlJS14SourceLocationE',
        type.value, name, self._valueOf(location),
    )

  @overload(str, str, WAIT['QQmlJS.SourceLocation'])
  def importFromHost(
      self,
      path: str,
      prefix: str,
      location: QQmlJS.SourceLocation,
  ) -> QList[QQmlJS.DiagnosticMessage]:
    """
    Calls Qt's 'QList<QQmlJS::DiagnosticMessage>
    QQmlJSImportVisitor::importFromHost(const QString &path, const QString
    &prefix, const QQmlJS::SourceLocation &location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#importFromHost

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    Returns
    -------

    QList[QQmlJS.DiagnosticMessage]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJS::DiagnosticMessage>
    #      QQmlJSImportVisitor::importFromHost(const QString &path, const
    #      QString &prefix, const QQmlJS::SourceLocation &location)
    address = self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor14importFromHostERK7QStringS2_RKN6QQ'
        'mlJS14SourceLocationE',
        path, prefix, self._valueOf(location),
    )
    return QList[QQmlJS.DiagnosticMessage]._cuteOwning(address)

  @overload(str, str, WAIT['QQmlJS.SourceLocation'])
  def importFromQrc(
      self,
      path: str,
      prefix: str,
      location: QQmlJS.SourceLocation,
  ) -> QList[QQmlJS.DiagnosticMessage]:
    """
    Calls Qt's 'QList<QQmlJS::DiagnosticMessage>
    QQmlJSImportVisitor::importFromQrc(const QString &path, const QString
    &prefix, const QQmlJS::SourceLocation &location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimportvisitor.html#importFromQrc

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    location : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    Returns
    -------

    QList[QQmlJS.DiagnosticMessage]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJS::DiagnosticMessage>
    #      QQmlJSImportVisitor::importFromQrc(const QString &path, const
    #      QString &prefix, const QQmlJS::SourceLocation &location)
    address = self.uglySide.call(
        'ritual_ZN19QQmlJSImportVisitor13importFromQrcERK7QStringS2_RKN6QQm'
        'lJS14SourceLocationE',
        path, prefix, self._valueOf(location),
    )
    return QList[QQmlJS.DiagnosticMessage]._cuteOwning(address)

  @staticmethod
  def addFunctionOrExpression(*__, **_) -> Never:
    """
    Qt's 'QQmlJSMetaMethod::RelativeFunctionIndex
    QQmlJSImportVisitor::addFunctionOrExpression(const QQmlJSScope::ConstPtr
    &scope, const QString &name)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.addFunctionOrExpression' has no cute function "
        "yet. Qt's 'QQmlJSMetaMethod::RelativeFunctionIndex "
        "QQmlJSImportVisitor::addFunctionOrExpression(const "
        "QQmlJSScope::ConstPtr &scope, const QString &name)': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def breakInheritanceCycles(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImportVisitor::breakInheritanceCycles(const
    QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.breakInheritanceCycles' has no cute function "
        "yet. Qt's 'void QQmlJSImportVisitor::breakInheritanceCycles(const "
        "QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which has no "
        "cute class yet.")

  @staticmethod
  def checkCustomParser(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSImportVisitor::checkCustomParser(const
    QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.checkCustomParser' has no cute function yet. "
        "Qt's 'bool QQmlJSImportVisitor::checkCustomParser(const "
        "QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', "
        "which has no cute class yet.")

  @staticmethod
  def checkDeprecation(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImportVisitor::checkDeprecation(const
    QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.checkDeprecation' has no cute function yet. "
        "Qt's 'void QQmlJSImportVisitor::checkDeprecation(const "
        "QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', "
        "which has no cute class yet.")

  @staticmethod
  def checkForComponentTypeWithProperties(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImportVisitor::checkForComponentTypeWithProperties(const
    QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.checkForComponentTypeWithProperties' has no "
        "cute function yet. Qt's 'void "
        "QQmlJSImportVisitor::checkForComponentTypeWithProperties(const "
        "QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', "
        "which has no cute class yet.")

  @staticmethod
  def checkGroupedAndAttachedScopes(*__, **_) -> Never:
    """
    Qt's 'void
    QQmlJSImportVisitor::checkGroupedAndAttachedScopes(QQmlJSScope::ConstPtr
    scope)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.checkGroupedAndAttachedScopes' has no cute "
        "function yet. Qt's 'void "
        "QQmlJSImportVisitor::checkGroupedAndAttachedScopes(QQmlJSScope::Con"
        "stPtr scope)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def checkSignal(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImportVisitor::checkSignal(const QQmlJSScope::ConstPtr
    &signalScope, const QQmlJS::SourceLocation &location, const QString
    &handlerName, const QStringList &handlerParameters)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.checkSignal' has no cute function yet. Qt's "
        "'void QQmlJSImportVisitor::checkSignal(const QQmlJSScope::ConstPtr "
        "&signalScope, const QQmlJS::SourceLocation &location, const "
        "QString &handlerName, const QStringList &handlerParameters)': "
        "names 'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def checkTypeResolved(*__, **_) -> Never:
    """
    - Qt's 'bool QQmlJSImportVisitor::checkTypeResolved(const
      QQmlJSScope::ConstPtr &type)': names 'QQmlJSScope::ConstPtr', which has
      no cute class yet.
    - Qt's 'QQmlJSImportVisitor::checkTypeResolved': a template: a pattern
      and no single function.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.checkTypeResolved' has no cute function yet. "
        "Qt's 'bool QQmlJSImportVisitor::checkTypeResolved(const "
        "QQmlJSScope::ConstPtr &type)': names 'QQmlJSScope::ConstPtr', "
        "which has no cute class yet. Qt's "
        "'QQmlJSImportVisitor::checkTypeResolved': a template: a pattern "
        "and no single function.")

  @staticmethod
  def qmlTypes(*__, **_) -> Never:
    """
    Qt's 'QList<QQmlJSScope::ConstPtr> QQmlJSImportVisitor::qmlTypes()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.qmlTypes' has no cute function yet. Qt's "
        "'QList<QQmlJSScope::ConstPtr> QQmlJSImportVisitor::qmlTypes() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def result(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::Ptr QQmlJSImportVisitor::result() const': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.result' has no cute function yet. Qt's "
        "'QQmlJSScope::Ptr QQmlJSImportVisitor::result() const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def safeInsertJSIdentifier(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSImportVisitor::safeInsertJSIdentifier(QQmlJSScope::Ptr
    &scope, const QString &name, const QQmlJSScope::JavaScriptIdentifier
    &identifier)': names 'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.safeInsertJSIdentifier' has no cute function "
        "yet. Qt's 'bool "
        "QQmlJSImportVisitor::safeInsertJSIdentifier(QQmlJSScope::Ptr "
        "&scope, const QString &name, const "
        "QQmlJSScope::JavaScriptIdentifier &identifier)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def scopesBylocation(*__, **_) -> Never:
    """
    Qt's 'QHash<QV4::CompiledData::Location, QQmlJSScope::ConstPtr>
    QQmlJSImportVisitor::scopesBylocation() const': gives a type Python has
    no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.scopesBylocation' has no cute function yet. "
        "Qt's 'QHash<QV4::CompiledData::Location, QQmlJSScope::ConstPtr> "
        "QQmlJSImportVisitor::scopesBylocation() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def setScopeName(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImportVisitor::setScopeName(QQmlJSScope::Ptr &scope,
    QQmlJSScope::ScopeType type, const QString &name)': names
    'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.setScopeName' has no cute function yet. Qt's "
        "'void QQmlJSImportVisitor::setScopeName(QQmlJSScope::Ptr &scope, "
        "QQmlJSScope::ScopeType type, const QString &name)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def synthesizeCompilationUnitRuntimeFunctionIndices(*__, **_) -> Never:
    """
    Qt's 'int
    QQmlJSImportVisitor::synthesizeCompilationUnitRuntimeFunctionIndices(
    const QQmlJSScope::Ptr &scope, int count) const': names
    'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.synthesizeCompilationUnitRuntimeFunctionIndice"
        "s' has no cute function yet. Qt's 'int "
        "QQmlJSImportVisitor::synthesizeCompilationUnitRuntimeFunctionIndice"
        "s(const QQmlJSScope::Ptr &scope, int count) const': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def warnUnresolvedType(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImportVisitor::warnUnresolvedType(const
    QQmlJSScope::ConstPtr &type) const': names 'QQmlJSScope::ConstPtr', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImportVisitor.warnUnresolvedType' has no cute function yet. "
        "Qt's 'void QQmlJSImportVisitor::warnUnresolvedType(const "
        "QQmlJSScope::ConstPtr &type) const': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")
