"""
QQmlJSScope binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscope_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSScope to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QMultiHash, QStringList
from ..QtQml import QQmlJS
from . import QQmlSA, QQmlJSMetaMethod

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QTypeRevision
  from . import QQmlJSAnnotation, QQmlJSMetaEnum, QQmlJSMetaProperty
  from . import QQmlJSMetaPropertyBinding
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSAnnotation = WAIT['QQmlJSAnnotation']
  QQmlJSMetaEnum = WAIT['QQmlJSMetaEnum']
  QQmlJSMetaProperty = WAIT['QQmlJSMetaProperty']
  QQmlJSMetaPropertyBinding = WAIT['QQmlJSMetaPropertyBinding']


class QQmlJSScope(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSScope: a plain Python object standing in front
  of one C++ QQmlJSScope.

  C++ hands a QQmlJSScope around as a copy, so every C++ QQmlJSScope behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSScope that has a ritual and that Python can
  call so far, 139 names in all: 'insertJSIdentifier', 'scopeType',
  'setScopeType', 'addOwnMethod', 'ownMethods', 'hasOwnMethod', 'hasMethod',
  'methods', 'addOwnEnumeration', 'ownEnumerations', 'ownEnumeration',
  'hasOwnEnumeration', 'hasEnumeration', 'hasEnumerationKey',
  'hasOwnEnumerationKey', 'enumeration', 'enumerations', 'setAnnotations',
  'annotations', 'filePath', 'setFilePath', 'lineNumber', 'setLineNumber',
  'resolvedFilePath', 'setResolvedFilePath', 'lineNumberInResolvedFile',
  'setLineNumberInResolvedFile', 'internalName', 'setInternalName',
  'augmentedInternalName', 'prettyName', 'componentRootStatus', 'setAliases',
  'aliases', 'setInterfaceNames', 'interfaceNames', 'hasInterface',
  'hasOwnInterface', 'setOwnDeferredNames', 'ownDeferredNames',
  'setOwnImmediateNames', 'ownImmediateNames', 'isNameDeferred',
  'setBaseTypeName', 'baseTypeName', 'baseTypeRevision', 'moduleName',
  'ownModuleName', 'setOwnModuleName', 'clearBaseType', 'setBaseTypeError',
  'baseTypeError', 'addOwnProperty', 'ownProperties', 'ownProperty',
  'hasOwnProperty', 'hasProperty', 'property', 'properties',
  'setPropertyLocallyRequired', 'isPropertyRequired',
  'isPropertyLocallyRequired', 'addOwnPropertyBinding',
  'ownPropertyBindings', 'ownPropertyBindingsInQmlIROrder',
  'hasOwnPropertyBindings', 'hasPropertyBindings', 'propertyBindings',
  'isResolved', 'isFullyResolved', 'ownDefaultPropertyName',
  'setOwnDefaultPropertyName', 'defaultPropertyName',
  'ownParentPropertyName', 'setOwnParentPropertyName', 'parentPropertyName',
  'ownAttachedTypeName', 'setOwnAttachedTypeName', 'attachedTypeName',
  'extensionTypeName', 'setExtensionTypeName', 'extensionType',
  'elementTypeName', 'setElementTypeName', 'addOwnRuntimeFunctionIndex',
  'ownRuntimeFunctionIndex', 'isComposite', 'setIsComposite',
  'isJavaScriptBuiltin', 'setIsJavaScriptBuiltin', 'isOpaqueType',
  'setIsTypeOpaque', 'isScript', 'setIsScript', 'hasCustomParser',
  'setHasCustomParser', 'isArrayScope', 'setIsArrayScope',
  'isInlineComponent', 'setIsInlineComponent',
  'isWrappedInImplicitComponent', 'setIsWrappedInImplicitComponent',
  'isAssignedToUnknownProperty', 'setAssignedToUnknownProperty',
  'extensionIsJavaScript', 'setExtensionIsJavaScript',
  'extensionIsNamespace', 'setExtensionIsNamespace', 'isListProperty',
  'setIsListProperty', 'isSingleton', 'setIsSingleton',
  'enforcesScopedEnums', 'setEnforcesScopedEnumsFlag', 'isCreatable',
  'setCreatableFlag', 'isStructured', 'setStructuredFlag',
  'isFileRootComponent', 'setIsRootFileComponentFlag', 'isSelfExtension',
  'setIsSelfExtension', 'setAccessSemantics', 'accessSemantics',
  'isReferenceType', 'isValueType', 'jsIdentifier', 'ownJSIdentifier',
  'setInlineComponentName', 'setSourceLocation', 'sourceLocation',
  'setIdSourceLocation', 'idSourceLocation', 'isInCustomParserParent',
  'sizeofQQmlSAElement', 'addOwnPropertyBindingInQmlIROrder',
  'hasEnforcesScopedEnumsFlag', 'hasCreatableFlag', 'hasStructuredFlag'. It
  can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QQmlJSScope that Python can read are attributes, 28 in all:
  'm_methods', 'm_properties', 'm_propertyBindings',
  'm_propertyBindingsArray', 'm_runtimeFunctionIndices', 'm_enumerations',
  'm_annotations', 'm_filePath', 'm_resolvedFilePath', 'm_internalName',
  'm_baseTypeNameOrError', 'm_scopeType', 'm_aliases', 'm_interfaceNames',
  'm_ownDeferredNames', 'm_ownImmediateNames', 'm_defaultPropertyName',
  'm_parentPropertyName', 'm_attachedTypeName', 'm_requiredPropertyNames',
  'm_elementTypeName', 'm_extensionTypeName', 'm_flags', 'm_semantics',
  'm_sourceLocation', 'm_idSourceLocation', 'm_moduleName',
  'm_lineNumberInResolvedFile'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSScope::Ptr QQmlJSScope::create()': gives a type Python has no
    way to take yet.
  - Qt's 'const QQmlJSScope::Ptr &QQmlJSScope::resetForReparse(const
    QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which has no cute
    class yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::findCurrentQMLScope(const
    QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
  - Qt's 'QQmlJSScope::Ptr QQmlJSScope::parentScope()': gives a type Python
    has no way to take yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::parentScope() const': gives a
    type Python has no way to take yet.
  - Qt's 'void QQmlJSScope::reparent(const QQmlJSScope::Ptr &parentScope,
    const QQmlJSScope::Ptr &childScope)': names 'QQmlJSScope::Ptr', which has
    no cute class yet.
  - Qt's 'QHash<QString, JavaScriptIdentifier>
    QQmlJSScope::ownJSIdentifiers() const': gives a type Python has no way to
    take yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::baseType() const': gives a type
    Python has no way to take yet.
  - Qt's 'std::pair<QMultiHash<QString,
    QQmlJSMetaPropertyBinding>::const_iterator, QMultiHash<QString,
    QQmlJSMetaPropertyBinding>::const_iterator>
    QQmlJSScope::ownPropertyBindings(const QString &name) const': gives a
    type Python has no way to take yet.
  - Qt's 'AnnotatedScope QQmlJSScope::ownerOfProperty(const
    QQmlJSScope::ConstPtr &self_, const QString &name)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'AnnotatedScope QQmlJSScope::ownerOfMethod(const
    QQmlJSScope::ConstPtr &self_, const QString &name)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'AnnotatedScope QQmlJSScope::ownerOfEnum(const QQmlJSScope::ConstPtr
    &self_, const QString &name)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::ownAttachedType() const': gives
    a type Python has no way to take yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::attachedType() const': gives a
    type Python has no way to take yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::elementType() const': gives a
    type Python has no way to take yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::listType() const': gives a type
    Python has no way to take yet.
  - Qt's 'QQmlJSScope::Ptr QQmlJSScope::listType()': gives a type Python has
    no way to take yet.
  - Qt's 'QQmlJS::ChildScopesIterator QQmlJSScope::childScopesBegin() const':
    gives an iterator of C++, 'QQmlJS::ChildScopesIterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'QQmlJS::ChildScopesIterator QQmlJSScope::childScopesEnd() const':
    gives an iterator of C++, 'QQmlJS::ChildScopesIterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
  - Qt's 'std::optional<QString> QQmlJSScope::inlineComponentName() const':
    gives a type Python has no way to take yet.
  - Qt's 'InlineComponentOrDocumentRootName
    QQmlJSScope::enclosingInlineComponentName() const': gives a type Python
    has no way to take yet.
  - Qt's 'QList<QQmlJSScope::Ptr> QQmlJSScope::childScopes()': gives a type
    Python has no way to take yet.
  - Qt's 'QList<QQmlJSScope::ConstPtr> QQmlJSScope::childScopes() const':
    gives a type Python has no way to take yet.
  - Qt's 'QTypeRevision QQmlJSScope::resolveTypes(const Ptr &self_, const
    QQmlJS::ContextualTypes &contextualTypes, QSet<QString> *usedTypes)':
    names 'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'void QQmlJSScope::resolveNonEnumTypes(const QQmlJSScope::Ptr
    &self_, const QQmlJS::ContextualTypes &contextualTypes, QSet<QString>
    *usedTypes)': names 'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'void QQmlJSScope::resolveEnums(const QQmlJSScope::Ptr &self_, const
    QQmlJS::ContextualTypes &contextualTypes, QSet<QString> *usedTypes)':
    names 'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'void QQmlJSScope::resolveList(const QQmlJSScope::Ptr &self_, const
    QQmlJSScope::ConstPtr &arrayType)': names 'QQmlJSScope::Ptr', which has
    no cute class yet.
  - Qt's 'void QQmlJSScope::resolveGroup(const QQmlJSScope::Ptr &self_, const
    QQmlJSScope::ConstPtr &baseType, const QQmlJS::ContextualTypes
    &contextualTypes, QSet<QString> *usedTypes)': names 'QQmlJSScope::Ptr',
    which has no cute class yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::nonCompositeBaseType(const
    QQmlJSScope::ConstPtr &type)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
  - Qt's 'bool QQmlJSScope::isSameType(const QQmlJSScope::ConstPtr
    &otherScope) const': names 'QQmlJSScope::ConstPtr', which has no cute
    class yet.
  - Qt's 'bool QQmlJSScope::inherits(const QQmlJSScope::ConstPtr &base)
    const': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'bool QQmlJSScope::canAssign(const QQmlJSScope::ConstPtr &derived)
    const': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'QQmlSA::Element QQmlJSScope::createQQmlSAElement(const ConstPtr
    &a0)': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
  - Qt's 'QQmlSA::Element QQmlJSScope::createQQmlSAElement(ConstPtr &&a0)':
    takes a type Python has no way to hand over yet.
  - Qt's 'const QQmlJSScope::ConstPtr &QQmlJSScope::scope(const
    QQmlSA::Element &a0)': gives 'QDeferredSharedPointer<const QQmlJSScope>',
    which has no cute class yet.
  - Qt's 'QQmlJSScope::QQmlJSScope(QQmlJSScope &&a0)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QQmlJSScope &QQmlJSScope::operator=(QQmlJSScope &&a0)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QQmlJSScope &QQmlJSScope::operator=(const QQmlJSScope &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTypeRevision QQmlJSScope::resolveType(const QQmlJSScope::Ptr
    &self_, const QQmlJS::ContextualTypes &contextualTypes, QSet<QString>
    *usedTypes)': names 'QQmlJSScope::Ptr', which has no cute class yet.
  - Qt's 'void QQmlJSScope::updateChildScope(const QQmlJSScope::Ptr
    &childScope, const QQmlJSScope::Ptr &self_, const QQmlJS::ContextualTypes
    &contextualTypes, QSet<QString> *usedTypes)': names 'QQmlJSScope::Ptr',
    which has no cute class yet.
  - Qt's 'QQmlJSScope::~QQmlJSScope()': the destructor: Python removes its
    C++ QQmlJSScope by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 189 functions Qt declares: 3 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QQmlJSScope is created at the first use, not by
    'QQmlJSScope(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSScope back gives a copy the ritual made for
    Python, in a new cute QQmlJSScope.
  - Each name of Qt's QQmlJSScope that has no cute function yet,
    'attachedType', 'baseType', 'canAssign', 'childScopes',
    'childScopesBegin', 'childScopesEnd', 'create', 'createQQmlSAElement',
    'elementType', 'enclosingInlineComponentName', 'findCurrentQMLScope',
    'findType', 'inherits', 'inlineComponentName', 'isSameType', 'listType',
    'mutableOwnMethodsRange', 'nonCompositeBaseRevision',
    'nonCompositeBaseType', 'ownAttachedType', 'ownJSIdentifiers',
    'ownerOfEnum', 'ownerOfMethod', 'ownerOfProperty', 'parentScope',
    'reparent', 'resetForReparse', 'resolveEnums', 'resolveGroup',
    'resolveList', 'resolveNonEnumTypes', 'resolveType', 'resolveTypes',
    'scope', 'updateChildScope', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlJSScope, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class BindingTargetSpecifier(CuteNum):
    """
    The enum 'QQmlJSScope::BindingTargetSpecifier' of Qt, with the 3 names Qt
    gives in it.
    """

    SimplePropertyTarget = Kee[int](0)
    ListPropertyTarget = Kee[int](1)
    UnnamedPropertyTarget = Kee[int](2)

  class ExtensionKind(CuteNum):
    """
    The enum 'QQmlJSScope::ExtensionKind' of Qt, with the 4 names Qt gives in
    it.
    """

    NotExtension = Kee[int](0)
    ExtensionType = Kee[int](1)
    ExtensionJavaScript = Kee[int](2)
    ExtensionNamespace = Kee[int](3)

  class Flag(CuteFlags):
    """
    The flags enum 'QQmlJSScope::Flag' of Qt, with the 19 names Qt gives in
    it. Qt names the type of its combinations 'QQmlJSScope::Flags'.
    """

    Creatable = 0x1
    Composite = 0x2
    JavaScriptBuiltin = 0x4
    Singleton = 0x8
    Script = 0x10
    CustomParser = 0x20
    Array = 0x40
    InlineComponent = 0x80
    WrappedInImplicitComponent = 0x100
    HasBaseTypeError = 0x200
    ExtensionIsNamespace = 0x400
    IsListProperty = 0x800
    Structured = 0x1000
    ExtensionIsJavaScript = 0x2000
    EnforcesScopedEnums = 0x4000
    FileRootComponent = 0x8000
    AssignedToUnknownProperty = 0x10000
    IsSelfExtension = 0x20000
    IsOpaque = 0x40000

  Flags = Flag

  class IsComponentRoot(CuteNum, scoped=True):
    """
    The enum 'QQmlJSScope::IsComponentRoot' of Qt, with the 3 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    No = Kee[int](0)
    Yes = Kee[int](1)
    Maybe = Kee[int](2)

  #  The classes Qt writes inside QQmlJSScope, each a class in here as in
  #  C++.

  class AnnotatedScope(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSScope::AnnotatedScope: a plain Python object
    standing in front of one C++ QQmlJSScope::AnnotatedScope.

    C++ hands a QQmlJSScope::AnnotatedScope around as a copy, so every C++
    QQmlJSScope::AnnotatedScope behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlJSScope::AnnotatedScope yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSScope::AnnotatedScope::~AnnotatedScope()': the destructor:
      Python removes its C++ QQmlJSScope::AnnotatedScope by it, and has no
      other use for it.
    - Qt's 'reads the data member ExtensionKind
      QQmlJSScope::AnnotatedScope::extensionSpecifier': gives the enum
      'QQmlJSScope::ExtensionKind', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QQmlJSScope::AnnotatedScope is created at the first use, not by
      'QQmlJSScope::AnnotatedScope(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSScope::AnnotatedScope back gives a copy the
      ritual made for Python, in a new cute QQmlJSScope::AnnotatedScope.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSScope::AnnotatedScope'

    #  Qt's '~QQmlJSScope::AnnotatedScope()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlJSScope::AnnotatedScope behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QQmlJSScope14AnnotatedScopeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AnnotatedScope:
      """
      Gives a new QQmlJSScope::AnnotatedScope made by Qt's copy constructor:
      a C++ QQmlJSScope::AnnotatedScope of its own, which Python owns,
      holding what this one holds.
      """
      return QQmlJSScope.AnnotatedScope(self)

    def __deepcopy__(self, memo: dict) -> AnnotatedScope:
      """As '__copy__': C++ copies a QQmlJSScope::AnnotatedScope whole."""
      return QQmlJSScope.AnnotatedScope(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSScope::AnnotatedScope::AnnotatedScope()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsscope-annotatedscope.html#AnnotatedScope
      """
      #  QQmlJSScope::AnnotatedScope::AnnotatedScope()
      self._noteCreation(
          QQmlJSScope.AnnotatedScope, lambda: Rituals.callFrom(
              'QtQmlCompiler', 'ritual_ZN11QQmlJSScope14AnnotatedScopeC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSScope.AnnotatedScope) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSScope::AnnotatedScope::AnnotatedScope(const
      QQmlJSScope::AnnotatedScope &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsscope-annotatedscope.html#AnnotatedScope

      Parameters
      ----------

      other : QQmlJSScope.AnnotatedScope
        Passed on as a value: Qt reads the C++ QQmlJSScope::AnnotatedScope,
        which stays Python's own.
      """
      #  QQmlJSScope::AnnotatedScope::AnnotatedScope(const
      #      QQmlJSScope::AnnotatedScope &other)
      self._noteCreation(
          QQmlJSScope.AnnotatedScope, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN11QQmlJSScope14AnnotatedScopeC1ERKS0_',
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

  class JavaScriptIdentifier(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSScope::JavaScriptIdentifier: a plain Python
    object standing in front of one C++ QQmlJSScope::JavaScriptIdentifier.

    C++ hands a QQmlJSScope::JavaScriptIdentifier around as a copy, so every
    C++ QQmlJSScope::JavaScriptIdentifier behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQmlJSScope::JavaScriptIdentifier yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSScope::JavaScriptIdentifier that Python can read are attributes, 3
    in all: 'kind', 'location', 'isConst'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSScope::JavaScriptIdentifier::~JavaScriptIdentifier()': the
      destructor: Python removes its C++ QQmlJSScope::JavaScriptIdentifier by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlJSScope::JavaScriptIdentifier is created at the first use,
      not by 'QQmlJSScope::JavaScriptIdentifier(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSScope::JavaScriptIdentifier back gives a copy
      the ritual made for Python, in a new cute
      QQmlJSScope::JavaScriptIdentifier.
    """

    #  The enums Qt writes inside QQmlJSScope::JavaScriptIdentifier, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class Kind(CuteNum):
      """
      The enum 'QQmlJSScope::JavaScriptIdentifier::Kind' of Qt, with the 4
      names Qt gives in it.
      """

      Parameter = Kee[int](0)
      FunctionScoped = Kee[int](1)
      LexicalScoped = Kee[int](2)
      Injected = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSScope::JavaScriptIdentifier'

    #  Qt's '~QQmlJSScope::JavaScriptIdentifier()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJSScope::JavaScriptIdentifier
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QQmlJSScope20JavaScriptIdentifierD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSScope::JavaScriptIdentifier, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    kind = Field()
    location = Field()
    isConst = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @kind.GET
    def _getKind(self) -> Kind:
      """
      Reads Qt's data member 'QQmlJSScope::JavaScriptIdentifier::Kind
      QQmlJSScope::JavaScriptIdentifier::kind'.
      """
      #  reads the data member Kind QQmlJSScope::JavaScriptIdentifier::kind
      return QQmlJSScope.JavaScriptIdentifier.Kind(self.uglySide.call(
          'ritual_get_11QQmlJSScope20JavaScriptIdentifier4kind',
      ))

    @location.GET
    def _getLocation(self) -> QQmlJS.SourceLocation:
      """
      Reads Qt's data member 'QQmlJS::SourceLocation
      QQmlJSScope::JavaScriptIdentifier::location' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSScope::JavaScriptIdentifier. It keeps this object alive while it
      is held.
      """
      #  reads the data member QQmlJS::SourceLocation
      #      QQmlJSScope::JavaScriptIdentifier::location
      address = self.uglySide.call(
          'ritual_get_11QQmlJSScope20JavaScriptIdentifier8location',
      )
      return QQmlJS.SourceLocation._cuteInside(address, self)

    @isConst.GET
    def _getIsConst(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSScope::JavaScriptIdentifier::isConst'.
      """
      #  reads the data member bool
      #      QQmlJSScope::JavaScriptIdentifier::isConst
      return self.uglySide.call(
          'ritual_get_11QQmlJSScope20JavaScriptIdentifier7isConst',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @kind.SET
    def _setKind(self, value: Kind) -> None:
      """
      Writes Qt's data member 'QQmlJSScope::JavaScriptIdentifier::Kind
      QQmlJSScope::JavaScriptIdentifier::kind'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJSScope.JavaScriptIdentifier.Kind):
        raise TypeException(
            'kind', value, QQmlJSScope.JavaScriptIdentifier.Kind)
      #  writes the data member Kind QQmlJSScope::JavaScriptIdentifier::kind
      self.uglySide.call(
          'ritual_set_11QQmlJSScope20JavaScriptIdentifier4kind', value.value,
      )

    @location.SET
    def _setLocation(self, value: QQmlJS.SourceLocation) -> None:
      """
      Writes Qt's data member 'QQmlJS::SourceLocation
      QQmlJSScope::JavaScriptIdentifier::location'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.SourceLocation):
        raise TypeException('location', value, QQmlJS.SourceLocation)
      #  writes the data member QQmlJS::SourceLocation
      #      QQmlJSScope::JavaScriptIdentifier::location
      self.uglySide.call(
          'ritual_set_11QQmlJSScope20JavaScriptIdentifier8location',
          self._valueOf(value),
      )

    @isConst.SET
    def _setIsConst(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSScope::JavaScriptIdentifier::isConst'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isConst', value, bool)
      #  writes the data member bool
      #      QQmlJSScope::JavaScriptIdentifier::isConst
      self.uglySide.call(
          'ritual_set_11QQmlJSScope20JavaScriptIdentifier7isConst', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> JavaScriptIdentifier:
      """
      Gives a new QQmlJSScope::JavaScriptIdentifier made by Qt's copy
      constructor: a C++ QQmlJSScope::JavaScriptIdentifier of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSScope.JavaScriptIdentifier(self)

    def __deepcopy__(self, memo: dict) -> JavaScriptIdentifier:
      """As '__copy__': C++ copies a QQmlJSScope::JavaScriptIdentifier whole."""
      return QQmlJSScope.JavaScriptIdentifier(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSScope::JavaScriptIdentifier::JavaScriptIdentifier()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsscope-javascriptidentifier.html
      """
      #  QQmlJSScope::JavaScriptIdentifier::JavaScriptIdentifier()
      self._noteCreation(
          QQmlJSScope.JavaScriptIdentifier, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN11QQmlJSScope20JavaScriptIdentifierC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSScope.JavaScriptIdentifier) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSScope::JavaScriptIdentifier::JavaScriptIdentifier(const
      QQmlJSScope::JavaScriptIdentifier &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsscope-javascriptidentifier.html

      Parameters
      ----------

      other : QQmlJSScope.JavaScriptIdentifier
        Passed on as a value: Qt reads the C++
        QQmlJSScope::JavaScriptIdentifier, which stays Python's own.
      """
      #  QQmlJSScope::JavaScriptIdentifier::JavaScriptIdentifier(const
      #      QQmlJSScope::JavaScriptIdentifier &other)
      self._noteCreation(
          QQmlJSScope.JavaScriptIdentifier, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN11QQmlJSScope20JavaScriptIdentifierC1ERKS0_',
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

  class QmlIRCompatibilityBindingData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSScope::QmlIRCompatibilityBindingData: a plain
    Python object standing in front of one C++
    QQmlJSScope::QmlIRCompatibilityBindingData.

    C++ hands a QQmlJSScope::QmlIRCompatibilityBindingData around as a copy,
    so every C++ QQmlJSScope::QmlIRCompatibilityBindingData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSScope::QmlIRCompatibilityBindingData yet. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's QQmlJSScope::QmlIRCompatibilityBindingData that Python can read are
    attributes, 2 in all: 'propertyName', 'sourceLocationOffset'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSScope::QmlIRCompatibilityBindingData::
      ~QmlIRCompatibilityBindingData()': the destructor: Python removes its
      C++ QQmlJSScope::QmlIRCompatibilityBindingData by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QQmlJSScope::QmlIRCompatibilityBindingData is created at the
      first use, not by 'QQmlJSScope::QmlIRCompatibilityBindingData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSScope::QmlIRCompatibilityBindingData back
      gives a copy the ritual made for Python, in a new cute
      QQmlJSScope::QmlIRCompatibilityBindingData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSScope::QmlIRCompatibilityBindingData'

    #  Qt's '~QQmlJSScope::QmlIRCompatibilityBindingData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlJSScope::QmlIRCompatibilityBindingData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN11QQmlJSScope29QmlIRCompatibilityBindingDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSScope::QmlIRCompatibilityBindingData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    propertyName = Field()
    sourceLocationOffset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @propertyName.GET
    def _getPropertyName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSScope::QmlIRCompatibilityBindingData::propertyName'.
      """
      #  reads the data member QString
      #      QQmlJSScope::QmlIRCompatibilityBindingData::propertyName
      return self.uglySide.call(
          'ritual_get_11QQmlJSScope29QmlIRCompatibilityBindingData12propert'
          'yName',
      )

    @sourceLocationOffset.GET
    def _getSourceLocationOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      QQmlJSScope::QmlIRCompatibilityBindingData::sourceLocationOffset'.
      """
      #  reads the data member quint32
      #      QQmlJSScope::QmlIRCompatibilityBindingData::sourceLocationOffset
      return self.uglySide.call(
          'ritual_get_11QQmlJSScope29QmlIRCompatibilityBindingData20sourceL'
          'ocationOffset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @propertyName.SET
    def _setPropertyName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSScope::QmlIRCompatibilityBindingData::propertyName'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('propertyName', value, str)
      #  writes the data member QString
      #      QQmlJSScope::QmlIRCompatibilityBindingData::propertyName
      self.uglySide.call(
          'ritual_set_11QQmlJSScope29QmlIRCompatibilityBindingData12propert'
          'yName',
          value,
      )

    @sourceLocationOffset.SET
    def _setSourceLocationOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QQmlJSScope::QmlIRCompatibilityBindingData::sourceLocationOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('sourceLocationOffset', value, int)
      #  writes the data member quint32
      #      QQmlJSScope::QmlIRCompatibilityBindingData::sourceLocationOffset
      self.uglySide.call(
          'ritual_set_11QQmlJSScope29QmlIRCompatibilityBindingData20sourceL'
          'ocationOffset',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QmlIRCompatibilityBindingData:
      """
      Gives a new QQmlJSScope::QmlIRCompatibilityBindingData made by Qt's
      copy constructor: a C++ QQmlJSScope::QmlIRCompatibilityBindingData of
      its own, which Python owns, holding what this one holds.
      """
      return QQmlJSScope.QmlIRCompatibilityBindingData(self)

    def __deepcopy__(self, memo: dict) -> QmlIRCompatibilityBindingData:
      """As '__copy__': C++ copies a QQmlJSScope::QmlIRCompatibilityBindingData whole."""
      return QQmlJSScope.QmlIRCompatibilityBindingData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSScope::QmlIRCompatibilityBindingData::
      QmlIRCompatibilityBindingData()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsscope-qmlircompatibilitybindingdata.html
      """
      #  QQmlJSScope::QmlIRCompatibilityBindingData::
      #      QmlIRCompatibilityBindingData()
      self._noteCreation(
          QQmlJSScope.QmlIRCompatibilityBindingData,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN11QQmlJSScope29QmlIRCompatibilityBindingDataC1Ev',
          ))

    @overload(str, int)
    def __init__(self, name: str, offset: int) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSScope::QmlIRCompatibilityBindingData::
      QmlIRCompatibilityBindingData(const QString &name, quint32 offset)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsscope-qmlircompatibilitybindingdata.html

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.

      offset : int
        Passed on as it is.
      """
      #  QQmlJSScope::QmlIRCompatibilityBindingData::
      #      QmlIRCompatibilityBindingData(const QString &name, quint32
      #      offset)
      self._noteCreation(
          QQmlJSScope.QmlIRCompatibilityBindingData,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN11QQmlJSScope29QmlIRCompatibilityBindingDataC1ERK7Q'
              'Stringj',
              name, offset,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJSScope.QmlIRCompatibilityBindingData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSScope::QmlIRCompatibilityBindingData::
      QmlIRCompatibilityBindingData(const
      QQmlJSScope::QmlIRCompatibilityBindingData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsscope-qmlircompatibilitybindingdata.html

      Parameters
      ----------

      other : QQmlJSScope.QmlIRCompatibilityBindingData
        Passed on as a value: Qt reads the C++
        QQmlJSScope::QmlIRCompatibilityBindingData, which stays Python's own.
      """
      #  QQmlJSScope::QmlIRCompatibilityBindingData::
      #      QmlIRCompatibilityBindingData(const
      #      QQmlJSScope::QmlIRCompatibilityBindingData &other)
      self._noteCreation(
          QQmlJSScope.QmlIRCompatibilityBindingData,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN11QQmlJSScope29QmlIRCompatibilityBindingDataC1ERKS0'
              '_',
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

  #  Qt's 'QList<QQmlJSScope::QmlIRCompatibilityBindingData>': the list of
  #  QQmlJSScope::QmlIRCompatibilityBindingData, which
  #  'QList[QmlIRCompatibilityBindingData]' gives. It is made here, so that
  #  there is one as soon as there can be a
  #  QQmlJSScope::QmlIRCompatibilityBindingData.
  QList.createSpecialization(
      QmlIRCompatibilityBindingData, 'value',
      make='ritual_list_make_QQmlJSScope__QmlIRCompatibilityBindingData',
      add='ritual_list_add_QQmlJSScope__QmlIRCompatibilityBindingData',
      size='ritual_list_size_QQmlJSScope__QmlIRCompatibilityBindingData',
      at='ritual_list_at_QQmlJSScope__QmlIRCompatibilityBindingData',
      drop='ritual_list_drop_QQmlJSScope__QmlIRCompatibilityBindingData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def prettyName(name: str) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::prettyName(QAnyStringView name)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#prettyName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::prettyName(QAnyStringView name)
    return Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN11QQmlJSScope10prettyNameE14QAnyStringView',
        name,
    )

  @staticmethod
  def sizeofQQmlSAElement() -> int:
    """
    Calls Qt's 'qsizetype QQmlJSScope::sizeofQQmlSAElement()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#sizeofQQmlSAElement
    """
    #  qsizetype QQmlJSScope::sizeofQQmlSAElement()
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN11QQmlJSScope19sizeofQQmlSAElementEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSScope'

  #  Qt's '~QQmlJSScope()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlJSScope behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlJSScopeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSScope, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_methods = Field()
  m_properties = Field()
  m_propertyBindings = Field()
  m_propertyBindingsArray = Field()
  m_runtimeFunctionIndices = Field()
  m_enumerations = Field()
  m_annotations = Field()
  m_filePath = Field()
  m_resolvedFilePath = Field()
  m_internalName = Field()
  m_baseTypeNameOrError = Field()
  m_scopeType = Field()
  m_aliases = Field()
  m_interfaceNames = Field()
  m_ownDeferredNames = Field()
  m_ownImmediateNames = Field()
  m_defaultPropertyName = Field()
  m_parentPropertyName = Field()
  m_attachedTypeName = Field()
  m_requiredPropertyNames = Field()
  m_elementTypeName = Field()
  m_extensionTypeName = Field()
  m_flags = Field()
  m_semantics = Field()
  m_sourceLocation = Field()
  m_idSourceLocation = Field()
  m_moduleName = Field()
  m_lineNumberInResolvedFile = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_methods.GET
  def _getM_methods(self) -> QMultiHash[str, QQmlJSMetaMethod]:
    """
    Reads Qt's data member 'QMultiHash<QString, QQmlJSMetaMethod>
    QQmlJSScope::m_methods' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlJSScope. It keeps
    this object alive while it is held.
    """
    #  reads the data member QMultiHash<QString, QQmlJSMetaMethod>
    #      QQmlJSScope::m_methods
    address = self.uglySide.call('ritual_get_11QQmlJSScope9m_methods')
    return QMultiHash[str, QQmlJSMetaMethod]._cuteInside(address, self)

  @m_properties.GET
  def _getM_properties(self) -> QHash[str, QQmlJSMetaProperty]:
    """
    Reads Qt's data member 'QHash<QString, QQmlJSMetaProperty>
    QQmlJSScope::m_properties' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlJSScope. It keeps
    this object alive while it is held.
    """
    #  reads the data member QHash<QString, QQmlJSMetaProperty>
    #      QQmlJSScope::m_properties
    address = self.uglySide.call('ritual_get_11QQmlJSScope12m_properties')
    from . import QQmlJSMetaProperty
    return QHash[str, QQmlJSMetaProperty]._cuteInside(address, self)

  @m_propertyBindings.GET
  def _getM_propertyBindings(
      self,
  ) -> QMultiHash[str, QQmlJSMetaPropertyBinding]:
    """
    Reads Qt's data member 'QMultiHash<QString, QQmlJSMetaPropertyBinding>
    QQmlJSScope::m_propertyBindings' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlJSScope. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMultiHash<QString, QQmlJSMetaPropertyBinding>
    #      QQmlJSScope::m_propertyBindings
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope18m_propertyBindings',
    )
    from . import QQmlJSMetaPropertyBinding
    return QMultiHash[str, QQmlJSMetaPropertyBinding]._cuteInside(address, self)

  @m_propertyBindingsArray.GET
  def _getM_propertyBindingsArray(
      self,
  ) -> QList[QmlIRCompatibilityBindingData]:
    """
    Reads Qt's data member 'QList<QQmlJSScope::QmlIRCompatibilityBindingData>
    QQmlJSScope::m_propertyBindingsArray' in place: what it gives stands for
    the member itself, and a change made through it changes this QQmlJSScope.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QmlIRCompatibilityBindingData>
    #      QQmlJSScope::m_propertyBindingsArray
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope23m_propertyBindingsArray',
    )
    return QList[QQmlJSScope.QmlIRCompatibilityBindingData]._cuteInside(address, self)

  @m_runtimeFunctionIndices.GET
  def _getM_runtimeFunctionIndices(
      self,
  ) -> QList[QQmlJSMetaMethod.AbsoluteFunctionIndex]:
    """
    Reads Qt's data member 'QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>
    QQmlJSScope::m_runtimeFunctionIndices' in place: what it gives stands for
    the member itself, and a change made through it changes this QQmlJSScope.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>
    #      QQmlJSScope::m_runtimeFunctionIndices
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope24m_runtimeFunctionIndices',
    )
    return QList[QQmlJSMetaMethod.AbsoluteFunctionIndex]._cuteInside(address, self)

  @m_enumerations.GET
  def _getM_enumerations(self) -> QHash[str, QQmlJSMetaEnum]:
    """
    Reads Qt's data member 'QHash<QString, QQmlJSMetaEnum>
    QQmlJSScope::m_enumerations' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlJSScope. It
    keeps this object alive while it is held.
    """
    #  reads the data member QHash<QString, QQmlJSMetaEnum>
    #      QQmlJSScope::m_enumerations
    address = self.uglySide.call('ritual_get_11QQmlJSScope14m_enumerations')
    from . import QQmlJSMetaEnum
    return QHash[str, QQmlJSMetaEnum]._cuteInside(address, self)

  @m_annotations.GET
  def _getM_annotations(self) -> QList[QQmlJSAnnotation]:
    """
    Reads Qt's data member 'QList<QQmlJSAnnotation>
    QQmlJSScope::m_annotations' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlJSScope. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<QQmlJSAnnotation>
    #      QQmlJSScope::m_annotations
    address = self.uglySide.call('ritual_get_11QQmlJSScope13m_annotations')
    from . import QQmlJSAnnotation
    return QList[QQmlJSAnnotation]._cuteInside(address, self)

  @m_filePath.GET
  def _getM_filePath(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_filePath'.
    """
    #  reads the data member QString QQmlJSScope::m_filePath
    return self.uglySide.call('ritual_get_11QQmlJSScope10m_filePath')

  @m_resolvedFilePath.GET
  def _getM_resolvedFilePath(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_resolvedFilePath'.
    """
    #  reads the data member QString QQmlJSScope::m_resolvedFilePath
    return self.uglySide.call('ritual_get_11QQmlJSScope18m_resolvedFilePath')

  @m_internalName.GET
  def _getM_internalName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_internalName'.
    """
    #  reads the data member QString QQmlJSScope::m_internalName
    return self.uglySide.call('ritual_get_11QQmlJSScope14m_internalName')

  @m_baseTypeNameOrError.GET
  def _getM_baseTypeNameOrError(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_baseTypeNameOrError'.
    """
    #  reads the data member QString QQmlJSScope::m_baseTypeNameOrError
    return self.uglySide.call(
        'ritual_get_11QQmlJSScope21m_baseTypeNameOrError',
    )

  @m_scopeType.GET
  def _getM_scopeType(self) -> QQmlSA.ScopeType:
    """
    Reads Qt's data member 'QQmlJSScope::ScopeType QQmlJSScope::m_scopeType'.
    """
    #  reads the data member ScopeType QQmlJSScope::m_scopeType
    return QQmlSA.ScopeType(self.uglySide.call(
        'ritual_get_11QQmlJSScope11m_scopeType',
    ))

  @m_aliases.GET
  def _getM_aliases(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSScope::m_aliases' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlJSScope. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QQmlJSScope::m_aliases
    address = self.uglySide.call('ritual_get_11QQmlJSScope9m_aliases')
    return QStringList._cuteInside(address, self)

  @m_interfaceNames.GET
  def _getM_interfaceNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSScope::m_interfaceNames' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSScope. It keeps this object alive while it
    is held.
    """
    #  reads the data member QStringList QQmlJSScope::m_interfaceNames
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope16m_interfaceNames',
    )
    return QStringList._cuteInside(address, self)

  @m_ownDeferredNames.GET
  def _getM_ownDeferredNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSScope::m_ownDeferredNames' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSScope. It keeps this object alive while it
    is held.
    """
    #  reads the data member QStringList QQmlJSScope::m_ownDeferredNames
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope18m_ownDeferredNames',
    )
    return QStringList._cuteInside(address, self)

  @m_ownImmediateNames.GET
  def _getM_ownImmediateNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSScope::m_ownImmediateNames' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSScope. It keeps this object alive while it
    is held.
    """
    #  reads the data member QStringList QQmlJSScope::m_ownImmediateNames
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope19m_ownImmediateNames',
    )
    return QStringList._cuteInside(address, self)

  @m_defaultPropertyName.GET
  def _getM_defaultPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_defaultPropertyName'.
    """
    #  reads the data member QString QQmlJSScope::m_defaultPropertyName
    return self.uglySide.call(
        'ritual_get_11QQmlJSScope21m_defaultPropertyName',
    )

  @m_parentPropertyName.GET
  def _getM_parentPropertyName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_parentPropertyName'.
    """
    #  reads the data member QString QQmlJSScope::m_parentPropertyName
    return self.uglySide.call(
        'ritual_get_11QQmlJSScope20m_parentPropertyName',
    )

  @m_attachedTypeName.GET
  def _getM_attachedTypeName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_attachedTypeName'.
    """
    #  reads the data member QString QQmlJSScope::m_attachedTypeName
    return self.uglySide.call('ritual_get_11QQmlJSScope18m_attachedTypeName')

  @m_requiredPropertyNames.GET
  def _getM_requiredPropertyNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSScope::m_requiredPropertyNames'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSScope. It keeps this object alive while it
    is held.
    """
    #  reads the data member QStringList QQmlJSScope::m_requiredPropertyNames
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope23m_requiredPropertyNames',
    )
    return QStringList._cuteInside(address, self)

  @m_elementTypeName.GET
  def _getM_elementTypeName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_elementTypeName'.
    """
    #  reads the data member QString QQmlJSScope::m_elementTypeName
    return self.uglySide.call('ritual_get_11QQmlJSScope17m_elementTypeName')

  @m_extensionTypeName.GET
  def _getM_extensionTypeName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_extensionTypeName'.
    """
    #  reads the data member QString QQmlJSScope::m_extensionTypeName
    return self.uglySide.call(
        'ritual_get_11QQmlJSScope19m_extensionTypeName',
    )

  @m_flags.GET
  def _getM_flags(self) -> Flags:
    """
    Reads Qt's data member 'QQmlJSScope::Flags QQmlJSScope::m_flags'.
    """
    #  reads the data member Flags QQmlJSScope::m_flags
    return QQmlJSScope.Flags(self.uglySide.call(
        'ritual_get_11QQmlJSScope7m_flags',
    ))

  @m_semantics.GET
  def _getM_semantics(self) -> QQmlSA.AccessSemantics:
    """
    Reads Qt's data member 'QQmlJSScope::AccessSemantics
    QQmlJSScope::m_semantics'.
    """
    #  reads the data member AccessSemantics QQmlJSScope::m_semantics
    return QQmlSA.AccessSemantics(self.uglySide.call(
        'ritual_get_11QQmlJSScope11m_semantics',
    ))

  @m_sourceLocation.GET
  def _getM_sourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJSScope::m_sourceLocation' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlJSScope. It
    keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QQmlJSScope::m_sourceLocation
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope16m_sourceLocation',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_idSourceLocation.GET
  def _getM_idSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJSScope::m_idSourceLocation' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlJSScope. It
    keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QQmlJSScope::m_idSourceLocation
    address = self.uglySide.call(
        'ritual_get_11QQmlJSScope18m_idSourceLocation',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @m_moduleName.GET
  def _getM_moduleName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSScope::m_moduleName'.
    """
    #  reads the data member QString QQmlJSScope::m_moduleName
    return self.uglySide.call('ritual_get_11QQmlJSScope12m_moduleName')

  @m_lineNumberInResolvedFile.GET
  def _getM_lineNumberInResolvedFile(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlJSScope::m_lineNumberInResolvedFile'.
    """
    #  reads the data member quint32 QQmlJSScope::m_lineNumberInResolvedFile
    return self.uglySide.call(
        'ritual_get_11QQmlJSScope26m_lineNumberInResolvedFile',
    )

  def scopeType(self) -> QQmlSA.ScopeType:
    """
    Calls Qt's 'ScopeType QQmlJSScope::scopeType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#scopeType

    Returns
    -------

    QQmlSA.ScopeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QQmlSA.ScopeType(number)'
      gives.
    """
    #  ScopeType QQmlJSScope::scopeType() const
    return QQmlSA.ScopeType(self.uglySide.call(
        'ritual_ZNK11QQmlJSScope9scopeTypeEv',
    ))

  @overload()
  def ownMethods(self) -> QMultiHash[str, QQmlJSMetaMethod]:
    """
    Calls Qt's 'QMultiHash<QString, QQmlJSMetaMethod>
    QQmlJSScope::ownMethods() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownMethods

    Returns
    -------

    QMultiHash[str, QQmlJSMetaMethod]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMultiHash<QString, QQmlJSMetaMethod> QQmlJSScope::ownMethods() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope10ownMethodsEv')
    return QMultiHash[str, QQmlJSMetaMethod]._cuteOwning(address)

  @overload(str)
  def ownMethods(self, name: str) -> QList[QQmlJSMetaMethod]:
    """
    Calls Qt's 'QList<QQmlJSMetaMethod> QQmlJSScope::ownMethods(const QString
    &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownMethods

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QQmlJSMetaMethod]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSMetaMethod> QQmlJSScope::ownMethods(const QString &name)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope10ownMethodsERK7QString', name,
    )
    return QList[QQmlJSMetaMethod]._cuteOwning(address)

  @overload(str)
  def hasOwnMethod(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasOwnMethod(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasOwnMethod

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasOwnMethod(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope12hasOwnMethodERK7QString', name,
    )

  @overload(str)
  def hasMethod(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasMethod(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasMethod

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasMethod(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope9hasMethodERK7QString', name,
    )

  @overload()
  def methods(self) -> QHash[str, QQmlJSMetaMethod]:
    """
    Calls Qt's 'QHash<QString, QQmlJSMetaMethod> QQmlJSScope::methods()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#methods

    Returns
    -------

    QHash[str, QQmlJSMetaMethod]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<QString, QQmlJSMetaMethod> QQmlJSScope::methods() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope7methodsEv')
    return QHash[str, QQmlJSMetaMethod]._cuteOwning(address)

  @overload(str)
  def methods(self, name: str) -> QList[QQmlJSMetaMethod]:
    """
    Calls Qt's 'QList<QQmlJSMetaMethod> QQmlJSScope::methods(const QString
    &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#methods

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QQmlJSMetaMethod]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSMetaMethod> QQmlJSScope::methods(const QString &name)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope7methodsERK7QString', name,
    )
    return QList[QQmlJSMetaMethod]._cuteOwning(address)

  @overload(str, QQmlSA.MethodType)
  def methods(
      self,
      name: str,
      type: QQmlSA.MethodType,
  ) -> QList[QQmlJSMetaMethod]:
    """
    Calls Qt's 'QList<QQmlJSMetaMethod> QQmlJSScope::methods(const QString
    &name, QQmlJSMetaMethodType type) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#methods

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    type : QQmlSA.MethodType
      Passed on as its number.

    Returns
    -------

    QList[QQmlJSMetaMethod]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSMetaMethod> QQmlJSScope::methods(const QString &name,
    #      QQmlJSMetaMethodType type) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope7methodsERK7QStringN6QQmlSA10MethodTypeE',
        name, type.value,
    )
    return QList[QQmlJSMetaMethod]._cuteOwning(address)

  def ownEnumerations(self) -> QHash[str, QQmlJSMetaEnum]:
    """
    Calls Qt's 'QHash<QString, QQmlJSMetaEnum> QQmlJSScope::ownEnumerations()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownEnumerations

    Returns
    -------

    QHash[str, QQmlJSMetaEnum]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<QString, QQmlJSMetaEnum> QQmlJSScope::ownEnumerations() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope15ownEnumerationsEv',
    )
    from . import QQmlJSMetaEnum
    return QHash[str, QQmlJSMetaEnum]._cuteOwning(address)

  @overload(str)
  def ownEnumeration(self, name: str) -> QQmlJSMetaEnum:
    """
    Calls Qt's 'QQmlJSMetaEnum QQmlJSScope::ownEnumeration(const QString
    &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownEnumeration

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QQmlJSMetaEnum
      A new cute QQmlJSMetaEnum around the copy Qt gave back. Python owns it.
    """
    #  QQmlJSMetaEnum QQmlJSScope::ownEnumeration(const QString &name) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope14ownEnumerationERK7QString', name,
    )
    from . import QQmlJSMetaEnum
    return QQmlJSMetaEnum._cuteOwning(address)

  @overload(str)
  def hasOwnEnumeration(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasOwnEnumeration(const QString &name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasOwnEnumeration

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasOwnEnumeration(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope17hasOwnEnumerationERK7QString', name,
    )

  @overload(str)
  def hasEnumeration(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasEnumeration(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasEnumeration

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasEnumeration(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope14hasEnumerationERK7QString', name,
    )

  @overload(str)
  def hasEnumerationKey(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasEnumerationKey(const QString &name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasEnumerationKey

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasEnumerationKey(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope17hasEnumerationKeyERK7QString', name,
    )

  @overload(str)
  def hasOwnEnumerationKey(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasOwnEnumerationKey(const QString &name)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#hasOwnEnumerationKey

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasOwnEnumerationKey(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope20hasOwnEnumerationKeyERK7QString', name,
    )

  @overload(str)
  def enumeration(self, name: str) -> QQmlJSMetaEnum:
    """
    Calls Qt's 'QQmlJSMetaEnum QQmlJSScope::enumeration(const QString &name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#enumeration

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QQmlJSMetaEnum
      A new cute QQmlJSMetaEnum around the copy Qt gave back. Python owns it.
    """
    #  QQmlJSMetaEnum QQmlJSScope::enumeration(const QString &name) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope11enumerationERK7QString', name,
    )
    from . import QQmlJSMetaEnum
    return QQmlJSMetaEnum._cuteOwning(address)

  def enumerations(self) -> QHash[str, QQmlJSMetaEnum]:
    """
    Calls Qt's 'QHash<QString, QQmlJSMetaEnum> QQmlJSScope::enumerations()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#enumerations

    Returns
    -------

    QHash[str, QQmlJSMetaEnum]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<QString, QQmlJSMetaEnum> QQmlJSScope::enumerations() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope12enumerationsEv')
    from . import QQmlJSMetaEnum
    return QHash[str, QQmlJSMetaEnum]._cuteOwning(address)

  def annotations(self) -> QList[QQmlJSAnnotation]:
    """
    Calls Qt's 'const QList<QQmlJSAnnotation> &QQmlJSScope::annotations()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#annotations

    Returns
    -------

    QList[QQmlJSAnnotation]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  const QList<QQmlJSAnnotation> &QQmlJSScope::annotations() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope11annotationsEv')
    from . import QQmlJSAnnotation
    return QList[QQmlJSAnnotation]._cuteOwning(address)

  def filePath(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::filePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#filePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::filePath() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope8filePathEv')

  def lineNumber(self) -> int:
    """
    Calls Qt's 'quint32 QQmlJSScope::lineNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#lineNumber
    """
    #  quint32 QQmlJSScope::lineNumber() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope10lineNumberEv')

  def resolvedFilePath(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::resolvedFilePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#resolvedFilePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::resolvedFilePath() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope16resolvedFilePathEv')

  def lineNumberInResolvedFile(self) -> int:
    """
    Calls Qt's 'quint32 QQmlJSScope::lineNumberInResolvedFile() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#lineNumberInResolvedFile
    """
    #  quint32 QQmlJSScope::lineNumberInResolvedFile() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope24lineNumberInResolvedFileEv',
    )

  def internalName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::internalName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#internalName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::internalName() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope12internalNameEv')

  def augmentedInternalName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::augmentedInternalName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#augmentedInternalName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::augmentedInternalName() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope21augmentedInternalNameEv',
    )

  def componentRootStatus(self) -> IsComponentRoot:
    """
    Calls Qt's 'IsComponentRoot QQmlJSScope::componentRootStatus() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#componentRootStatus

    Returns
    -------

    IsComponentRoot
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'IsComponentRoot(number)'
      gives.
    """
    #  IsComponentRoot QQmlJSScope::componentRootStatus() const
    return QQmlJSScope.IsComponentRoot(self.uglySide.call(
        'ritual_ZNK11QQmlJSScope19componentRootStatusEv',
    ))

  def aliases(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSScope::aliases() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#aliases

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSScope::aliases() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope7aliasesEv')
    return QStringList._cuteOwning(address)

  def interfaceNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSScope::interfaceNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#interfaceNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSScope::interfaceNames() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope14interfaceNamesEv')
    return QStringList._cuteOwning(address)

  @overload(str)
  def hasInterface(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasInterface(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasInterface

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasInterface(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope12hasInterfaceERK7QString', name,
    )

  @overload(str)
  def hasOwnInterface(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasOwnInterface(const QString &name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasOwnInterface

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasOwnInterface(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope15hasOwnInterfaceERK7QString', name,
    )

  def ownDeferredNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSScope::ownDeferredNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownDeferredNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSScope::ownDeferredNames() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope16ownDeferredNamesEv',
    )
    return QStringList._cuteOwning(address)

  def ownImmediateNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSScope::ownImmediateNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownImmediateNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSScope::ownImmediateNames() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope17ownImmediateNamesEv',
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def isNameDeferred(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isNameDeferred(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isNameDeferred

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::isNameDeferred(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope14isNameDeferredERK7QString', name,
    )

  def baseTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::baseTypeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#baseTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::baseTypeName() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope12baseTypeNameEv')

  def baseTypeRevision(self) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlJSScope::baseTypeRevision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#baseTypeRevision

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlJSScope::baseTypeRevision() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope16baseTypeRevisionEv',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  def moduleName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::moduleName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#moduleName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::moduleName() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope10moduleNameEv')

  def ownModuleName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::ownModuleName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownModuleName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::ownModuleName() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope13ownModuleNameEv')

  def baseTypeError(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::baseTypeError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#baseTypeError

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::baseTypeError() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope13baseTypeErrorEv')

  def ownProperties(self) -> QHash[str, QQmlJSMetaProperty]:
    """
    Calls Qt's 'QHash<QString, QQmlJSMetaProperty>
    QQmlJSScope::ownProperties() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownProperties

    Returns
    -------

    QHash[str, QQmlJSMetaProperty]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<QString, QQmlJSMetaProperty> QQmlJSScope::ownProperties() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope13ownPropertiesEv')
    from . import QQmlJSMetaProperty
    return QHash[str, QQmlJSMetaProperty]._cuteOwning(address)

  @overload(str)
  def ownProperty(self, name: str) -> QQmlJSMetaProperty:
    """
    Calls Qt's 'QQmlJSMetaProperty QQmlJSScope::ownProperty(const QString
    &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QQmlJSMetaProperty
      A new cute QQmlJSMetaProperty around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlJSMetaProperty QQmlJSScope::ownProperty(const QString &name) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope11ownPropertyERK7QString', name,
    )
    from . import QQmlJSMetaProperty
    return QQmlJSMetaProperty._cuteOwning(address)

  @overload(str)
  def hasOwnProperty(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasOwnProperty(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasOwnProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasOwnProperty(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope14hasOwnPropertyERK7QString', name,
    )

  @overload(str)
  def hasProperty(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasProperty(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasProperty

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasProperty(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope11hasPropertyERK7QString', name,
    )

  @overload(str)
  def property(self, name: str) -> QQmlJSMetaProperty:
    """
    Calls Qt's 'QQmlJSMetaProperty QQmlJSScope::property(const QString &name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#property

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QQmlJSMetaProperty
      A new cute QQmlJSMetaProperty around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlJSMetaProperty QQmlJSScope::property(const QString &name) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope8propertyERK7QString', name,
    )
    from . import QQmlJSMetaProperty
    return QQmlJSMetaProperty._cuteOwning(address)

  def properties(self) -> QHash[str, QQmlJSMetaProperty]:
    """
    Calls Qt's 'QHash<QString, QQmlJSMetaProperty> QQmlJSScope::properties()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#properties

    Returns
    -------

    QHash[str, QQmlJSMetaProperty]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<QString, QQmlJSMetaProperty> QQmlJSScope::properties() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope10propertiesEv')
    from . import QQmlJSMetaProperty
    return QHash[str, QQmlJSMetaProperty]._cuteOwning(address)

  @overload(str)
  def isPropertyRequired(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isPropertyRequired(const QString &name)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#isPropertyRequired

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::isPropertyRequired(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope18isPropertyRequiredERK7QString', name,
    )

  @overload(str)
  def isPropertyLocallyRequired(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isPropertyLocallyRequired(const QString
    &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#isPropertyLocallyRequired

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::isPropertyLocallyRequired(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope25isPropertyLocallyRequiredERK7QString',
        name,
    )

  def ownPropertyBindings(
      self,
  ) -> QMultiHash[str, QQmlJSMetaPropertyBinding]:
    """
    Calls Qt's 'QMultiHash<QString, QQmlJSMetaPropertyBinding>
    QQmlJSScope::ownPropertyBindings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#ownPropertyBindings

    Returns
    -------

    QMultiHash[str, QQmlJSMetaPropertyBinding]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMultiHash<QString, QQmlJSMetaPropertyBinding>
    #      QQmlJSScope::ownPropertyBindings() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope19ownPropertyBindingsEv',
    )
    from . import QQmlJSMetaPropertyBinding
    return QMultiHash[str, QQmlJSMetaPropertyBinding]._cuteOwning(address)

  def ownPropertyBindingsInQmlIROrder(
      self,
  ) -> QList[QQmlJSMetaPropertyBinding]:
    """
    Calls Qt's 'QList<QQmlJSMetaPropertyBinding>
    QQmlJSScope::ownPropertyBindingsInQmlIROrder() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#ownPropertyBindingsInQmlIROrder

    Returns
    -------

    QList[QQmlJSMetaPropertyBinding]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSMetaPropertyBinding>
    #      QQmlJSScope::ownPropertyBindingsInQmlIROrder() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope31ownPropertyBindingsInQmlIROrderEv',
    )
    from . import QQmlJSMetaPropertyBinding
    return QList[QQmlJSMetaPropertyBinding]._cuteOwning(address)

  @overload(str)
  def hasOwnPropertyBindings(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasOwnPropertyBindings(const QString &name)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#hasOwnPropertyBindings

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasOwnPropertyBindings(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope22hasOwnPropertyBindingsERK7QString', name,
    )

  @overload(str)
  def hasPropertyBindings(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasPropertyBindings(const QString &name)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#hasPropertyBindings

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSScope::hasPropertyBindings(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope19hasPropertyBindingsERK7QString', name,
    )

  @overload(str)
  def propertyBindings(self, name: str) -> QList[QQmlJSMetaPropertyBinding]:
    """
    Calls Qt's 'QList<QQmlJSMetaPropertyBinding>
    QQmlJSScope::propertyBindings(const QString &name) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#propertyBindings

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[QQmlJSMetaPropertyBinding]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJSMetaPropertyBinding> QQmlJSScope::propertyBindings(const
    #      QString &name) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope16propertyBindingsERK7QString', name,
    )
    from . import QQmlJSMetaPropertyBinding
    return QList[QQmlJSMetaPropertyBinding]._cuteOwning(address)

  def isResolved(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isResolved() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isResolved
    """
    #  bool QQmlJSScope::isResolved() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope10isResolvedEv')

  def isFullyResolved(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isFullyResolved() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isFullyResolved
    """
    #  bool QQmlJSScope::isFullyResolved() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope15isFullyResolvedEv')

  def ownDefaultPropertyName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::ownDefaultPropertyName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#ownDefaultPropertyName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::ownDefaultPropertyName() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope22ownDefaultPropertyNameEv',
    )

  def defaultPropertyName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::defaultPropertyName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#defaultPropertyName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::defaultPropertyName() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope19defaultPropertyNameEv',
    )

  def ownParentPropertyName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::ownParentPropertyName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#ownParentPropertyName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::ownParentPropertyName() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope21ownParentPropertyNameEv',
    )

  def parentPropertyName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::parentPropertyName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#parentPropertyName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::parentPropertyName() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope18parentPropertyNameEv',
    )

  def ownAttachedTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::ownAttachedTypeName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#ownAttachedTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::ownAttachedTypeName() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope19ownAttachedTypeNameEv',
    )

  def attachedTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::attachedTypeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#attachedTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::attachedTypeName() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope16attachedTypeNameEv')

  def extensionTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::extensionTypeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#extensionTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::extensionTypeName() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope17extensionTypeNameEv')

  def extensionType(self) -> AnnotatedScope:
    """
    Calls Qt's 'AnnotatedScope QQmlJSScope::extensionType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#extensionType

    Returns
    -------

    AnnotatedScope
      A new cute QQmlJSScope::AnnotatedScope around the copy Qt gave back.
      Python owns it.
    """
    #  AnnotatedScope QQmlJSScope::extensionType() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope13extensionTypeEv')
    return QQmlJSScope.AnnotatedScope._cuteOwning(address)

  def elementTypeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSScope::elementTypeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#elementTypeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSScope::elementTypeName() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope15elementTypeNameEv')

  @overload(QQmlJSMetaMethod.RelativeFunctionIndex)
  def ownRuntimeFunctionIndex(
      self,
      index: QQmlJSMetaMethod.RelativeFunctionIndex,
  ) -> QQmlJSMetaMethod.AbsoluteFunctionIndex:
    """
    Calls Qt's 'QQmlJSMetaMethod::AbsoluteFunctionIndex
    QQmlJSScope::ownRuntimeFunctionIndex(QQmlJSMetaMethod::
    RelativeFunctionIndex index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#ownRuntimeFunctionIndex

    Parameters
    ----------

    index : QQmlJSMetaMethod.RelativeFunctionIndex
      Passed on as its number.

    Returns
    -------

    QQmlJSMetaMethod.AbsoluteFunctionIndex
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlJSMetaMethod.AbsoluteFunctionIndex(number)' gives.
    """
    #  QQmlJSMetaMethod::AbsoluteFunctionIndex
    #      QQmlJSScope::ownRuntimeFunctionIndex(QQmlJSMetaMethod::
    #      RelativeFunctionIndex index) const
    return QQmlJSMetaMethod.AbsoluteFunctionIndex(self.uglySide.call(
        'ritual_ZNK11QQmlJSScope23ownRuntimeFunctionIndexEN16QQmlJSMetaMeth'
        'od21RelativeFunctionIndexE',
        index.value,
    ))

  def isComposite(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isComposite() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isComposite
    """
    #  bool QQmlJSScope::isComposite() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope11isCompositeEv')

  def isJavaScriptBuiltin(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isJavaScriptBuiltin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#isJavaScriptBuiltin
    """
    #  bool QQmlJSScope::isJavaScriptBuiltin() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope19isJavaScriptBuiltinEv',
    )

  def isOpaqueType(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isOpaqueType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isOpaqueType
    """
    #  bool QQmlJSScope::isOpaqueType() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope12isOpaqueTypeEv')

  def isScript(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isScript() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isScript
    """
    #  bool QQmlJSScope::isScript() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope8isScriptEv')

  def hasCustomParser(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasCustomParser() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasCustomParser
    """
    #  bool QQmlJSScope::hasCustomParser() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope15hasCustomParserEv')

  def isArrayScope(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isArrayScope() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isArrayScope
    """
    #  bool QQmlJSScope::isArrayScope() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope12isArrayScopeEv')

  def isInlineComponent(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isInlineComponent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isInlineComponent
    """
    #  bool QQmlJSScope::isInlineComponent() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope17isInlineComponentEv')

  def isWrappedInImplicitComponent(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isWrappedInImplicitComponent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#isWrappedInImplicitComponent
    """
    #  bool QQmlJSScope::isWrappedInImplicitComponent() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope28isWrappedInImplicitComponentEv',
    )

  def isAssignedToUnknownProperty(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isAssignedToUnknownProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#isAssignedToUnknownProperty
    """
    #  bool QQmlJSScope::isAssignedToUnknownProperty() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope27isAssignedToUnknownPropertyEv',
    )

  def extensionIsJavaScript(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::extensionIsJavaScript() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#extensionIsJavaScript
    """
    #  bool QQmlJSScope::extensionIsJavaScript() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope21extensionIsJavaScriptEv',
    )

  def extensionIsNamespace(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::extensionIsNamespace() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#extensionIsNamespace
    """
    #  bool QQmlJSScope::extensionIsNamespace() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope20extensionIsNamespaceEv',
    )

  def isListProperty(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isListProperty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isListProperty
    """
    #  bool QQmlJSScope::isListProperty() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope14isListPropertyEv')

  def isSingleton(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isSingleton() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isSingleton
    """
    #  bool QQmlJSScope::isSingleton() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope11isSingletonEv')

  def enforcesScopedEnums(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::enforcesScopedEnums() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#enforcesScopedEnums
    """
    #  bool QQmlJSScope::enforcesScopedEnums() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope19enforcesScopedEnumsEv',
    )

  def isCreatable(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isCreatable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isCreatable
    """
    #  bool QQmlJSScope::isCreatable() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope11isCreatableEv')

  def isStructured(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isStructured() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isStructured
    """
    #  bool QQmlJSScope::isStructured() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope12isStructuredEv')

  def isFileRootComponent(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isFileRootComponent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#isFileRootComponent
    """
    #  bool QQmlJSScope::isFileRootComponent() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope19isFileRootComponentEv',
    )

  def isSelfExtension(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isSelfExtension() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isSelfExtension
    """
    #  bool QQmlJSScope::isSelfExtension() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope15isSelfExtensionEv')

  def accessSemantics(self) -> QQmlSA.AccessSemantics:
    """
    Calls Qt's 'AccessSemantics QQmlJSScope::accessSemantics() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#accessSemantics

    Returns
    -------

    QQmlSA.AccessSemantics
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.AccessSemantics(number)' gives.
    """
    #  AccessSemantics QQmlJSScope::accessSemantics() const
    return QQmlSA.AccessSemantics(self.uglySide.call(
        'ritual_ZNK11QQmlJSScope15accessSemanticsEv',
    ))

  def isReferenceType(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isReferenceType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isReferenceType
    """
    #  bool QQmlJSScope::isReferenceType() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope15isReferenceTypeEv')

  def isValueType(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isValueType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#isValueType
    """
    #  bool QQmlJSScope::isValueType() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope11isValueTypeEv')

  @overload(str)
  def jsIdentifier(self, id: str) -> Optional[JavaScriptIdentifier]:
    """
    Calls Qt's 'std::optional<JavaScriptIdentifier>
    QQmlJSScope::jsIdentifier(const QString &id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#jsIdentifier

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[JavaScriptIdentifier]
      A new cute QQmlJSScope::JavaScriptIdentifier around the copy Qt gave
      back. Python owns it. None where Qt gave back none.
    """
    #  std::optional<JavaScriptIdentifier> QQmlJSScope::jsIdentifier(const
    #      QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope12jsIdentifierERK7QString', id,
    )
    if address is None:
      return None
    return QQmlJSScope.JavaScriptIdentifier._cuteOwning(address)

  @overload(str)
  def ownJSIdentifier(self, id: str) -> Optional[JavaScriptIdentifier]:
    """
    Calls Qt's 'std::optional<JavaScriptIdentifier>
    QQmlJSScope::ownJSIdentifier(const QString &id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#ownJSIdentifier

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[JavaScriptIdentifier]
      A new cute QQmlJSScope::JavaScriptIdentifier around the copy Qt gave
      back. Python owns it. None where Qt gave back none.
    """
    #  std::optional<JavaScriptIdentifier> QQmlJSScope::ownJSIdentifier(const
    #      QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope15ownJSIdentifierERK7QString', id,
    )
    if address is None:
      return None
    return QQmlJSScope.JavaScriptIdentifier._cuteOwning(address)

  def sourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation QQmlJSScope::sourceLocation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#sourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation QQmlJSScope::sourceLocation() const
    address = self.uglySide.call('ritual_ZNK11QQmlJSScope14sourceLocationEv')
    return QQmlJS.SourceLocation._cuteOwning(address)

  def idSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation QQmlJSScope::idSourceLocation()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#idSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation QQmlJSScope::idSourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlJSScope16idSourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def isInCustomParserParent(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::isInCustomParserParent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#isInCustomParserParent
    """
    #  bool QQmlJSScope::isInCustomParserParent() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope22isInCustomParserParentEv',
    )

  def hasEnforcesScopedEnumsFlag(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasEnforcesScopedEnumsFlag() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#hasEnforcesScopedEnumsFlag
    """
    #  bool QQmlJSScope::hasEnforcesScopedEnumsFlag() const
    return self.uglySide.call(
        'ritual_ZNK11QQmlJSScope26hasEnforcesScopedEnumsFlagEv',
    )

  def hasCreatableFlag(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasCreatableFlag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasCreatableFlag
    """
    #  bool QQmlJSScope::hasCreatableFlag() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope16hasCreatableFlagEv')

  def hasStructuredFlag(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSScope::hasStructuredFlag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#hasStructuredFlag
    """
    #  bool QQmlJSScope::hasStructuredFlag() const
    return self.uglySide.call('ritual_ZNK11QQmlJSScope17hasStructuredFlagEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_methods.SET
  def _setM_methods(self, value: QMultiHash[str, QQmlJSMetaMethod]) -> None:
    """
    Writes Qt's data member 'QMultiHash<QString, QQmlJSMetaMethod>
    QQmlJSScope::m_methods'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMultiHash[str, QQmlJSMetaMethod](value)
    if not isinstance(value, QMultiHash[str, QQmlJSMetaMethod]):
      raise TypeException(
          'm_methods', value, QMultiHash[str, QQmlJSMetaMethod])
    #  writes the data member QMultiHash<QString, QQmlJSMetaMethod>
    #      QQmlJSScope::m_methods
    self.uglySide.call(
        'ritual_set_11QQmlJSScope9m_methods', self._valueOf(value),
    )

  @m_properties.SET
  def _setM_properties(self, value: QHash[str, QQmlJSMetaProperty]) -> None:
    """
    Writes Qt's data member 'QHash<QString, QQmlJSMetaProperty>
    QQmlJSScope::m_properties'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQmlJSMetaProperty
    if isinstance(value, (list, tuple)):
      value = QHash[str, QQmlJSMetaProperty](value)
    if not isinstance(value, QHash[str, QQmlJSMetaProperty]):
      raise TypeException(
          'm_properties', value, QHash[str, QQmlJSMetaProperty])
    #  writes the data member QHash<QString, QQmlJSMetaProperty>
    #      QQmlJSScope::m_properties
    self.uglySide.call(
        'ritual_set_11QQmlJSScope12m_properties', self._valueOf(value),
    )

  @m_propertyBindings.SET
  def _setM_propertyBindings(
      self,
      value: QMultiHash[str, QQmlJSMetaPropertyBinding],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<QString, QQmlJSMetaPropertyBinding>
    QQmlJSScope::m_propertyBindings'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSMetaPropertyBinding
    if isinstance(value, (list, tuple)):
      value = QMultiHash[str, QQmlJSMetaPropertyBinding](value)
    if not isinstance(value, QMultiHash[str, QQmlJSMetaPropertyBinding]):
      raise TypeException(
          'm_propertyBindings', value, QMultiHash[str, QQmlJSMetaPropertyBinding])
    #  writes the data member QMultiHash<QString, QQmlJSMetaPropertyBinding>
    #      QQmlJSScope::m_propertyBindings
    self.uglySide.call(
        'ritual_set_11QQmlJSScope18m_propertyBindings', self._valueOf(value),
    )

  @m_propertyBindingsArray.SET
  def _setM_propertyBindingsArray(
      self,
      value: QList[QmlIRCompatibilityBindingData],
  ) -> None:
    """
    Writes Qt's data member
    'QList<QQmlJSScope::QmlIRCompatibilityBindingData>
    QQmlJSScope::m_propertyBindingsArray'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSScope.QmlIRCompatibilityBindingData](value)
    if not isinstance(value, QList[QQmlJSScope.QmlIRCompatibilityBindingData]):
      raise TypeException(
          'm_propertyBindingsArray', value, QList[QQmlJSScope.QmlIRCompatibilityBindingData])
    #  writes the data member QList<QmlIRCompatibilityBindingData>
    #      QQmlJSScope::m_propertyBindingsArray
    self.uglySide.call(
        'ritual_set_11QQmlJSScope23m_propertyBindingsArray',
        self._valueOf(value),
    )

  @m_runtimeFunctionIndices.SET
  def _setM_runtimeFunctionIndices(
      self,
      value: QList[QQmlJSMetaMethod.AbsoluteFunctionIndex],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>
    QQmlJSScope::m_runtimeFunctionIndices'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSMetaMethod.AbsoluteFunctionIndex](value)
    if not isinstance(value, QList[QQmlJSMetaMethod.AbsoluteFunctionIndex]):
      raise TypeException(
          'm_runtimeFunctionIndices', value, QList[QQmlJSMetaMethod.AbsoluteFunctionIndex])
    #  writes the data member QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>
    #      QQmlJSScope::m_runtimeFunctionIndices
    self.uglySide.call(
        'ritual_set_11QQmlJSScope24m_runtimeFunctionIndices',
        self._valueOf(value),
    )

  @m_enumerations.SET
  def _setM_enumerations(self, value: QHash[str, QQmlJSMetaEnum]) -> None:
    """
    Writes Qt's data member 'QHash<QString, QQmlJSMetaEnum>
    QQmlJSScope::m_enumerations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSMetaEnum
    if isinstance(value, (list, tuple)):
      value = QHash[str, QQmlJSMetaEnum](value)
    if not isinstance(value, QHash[str, QQmlJSMetaEnum]):
      raise TypeException(
          'm_enumerations', value, QHash[str, QQmlJSMetaEnum])
    #  writes the data member QHash<QString, QQmlJSMetaEnum>
    #      QQmlJSScope::m_enumerations
    self.uglySide.call(
        'ritual_set_11QQmlJSScope14m_enumerations', self._valueOf(value),
    )

  @m_annotations.SET
  def _setM_annotations(self, value: QList[QQmlJSAnnotation]) -> None:
    """
    Writes Qt's data member 'QList<QQmlJSAnnotation>
    QQmlJSScope::m_annotations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSAnnotation
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJSAnnotation](value)
    if not isinstance(value, QList[QQmlJSAnnotation]):
      raise TypeException('m_annotations', value, QList[QQmlJSAnnotation])
    #  writes the data member QList<QQmlJSAnnotation>
    #      QQmlJSScope::m_annotations
    self.uglySide.call(
        'ritual_set_11QQmlJSScope13m_annotations', self._valueOf(value),
    )

  @m_filePath.SET
  def _setM_filePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_filePath'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_filePath', value, str)
    #  writes the data member QString QQmlJSScope::m_filePath
    self.uglySide.call('ritual_set_11QQmlJSScope10m_filePath', value)

  @m_resolvedFilePath.SET
  def _setM_resolvedFilePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_resolvedFilePath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_resolvedFilePath', value, str)
    #  writes the data member QString QQmlJSScope::m_resolvedFilePath
    self.uglySide.call('ritual_set_11QQmlJSScope18m_resolvedFilePath', value)

  @m_internalName.SET
  def _setM_internalName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_internalName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_internalName', value, str)
    #  writes the data member QString QQmlJSScope::m_internalName
    self.uglySide.call('ritual_set_11QQmlJSScope14m_internalName', value)

  @m_baseTypeNameOrError.SET
  def _setM_baseTypeNameOrError(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_baseTypeNameOrError'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_baseTypeNameOrError', value, str)
    #  writes the data member QString QQmlJSScope::m_baseTypeNameOrError
    self.uglySide.call(
        'ritual_set_11QQmlJSScope21m_baseTypeNameOrError', value,
    )

  @m_scopeType.SET
  def _setM_scopeType(self, value: QQmlSA.ScopeType) -> None:
    """
    Writes Qt's data member 'QQmlJSScope::ScopeType
    QQmlJSScope::m_scopeType'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQmlSA.ScopeType):
      raise TypeException('m_scopeType', value, QQmlSA.ScopeType)
    #  writes the data member ScopeType QQmlJSScope::m_scopeType
    self.uglySide.call('ritual_set_11QQmlJSScope11m_scopeType', value.value)

  @m_aliases.SET
  def _setM_aliases(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJSScope::m_aliases'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_aliases', value, QStringList)
    #  writes the data member QStringList QQmlJSScope::m_aliases
    self.uglySide.call(
        'ritual_set_11QQmlJSScope9m_aliases', self._valueOf(value),
    )

  @m_interfaceNames.SET
  def _setM_interfaceNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJSScope::m_interfaceNames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_interfaceNames', value, QStringList)
    #  writes the data member QStringList QQmlJSScope::m_interfaceNames
    self.uglySide.call(
        'ritual_set_11QQmlJSScope16m_interfaceNames', self._valueOf(value),
    )

  @m_ownDeferredNames.SET
  def _setM_ownDeferredNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJSScope::m_ownDeferredNames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_ownDeferredNames', value, QStringList)
    #  writes the data member QStringList QQmlJSScope::m_ownDeferredNames
    self.uglySide.call(
        'ritual_set_11QQmlJSScope18m_ownDeferredNames', self._valueOf(value),
    )

  @m_ownImmediateNames.SET
  def _setM_ownImmediateNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJSScope::m_ownImmediateNames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_ownImmediateNames', value, QStringList)
    #  writes the data member QStringList QQmlJSScope::m_ownImmediateNames
    self.uglySide.call(
        'ritual_set_11QQmlJSScope19m_ownImmediateNames',
        self._valueOf(value),
    )

  @m_defaultPropertyName.SET
  def _setM_defaultPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_defaultPropertyName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_defaultPropertyName', value, str)
    #  writes the data member QString QQmlJSScope::m_defaultPropertyName
    self.uglySide.call(
        'ritual_set_11QQmlJSScope21m_defaultPropertyName', value,
    )

  @m_parentPropertyName.SET
  def _setM_parentPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_parentPropertyName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_parentPropertyName', value, str)
    #  writes the data member QString QQmlJSScope::m_parentPropertyName
    self.uglySide.call(
        'ritual_set_11QQmlJSScope20m_parentPropertyName', value,
    )

  @m_attachedTypeName.SET
  def _setM_attachedTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_attachedTypeName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attachedTypeName', value, str)
    #  writes the data member QString QQmlJSScope::m_attachedTypeName
    self.uglySide.call('ritual_set_11QQmlJSScope18m_attachedTypeName', value)

  @m_requiredPropertyNames.SET
  def _setM_requiredPropertyNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QQmlJSScope::m_requiredPropertyNames'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_requiredPropertyNames', value, QStringList)
    #  writes the data member QStringList
    #      QQmlJSScope::m_requiredPropertyNames
    self.uglySide.call(
        'ritual_set_11QQmlJSScope23m_requiredPropertyNames',
        self._valueOf(value),
    )

  @m_elementTypeName.SET
  def _setM_elementTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_elementTypeName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_elementTypeName', value, str)
    #  writes the data member QString QQmlJSScope::m_elementTypeName
    self.uglySide.call('ritual_set_11QQmlJSScope17m_elementTypeName', value)

  @m_extensionTypeName.SET
  def _setM_extensionTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_extensionTypeName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_extensionTypeName', value, str)
    #  writes the data member QString QQmlJSScope::m_extensionTypeName
    self.uglySide.call(
        'ritual_set_11QQmlJSScope19m_extensionTypeName', value,
    )

  @m_flags.SET
  def _setM_flags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QQmlJSScope::Flags QQmlJSScope::m_flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJSScope.Flags):
      raise TypeException('m_flags', value, QQmlJSScope.Flags)
    #  writes the data member Flags QQmlJSScope::m_flags
    self.uglySide.call('ritual_set_11QQmlJSScope7m_flags', value.value)

  @m_semantics.SET
  def _setM_semantics(self, value: QQmlSA.AccessSemantics) -> None:
    """
    Writes Qt's data member 'QQmlJSScope::AccessSemantics
    QQmlJSScope::m_semantics'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQmlSA.AccessSemantics):
      raise TypeException('m_semantics', value, QQmlSA.AccessSemantics)
    #  writes the data member AccessSemantics QQmlJSScope::m_semantics
    self.uglySide.call('ritual_set_11QQmlJSScope11m_semantics', value.value)

  @m_sourceLocation.SET
  def _setM_sourceLocation(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJSScope::m_sourceLocation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_sourceLocation', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QQmlJSScope::m_sourceLocation
    self.uglySide.call(
        'ritual_set_11QQmlJSScope16m_sourceLocation', self._valueOf(value),
    )

  @m_idSourceLocation.SET
  def _setM_idSourceLocation(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJSScope::m_idSourceLocation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('m_idSourceLocation', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QQmlJSScope::m_idSourceLocation
    self.uglySide.call(
        'ritual_set_11QQmlJSScope18m_idSourceLocation', self._valueOf(value),
    )

  @m_moduleName.SET
  def _setM_moduleName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSScope::m_moduleName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_moduleName', value, str)
    #  writes the data member QString QQmlJSScope::m_moduleName
    self.uglySide.call('ritual_set_11QQmlJSScope12m_moduleName', value)

  @m_lineNumberInResolvedFile.SET
  def _setM_lineNumberInResolvedFile(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQmlJSScope::m_lineNumberInResolvedFile'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lineNumberInResolvedFile', value, int)
    #  writes the data member quint32 QQmlJSScope::m_lineNumberInResolvedFile
    self.uglySide.call(
        'ritual_set_11QQmlJSScope26m_lineNumberInResolvedFile', value,
    )

  @overload(QQmlSA.ScopeType)
  def setScopeType(self, type: QQmlSA.ScopeType) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setScopeType(ScopeType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setScopeType

    Parameters
    ----------

    type : QQmlSA.ScopeType
      Passed on as its number.
    """
    #  void QQmlJSScope::setScopeType(ScopeType type)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope12setScopeTypeEN6QQmlSA9ScopeTypeE',
        type.value,
    )

  @overload(QList[QQmlJSAnnotation])
  def setAnnotations(self, annotations: QList[QQmlJSAnnotation]) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setAnnotations(const
    QList<QQmlJSAnnotation> &annotations)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setAnnotations

    Parameters
    ----------

    annotations : QList[QQmlJSAnnotation]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSScope::setAnnotations(const QList<QQmlJSAnnotation>
    #      &annotations)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope14setAnnotationsERK5QListI16QQmlJSAnnotation'
        'E',
        self._valueOf(annotations),
    )

  @overload(str)
  def setFilePath(self, file: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setFilePath(const QString &file)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setFilePath

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setFilePath(const QString &file)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope11setFilePathERK7QString', file,
    )

  @overload(int)
  def setLineNumber(self, lineNumber: int) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setLineNumber(quint32 lineNumber)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setLineNumber

    Parameters
    ----------

    lineNumber : int
      Passed on as it is.
    """
    #  void QQmlJSScope::setLineNumber(quint32 lineNumber)
    self.uglySide.call('ritual_ZN11QQmlJSScope13setLineNumberEj', lineNumber)

  @overload(str)
  def setResolvedFilePath(self, file: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setResolvedFilePath(const QString &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setResolvedFilePath

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setResolvedFilePath(const QString &file)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope19setResolvedFilePathERK7QString', file,
    )

  @overload(int)
  def setLineNumberInResolvedFile(self, lineNumber: int) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setLineNumberInResolvedFile(quint32
    lineNumber)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setLineNumberInResolvedFile

    Parameters
    ----------

    lineNumber : int
      Passed on as it is.
    """
    #  void QQmlJSScope::setLineNumberInResolvedFile(quint32 lineNumber)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope27setLineNumberInResolvedFileEj', lineNumber,
    )

  @overload(str)
  def setInternalName(self, internalName: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setInternalName(const QString
    &internalName)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setInternalName

    Parameters
    ----------

    internalName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setInternalName(const QString &internalName)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope15setInternalNameERK7QString', internalName,
    )

  @overload(QStringList)
  def setAliases(self, aliases: QStringList) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setAliases(const QStringList &aliases)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setAliases

    Parameters
    ----------

    aliases : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSScope::setAliases(const QStringList &aliases)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope10setAliasesERK5QListI7QStringE',
        self._valueOf(aliases),
    )

  @overload(QStringList)
  def setInterfaceNames(self, interfaces: QStringList) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setInterfaceNames(const QStringList
    &interfaces)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setInterfaceNames

    Parameters
    ----------

    interfaces : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSScope::setInterfaceNames(const QStringList &interfaces)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope17setInterfaceNamesERK5QListI7QStringE',
        self._valueOf(interfaces),
    )

  @overload(QStringList)
  def setOwnDeferredNames(self, names: QStringList) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setOwnDeferredNames(const QStringList
    &names)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setOwnDeferredNames

    Parameters
    ----------

    names : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSScope::setOwnDeferredNames(const QStringList &names)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope19setOwnDeferredNamesERK5QListI7QStringE',
        self._valueOf(names),
    )

  @overload(QStringList)
  def setOwnImmediateNames(self, names: QStringList) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setOwnImmediateNames(const QStringList
    &names)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setOwnImmediateNames

    Parameters
    ----------

    names : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSScope::setOwnImmediateNames(const QStringList &names)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope20setOwnImmediateNamesERK5QListI7QStringE',
        self._valueOf(names),
    )

  @overload(str)
  def setBaseTypeName(self, baseTypeName: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setBaseTypeName(const QString
    &baseTypeName)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setBaseTypeName

    Parameters
    ----------

    baseTypeName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setBaseTypeName(const QString &baseTypeName)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope15setBaseTypeNameERK7QString', baseTypeName,
    )

  @overload(str)
  def setOwnModuleName(self, moduleName: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setOwnModuleName(const QString
    &moduleName)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setOwnModuleName

    Parameters
    ----------

    moduleName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setOwnModuleName(const QString &moduleName)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope16setOwnModuleNameERK7QString', moduleName,
    )

  @overload(str)
  def setBaseTypeError(self, baseTypeError: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setBaseTypeError(const QString
    &baseTypeError)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setBaseTypeError

    Parameters
    ----------

    baseTypeError : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setBaseTypeError(const QString &baseTypeError)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope16setBaseTypeErrorERK7QString', baseTypeError,
    )

  @overload(str, bool)
  def setPropertyLocallyRequired(self, name: str, isRequired: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setPropertyLocallyRequired(const QString
    &name, bool isRequired)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setPropertyLocallyRequired

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    isRequired : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setPropertyLocallyRequired(const QString &name, bool
    #      isRequired)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope26setPropertyLocallyRequiredERK7QStringb',
        name, isRequired,
    )

  @overload(str)
  def setOwnDefaultPropertyName(self, name: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setOwnDefaultPropertyName(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setOwnDefaultPropertyName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setOwnDefaultPropertyName(const QString &name)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope25setOwnDefaultPropertyNameERK7QString', name,
    )

  @overload(str)
  def setOwnParentPropertyName(self, name: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setOwnParentPropertyName(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setOwnParentPropertyName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setOwnParentPropertyName(const QString &name)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope24setOwnParentPropertyNameERK7QString', name,
    )

  @overload(str)
  def setOwnAttachedTypeName(self, name: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setOwnAttachedTypeName(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setOwnAttachedTypeName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setOwnAttachedTypeName(const QString &name)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope22setOwnAttachedTypeNameERK7QString', name,
    )

  @overload(str)
  def setExtensionTypeName(self, name: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setExtensionTypeName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setExtensionTypeName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setExtensionTypeName(const QString &name)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope20setExtensionTypeNameERK7QString', name,
    )

  @overload(str)
  def setElementTypeName(self, name: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setElementTypeName(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setElementTypeName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setElementTypeName(const QString &name)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope18setElementTypeNameERK7QString', name,
    )

  @overload(bool)
  def setIsComposite(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsComposite(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setIsComposite

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsComposite(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope14setIsCompositeEb', v)

  @overload(bool)
  def setIsJavaScriptBuiltin(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsJavaScriptBuiltin(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setIsJavaScriptBuiltin

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsJavaScriptBuiltin(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope22setIsJavaScriptBuiltinEb', v)

  @overload(bool)
  def setIsTypeOpaque(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsTypeOpaque(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setIsTypeOpaque

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsTypeOpaque(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope15setIsTypeOpaqueEb', v)

  @overload(bool)
  def setIsScript(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsScript(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setIsScript

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsScript(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope11setIsScriptEb', v)

  @overload(bool)
  def setHasCustomParser(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setHasCustomParser(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setHasCustomParser

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setHasCustomParser(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope18setHasCustomParserEb', v)

  @overload(bool)
  def setIsArrayScope(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsArrayScope(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setIsArrayScope

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsArrayScope(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope15setIsArrayScopeEb', v)

  @overload(bool)
  def setIsInlineComponent(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsInlineComponent(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setIsInlineComponent

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsInlineComponent(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope20setIsInlineComponentEb', v)

  @overload(bool)
  def setIsWrappedInImplicitComponent(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsWrappedInImplicitComponent(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setIsWrappedInImplicitComponent

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsWrappedInImplicitComponent(bool v)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope31setIsWrappedInImplicitComponentEb', v,
    )

  @overload(bool)
  def setAssignedToUnknownProperty(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setAssignedToUnknownProperty(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setAssignedToUnknownProperty

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setAssignedToUnknownProperty(bool v)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope28setAssignedToUnknownPropertyEb', v,
    )

  @overload(bool)
  def setExtensionIsJavaScript(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setExtensionIsJavaScript(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setExtensionIsJavaScript

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setExtensionIsJavaScript(bool v)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope24setExtensionIsJavaScriptEb', v,
    )

  @overload(bool)
  def setExtensionIsNamespace(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setExtensionIsNamespace(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setExtensionIsNamespace

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setExtensionIsNamespace(bool v)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope23setExtensionIsNamespaceEb', v,
    )

  @overload(bool)
  def setIsListProperty(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsListProperty(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setIsListProperty

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsListProperty(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope17setIsListPropertyEb', v)

  @overload(bool)
  def setIsSingleton(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsSingleton(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setIsSingleton

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsSingleton(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope14setIsSingletonEb', v)

  @overload(bool)
  def setEnforcesScopedEnumsFlag(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setEnforcesScopedEnumsFlag(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setEnforcesScopedEnumsFlag

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setEnforcesScopedEnumsFlag(bool v)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope26setEnforcesScopedEnumsFlagEb', v,
    )

  @overload(bool)
  def setCreatableFlag(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setCreatableFlag(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setCreatableFlag

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setCreatableFlag(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope16setCreatableFlagEb', v)

  @overload(bool)
  def setStructuredFlag(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setStructuredFlag(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setStructuredFlag

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setStructuredFlag(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope17setStructuredFlagEb', v)

  @overload(bool)
  def setIsRootFileComponentFlag(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsRootFileComponentFlag(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setIsRootFileComponentFlag

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsRootFileComponentFlag(bool v)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope26setIsRootFileComponentFlagEb', v,
    )

  @overload(bool)
  def setIsSelfExtension(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIsSelfExtension(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setIsSelfExtension

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSScope::setIsSelfExtension(bool v)
    self.uglySide.call('ritual_ZN11QQmlJSScope18setIsSelfExtensionEb', v)

  @overload(QQmlSA.AccessSemantics)
  def setAccessSemantics(self, semantics: QQmlSA.AccessSemantics) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setAccessSemantics(AccessSemantics
    semantics)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setAccessSemantics

    Parameters
    ----------

    semantics : QQmlSA.AccessSemantics
      Passed on as its number.
    """
    #  void QQmlJSScope::setAccessSemantics(AccessSemantics semantics)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope18setAccessSemanticsEN6QQmlSA15AccessSemanti'
        'csE',
        semantics.value,
    )

  @overload(str)
  def setInlineComponentName(self, inlineComponentName: str) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setInlineComponentName(const QString
    &inlineComponentName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setInlineComponentName

    Parameters
    ----------

    inlineComponentName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSScope::setInlineComponentName(const QString
    #      &inlineComponentName)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope22setInlineComponentNameERK7QString',
        inlineComponentName,
    )

  @overload(WAIT['QQmlJS.SourceLocation'])
  def setSourceLocation(self, sourceLocation: QQmlJS.SourceLocation) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setSourceLocation(const
    QQmlJS::SourceLocation &sourceLocation)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#setSourceLocation

    Parameters
    ----------

    sourceLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSScope::setSourceLocation(const QQmlJS::SourceLocation
    #      &sourceLocation)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope17setSourceLocationERKN6QQmlJS14SourceLocati'
        'onE',
        self._valueOf(sourceLocation),
    )

  @overload(WAIT['QQmlJS.SourceLocation'])
  def setIdSourceLocation(
      self,
      sourceLocation: QQmlJS.SourceLocation,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSScope::setIdSourceLocation(const
    QQmlJS::SourceLocation &sourceLocation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#setIdSourceLocation

    Parameters
    ----------

    sourceLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  void QQmlJSScope::setIdSourceLocation(const QQmlJS::SourceLocation
    #      &sourceLocation)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope19setIdSourceLocationERKN6QQmlJS14SourceLoca'
        'tionE',
        self._valueOf(sourceLocation),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSScope:
    """
    Gives a new QQmlJSScope made by Qt's copy constructor: a C++ QQmlJSScope
    of its own, which Python owns, holding what this one holds.
    """
    return QQmlJSScope(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSScope:
    """As '__copy__': C++ copies a QQmlJSScope whole."""
    return QQmlJSScope(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, internalName: str) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSScope::QQmlJSScope(const QString
    &internalName)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#QQmlJSScope

    Parameters
    ----------

    internalName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJSScope::QQmlJSScope(const QString &internalName)
    self._noteCreation(QQmlJSScope, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN11QQmlJSScopeC1ERK7QString', internalName,
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSScope::QQmlJSScope()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#QQmlJSScope
    """
    #  QQmlJSScope::QQmlJSScope()
    self._noteCreation(QQmlJSScope, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN11QQmlJSScopeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, internalName: QQmlJSScope) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSScope::QQmlJSScope(const
    QQmlJSScope &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#QQmlJSScope

    Parameters
    ----------

    internalName : QQmlJSScope
      Passed on as a value: Qt reads the C++ QQmlJSScope, which stays
      Python's own.
    """
    #  QQmlJSScope::QQmlJSScope(const QQmlJSScope &a0)
    self._noteCreation(QQmlJSScope, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN11QQmlJSScopeC1ERKS_',
        self._valueOf(internalName),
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

  @overload(str, JavaScriptIdentifier)
  def insertJSIdentifier(
      self,
      name: str,
      identifier: JavaScriptIdentifier,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSScope::insertJSIdentifier(const QString &name,
    const JavaScriptIdentifier &identifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#insertJSIdentifier

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    identifier : JavaScriptIdentifier
      Passed on as a value: Qt reads the C++
      QQmlJSScope::JavaScriptIdentifier, which stays Python's own.
    """
    #  void QQmlJSScope::insertJSIdentifier(const QString &name, const
    #      JavaScriptIdentifier &identifier)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope18insertJSIdentifierERK7QStringRKNS_20JavaSc'
        'riptIdentifierE',
        name, self._valueOf(identifier),
    )

  @overload(QQmlJSMetaMethod)
  def addOwnMethod(self, method: QQmlJSMetaMethod) -> None:
    """
    Calls Qt's 'void QQmlJSScope::addOwnMethod(const QQmlJSMetaMethod
    &method)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#addOwnMethod

    Parameters
    ----------

    method : QQmlJSMetaMethod
      Passed on as a value: Qt reads the C++ QQmlJSMetaMethod, which stays
      Python's own.
    """
    #  void QQmlJSScope::addOwnMethod(const QQmlJSMetaMethod &method)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope12addOwnMethodERK16QQmlJSMetaMethod',
        self._valueOf(method),
    )

  @overload(QQmlJSMetaEnum)
  def addOwnEnumeration(self, enumeration: QQmlJSMetaEnum) -> None:
    """
    Calls Qt's 'void QQmlJSScope::addOwnEnumeration(const QQmlJSMetaEnum
    &enumeration)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#addOwnEnumeration

    Parameters
    ----------

    enumeration : QQmlJSMetaEnum
      Passed on as a value: Qt reads the C++ QQmlJSMetaEnum, which stays
      Python's own.
    """
    #  void QQmlJSScope::addOwnEnumeration(const QQmlJSMetaEnum &enumeration)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope17addOwnEnumerationERK14QQmlJSMetaEnum',
        self._valueOf(enumeration),
    )

  def clearBaseType(self) -> None:
    """
    Calls Qt's 'void QQmlJSScope::clearBaseType()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#clearBaseType
    """
    #  void QQmlJSScope::clearBaseType()
    self.uglySide.call('ritual_ZN11QQmlJSScope13clearBaseTypeEv')

  @overload(QQmlJSMetaProperty)
  def addOwnProperty(self, prop: QQmlJSMetaProperty) -> None:
    """
    Calls Qt's 'void QQmlJSScope::addOwnProperty(const QQmlJSMetaProperty
    &prop)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsscope.html#addOwnProperty

    Parameters
    ----------

    prop : QQmlJSMetaProperty
      Passed on as a value: Qt reads the C++ QQmlJSMetaProperty, which stays
      Python's own.
    """
    #  void QQmlJSScope::addOwnProperty(const QQmlJSMetaProperty &prop)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope14addOwnPropertyERK18QQmlJSMetaProperty',
        self._valueOf(prop),
    )

  @overload(QQmlJSMetaPropertyBinding)
  @overload(QQmlJSMetaPropertyBinding, BindingTargetSpecifier)
  def addOwnPropertyBinding(
      self,
      binding: QQmlJSMetaPropertyBinding,
      specifier: BindingTargetSpecifier = (
          BindingTargetSpecifier.SimplePropertyTarget),
  ) -> None:
    """
    Calls Qt's 'void QQmlJSScope::addOwnPropertyBinding(const
    QQmlJSMetaPropertyBinding &binding, BindingTargetSpecifier specifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#addOwnPropertyBinding

    Parameters
    ----------

    binding : QQmlJSMetaPropertyBinding
      Passed on as a value: Qt reads the C++ QQmlJSMetaPropertyBinding, which
      stays Python's own.

    specifier : BindingTargetSpecifier
      Passed on as its number. May be left out, as in Qt: it is then
      BindingTargetSpecifier.SimplePropertyTarget.
    """
    #  void QQmlJSScope::addOwnPropertyBinding(const
    #      QQmlJSMetaPropertyBinding &binding, BindingTargetSpecifier
    #      specifier)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope21addOwnPropertyBindingERK25QQmlJSMetaProper'
        'tyBindingNS_22BindingTargetSpecifierE',
        self._valueOf(binding), specifier.value,
    )

  @overload(QQmlJSMetaMethod.AbsoluteFunctionIndex)
  def addOwnRuntimeFunctionIndex(
      self,
      index: QQmlJSMetaMethod.AbsoluteFunctionIndex,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSScope::addOwnRuntimeFunctionIndex(QQmlJSMetaMethod::
    AbsoluteFunctionIndex index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#addOwnRuntimeFunctionIndex

    Parameters
    ----------

    index : QQmlJSMetaMethod.AbsoluteFunctionIndex
      Passed on as its number.
    """
    #  void QQmlJSScope::addOwnRuntimeFunctionIndex(QQmlJSMetaMethod::
    #      AbsoluteFunctionIndex index)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope26addOwnRuntimeFunctionIndexEN16QQmlJSMetaMe'
        'thod21AbsoluteFunctionIndexE',
        index.value,
    )

  @overload(QQmlJSMetaPropertyBinding, BindingTargetSpecifier)
  def addOwnPropertyBindingInQmlIROrder(
      self,
      binding: QQmlJSMetaPropertyBinding,
      specifier: BindingTargetSpecifier,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSScope::addOwnPropertyBindingInQmlIROrder(const
    QQmlJSMetaPropertyBinding &binding, BindingTargetSpecifier specifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsscope.html#addOwnPropertyBindingInQmlIROrder

    Parameters
    ----------

    binding : QQmlJSMetaPropertyBinding
      Passed on as a value: Qt reads the C++ QQmlJSMetaPropertyBinding, which
      stays Python's own.

    specifier : BindingTargetSpecifier
      Passed on as its number.
    """
    #  void QQmlJSScope::addOwnPropertyBindingInQmlIROrder(const
    #      QQmlJSMetaPropertyBinding &binding, BindingTargetSpecifier
    #      specifier)
    self.uglySide.call(
        'ritual_ZN11QQmlJSScope33addOwnPropertyBindingInQmlIROrderERK25QQml'
        'JSMetaPropertyBindingNS_22BindingTargetSpecifierE',
        self._valueOf(binding), specifier.value,
    )

  @staticmethod
  def attachedType(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::attachedType() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.attachedType' has no cute function yet. Qt's "
        "'QQmlJSScope::ConstPtr QQmlJSScope::attachedType() const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def baseType(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::baseType() const': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.baseType' has no cute function yet. Qt's "
        "'QQmlJSScope::ConstPtr QQmlJSScope::baseType() const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def canAssign(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSScope::canAssign(const QQmlJSScope::ConstPtr &derived)
    const': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.canAssign' has no cute function yet. Qt's 'bool "
        "QQmlJSScope::canAssign(const QQmlJSScope::ConstPtr &derived) "
        "const': names 'QQmlJSScope::ConstPtr', which has no cute class yet."
    )

  @staticmethod
  def childScopes(*__, **_) -> Never:
    """
    - Qt's 'QList<QQmlJSScope::Ptr> QQmlJSScope::childScopes()': gives a type
      Python has no way to take yet.
    - Qt's 'QList<QQmlJSScope::ConstPtr> QQmlJSScope::childScopes() const':
      gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.childScopes' has no cute function yet. Qt's "
        "'QList<QQmlJSScope::Ptr> QQmlJSScope::childScopes()': gives a type "
        "Python has no way to take yet. Qt's 'QList<QQmlJSScope::ConstPtr> "
        "QQmlJSScope::childScopes() const': gives a type Python has no way "
        "to take yet.")

  @staticmethod
  def childScopesBegin(*__, **_) -> Never:
    """
    Qt's 'QQmlJS::ChildScopesIterator QQmlJSScope::childScopesBegin() const':
    gives an iterator of C++, 'QQmlJS::ChildScopesIterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QQmlJSScope.childScopesBegin' has no cute function yet. Qt's "
        "'QQmlJS::ChildScopesIterator QQmlJSScope::childScopesBegin() "
        "const': gives an iterator of C++, 'QQmlJS::ChildScopesIterator', "
        "which has no cute class: '__iter__' goes through the elements "
        "where the class has 'at' and 'size'.")

  @staticmethod
  def childScopesEnd(*__, **_) -> Never:
    """
    Qt's 'QQmlJS::ChildScopesIterator QQmlJSScope::childScopesEnd() const':
    gives an iterator of C++, 'QQmlJS::ChildScopesIterator', which has no
    cute class: '__iter__' goes through the elements where the class has 'at'
    and 'size'.
    """
    raise NotImplementedError(
        "'QQmlJSScope.childScopesEnd' has no cute function yet. Qt's "
        "'QQmlJS::ChildScopesIterator QQmlJSScope::childScopesEnd() const': "
        "gives an iterator of C++, 'QQmlJS::ChildScopesIterator', which has "
        "no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::Ptr QQmlJSScope::create()': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.create' has no cute function yet. Qt's "
        "'QQmlJSScope::Ptr QQmlJSScope::create()': gives a type Python has "
        "no way to take yet.")

  @staticmethod
  def createQQmlSAElement(*__, **_) -> Never:
    """
    - Qt's 'QQmlSA::Element QQmlJSScope::createQQmlSAElement(const ConstPtr
      &a0)': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
    - Qt's 'QQmlSA::Element QQmlJSScope::createQQmlSAElement(ConstPtr &&a0)':
      takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.createQQmlSAElement' has no cute function yet. Qt's "
        "'QQmlSA::Element QQmlJSScope::createQQmlSAElement(const ConstPtr "
        "&a0)': names 'QQmlJSScope::ConstPtr', which has no cute class yet. "
        "Qt's 'QQmlSA::Element QQmlJSScope::createQQmlSAElement(ConstPtr "
        "&&a0)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def elementType(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::elementType() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.elementType' has no cute function yet. Qt's "
        "'QQmlJSScope::ConstPtr QQmlJSScope::elementType() const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def enclosingInlineComponentName(*__, **_) -> Never:
    """
    Qt's 'InlineComponentOrDocumentRootName
    QQmlJSScope::enclosingInlineComponentName() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.enclosingInlineComponentName' has no cute function "
        "yet. Qt's 'InlineComponentOrDocumentRootName "
        "QQmlJSScope::enclosingInlineComponentName() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def findCurrentQMLScope(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::findCurrentQMLScope(const
    QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.findCurrentQMLScope' has no cute function yet. Qt's "
        "'QQmlJSScope::ConstPtr QQmlJSScope::findCurrentQMLScope(const "
        "QQmlJSScope::ConstPtr &scope)': names 'QQmlJSScope::ConstPtr', "
        "which has no cute class yet.")

  @staticmethod
  def findType(*__, **_) -> Never:
    """
    Qt's 'ImportedScope<QQmlJSScope::ConstPtr> QQmlJSScope::findType(const
    QString &name, const QQmlJS::ContextualTypes &contextualTypes,
    QSet<QString> *usedTypes)': the compiler refuses its ritual as it would
    be written here: no template named 'ImportedScope'; did you mean
    'QQmlJS::ImportedScope'?.
    """
    raise NotImplementedError(
        "'QQmlJSScope.findType' has no cute function yet. Qt's "
        "'ImportedScope<QQmlJSScope::ConstPtr> QQmlJSScope::findType(const "
        "QString &name, const QQmlJS::ContextualTypes &contextualTypes, "
        "QSet<QString> *usedTypes)': the compiler refuses its ritual as it "
        "would be written here: no template named 'ImportedScope'; did you "
        "mean 'QQmlJS::ImportedScope'?.")

  @staticmethod
  def inherits(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSScope::inherits(const QQmlJSScope::ConstPtr &base)
    const': names 'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.inherits' has no cute function yet. Qt's 'bool "
        "QQmlJSScope::inherits(const QQmlJSScope::ConstPtr &base) const': "
        "names 'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def inlineComponentName(*__, **_) -> Never:
    """
    Qt's 'std::optional<QString> QQmlJSScope::inlineComponentName() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.inlineComponentName' has no cute function yet. Qt's "
        "'std::optional<QString> QQmlJSScope::inlineComponentName() const': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def isSameType(*__, **_) -> Never:
    """
    Qt's 'bool QQmlJSScope::isSameType(const QQmlJSScope::ConstPtr
    &otherScope) const': names 'QQmlJSScope::ConstPtr', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.isSameType' has no cute function yet. Qt's 'bool "
        "QQmlJSScope::isSameType(const QQmlJSScope::ConstPtr &otherScope) "
        "const': names 'QQmlJSScope::ConstPtr', which has no cute class yet."
    )

  @staticmethod
  def listType(*__, **_) -> Never:
    """
    - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::listType() const': gives a
      type Python has no way to take yet.
    - Qt's 'QQmlJSScope::Ptr QQmlJSScope::listType()': gives a type Python
      has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.listType' has no cute function yet. Qt's "
        "'QQmlJSScope::ConstPtr QQmlJSScope::listType() const': gives a "
        "type Python has no way to take yet. Qt's 'QQmlJSScope::Ptr "
        "QQmlJSScope::listType()': gives a type Python has no way to take "
        "yet.")

  @staticmethod
  def mutableOwnMethodsRange(*__, **_) -> Never:
    """
    Qt's 'QMultiHashRange<QString, QQmlJSMetaMethod>
    QQmlJSScope::mutableOwnMethodsRange(const QString &name)': the compiler
    refuses its ritual as it would be written here: no template named
    'QMultiHashRange'; did you mean 'QMultiHash'?.
    """
    raise NotImplementedError(
        "'QQmlJSScope.mutableOwnMethodsRange' has no cute function yet. "
        "Qt's 'QMultiHashRange<QString, QQmlJSMetaMethod> "
        "QQmlJSScope::mutableOwnMethodsRange(const QString &name)': the "
        "compiler refuses its ritual as it would be written here: no "
        "template named 'QMultiHashRange'; did you mean 'QMultiHash'?.")

  @staticmethod
  def nonCompositeBaseRevision(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision QQmlJSScope::nonCompositeBaseRevision(const
    ImportedScope<QQmlJSScope::ConstPtr> &scope)': the compiler refuses its
    ritual as it would be written here: no template named 'ImportedScope';
    did you mean 'QQmlJS::ImportedScope'?.
    """
    raise NotImplementedError(
        "'QQmlJSScope.nonCompositeBaseRevision' has no cute function yet. "
        "Qt's 'QTypeRevision QQmlJSScope::nonCompositeBaseRevision(const "
        "ImportedScope<QQmlJSScope::ConstPtr> &scope)': the compiler "
        "refuses its ritual as it would be written here: no template named "
        "'ImportedScope'; did you mean 'QQmlJS::ImportedScope'?.")

  @staticmethod
  def nonCompositeBaseType(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::nonCompositeBaseType(const
    QQmlJSScope::ConstPtr &type)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.nonCompositeBaseType' has no cute function yet. Qt's "
        "'QQmlJSScope::ConstPtr QQmlJSScope::nonCompositeBaseType(const "
        "QQmlJSScope::ConstPtr &type)': names 'QQmlJSScope::ConstPtr', "
        "which has no cute class yet.")

  @staticmethod
  def ownAttachedType(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::ownAttachedType() const': gives
    a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.ownAttachedType' has no cute function yet. Qt's "
        "'QQmlJSScope::ConstPtr QQmlJSScope::ownAttachedType() const': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def ownJSIdentifiers(*__, **_) -> Never:
    """
    Qt's 'QHash<QString, JavaScriptIdentifier>
    QQmlJSScope::ownJSIdentifiers() const': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.ownJSIdentifiers' has no cute function yet. Qt's "
        "'QHash<QString, JavaScriptIdentifier> "
        "QQmlJSScope::ownJSIdentifiers() const': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def ownerOfEnum(*__, **_) -> Never:
    """
    Qt's 'AnnotatedScope QQmlJSScope::ownerOfEnum(const QQmlJSScope::ConstPtr
    &self_, const QString &name)': names 'QQmlJSScope::ConstPtr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.ownerOfEnum' has no cute function yet. Qt's "
        "'AnnotatedScope QQmlJSScope::ownerOfEnum(const "
        "QQmlJSScope::ConstPtr &self_, const QString &name)': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def ownerOfMethod(*__, **_) -> Never:
    """
    Qt's 'AnnotatedScope QQmlJSScope::ownerOfMethod(const
    QQmlJSScope::ConstPtr &self_, const QString &name)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.ownerOfMethod' has no cute function yet. Qt's "
        "'AnnotatedScope QQmlJSScope::ownerOfMethod(const "
        "QQmlJSScope::ConstPtr &self_, const QString &name)': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def ownerOfProperty(*__, **_) -> Never:
    """
    Qt's 'AnnotatedScope QQmlJSScope::ownerOfProperty(const
    QQmlJSScope::ConstPtr &self_, const QString &name)': names
    'QQmlJSScope::ConstPtr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.ownerOfProperty' has no cute function yet. Qt's "
        "'AnnotatedScope QQmlJSScope::ownerOfProperty(const "
        "QQmlJSScope::ConstPtr &self_, const QString &name)': names "
        "'QQmlJSScope::ConstPtr', which has no cute class yet.")

  @staticmethod
  def parentScope(*__, **_) -> Never:
    """
    - Qt's 'QQmlJSScope::Ptr QQmlJSScope::parentScope()': gives a type Python
      has no way to take yet.
    - Qt's 'QQmlJSScope::ConstPtr QQmlJSScope::parentScope() const': gives a
      type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.parentScope' has no cute function yet. Qt's "
        "'QQmlJSScope::Ptr QQmlJSScope::parentScope()': gives a type Python "
        "has no way to take yet. Qt's 'QQmlJSScope::ConstPtr "
        "QQmlJSScope::parentScope() const': gives a type Python has no way "
        "to take yet.")

  @staticmethod
  def reparent(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSScope::reparent(const QQmlJSScope::Ptr &parentScope,
    const QQmlJSScope::Ptr &childScope)': names 'QQmlJSScope::Ptr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.reparent' has no cute function yet. Qt's 'void "
        "QQmlJSScope::reparent(const QQmlJSScope::Ptr &parentScope, const "
        "QQmlJSScope::Ptr &childScope)': names 'QQmlJSScope::Ptr', which "
        "has no cute class yet.")

  @staticmethod
  def resetForReparse(*__, **_) -> Never:
    """
    Qt's 'const QQmlJSScope::Ptr &QQmlJSScope::resetForReparse(const
    QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.resetForReparse' has no cute function yet. Qt's "
        "'const QQmlJSScope::Ptr &QQmlJSScope::resetForReparse(const "
        "QQmlJSScope::Ptr &scope)': names 'QQmlJSScope::Ptr', which has no "
        "cute class yet.")

  @staticmethod
  def resolveEnums(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSScope::resolveEnums(const QQmlJSScope::Ptr &self_, const
    QQmlJS::ContextualTypes &contextualTypes, QSet<QString> *usedTypes)':
    names 'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.resolveEnums' has no cute function yet. Qt's 'void "
        "QQmlJSScope::resolveEnums(const QQmlJSScope::Ptr &self_, const "
        "QQmlJS::ContextualTypes &contextualTypes, QSet<QString> "
        "*usedTypes)': names 'QQmlJSScope::Ptr', which has no cute class "
        "yet.")

  @staticmethod
  def resolveGroup(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSScope::resolveGroup(const QQmlJSScope::Ptr &self_, const
    QQmlJSScope::ConstPtr &baseType, const QQmlJS::ContextualTypes
    &contextualTypes, QSet<QString> *usedTypes)': names 'QQmlJSScope::Ptr',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.resolveGroup' has no cute function yet. Qt's 'void "
        "QQmlJSScope::resolveGroup(const QQmlJSScope::Ptr &self_, const "
        "QQmlJSScope::ConstPtr &baseType, const QQmlJS::ContextualTypes "
        "&contextualTypes, QSet<QString> *usedTypes)': names "
        "'QQmlJSScope::Ptr', which has no cute class yet.")

  @staticmethod
  def resolveList(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSScope::resolveList(const QQmlJSScope::Ptr &self_, const
    QQmlJSScope::ConstPtr &arrayType)': names 'QQmlJSScope::Ptr', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.resolveList' has no cute function yet. Qt's 'void "
        "QQmlJSScope::resolveList(const QQmlJSScope::Ptr &self_, const "
        "QQmlJSScope::ConstPtr &arrayType)': names 'QQmlJSScope::Ptr', "
        "which has no cute class yet.")

  @staticmethod
  def resolveNonEnumTypes(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSScope::resolveNonEnumTypes(const QQmlJSScope::Ptr
    &self_, const QQmlJS::ContextualTypes &contextualTypes, QSet<QString>
    *usedTypes)': names 'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.resolveNonEnumTypes' has no cute function yet. Qt's "
        "'void QQmlJSScope::resolveNonEnumTypes(const QQmlJSScope::Ptr "
        "&self_, const QQmlJS::ContextualTypes &contextualTypes, "
        "QSet<QString> *usedTypes)': names 'QQmlJSScope::Ptr', which has no "
        "cute class yet.")

  @staticmethod
  def resolveType(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision QQmlJSScope::resolveType(const QQmlJSScope::Ptr
    &self_, const QQmlJS::ContextualTypes &contextualTypes, QSet<QString>
    *usedTypes)': names 'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.resolveType' has no cute function yet. Qt's "
        "'QTypeRevision QQmlJSScope::resolveType(const QQmlJSScope::Ptr "
        "&self_, const QQmlJS::ContextualTypes &contextualTypes, "
        "QSet<QString> *usedTypes)': names 'QQmlJSScope::Ptr', which has no "
        "cute class yet.")

  @staticmethod
  def resolveTypes(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision QQmlJSScope::resolveTypes(const Ptr &self_, const
    QQmlJS::ContextualTypes &contextualTypes, QSet<QString> *usedTypes)':
    names 'QQmlJSScope::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.resolveTypes' has no cute function yet. Qt's "
        "'QTypeRevision QQmlJSScope::resolveTypes(const Ptr &self_, const "
        "QQmlJS::ContextualTypes &contextualTypes, QSet<QString> "
        "*usedTypes)': names 'QQmlJSScope::Ptr', which has no cute class "
        "yet.")

  @staticmethod
  def scope(*__, **_) -> Never:
    """
    Qt's 'const QQmlJSScope::ConstPtr &QQmlJSScope::scope(const
    QQmlSA::Element &a0)': gives 'QDeferredSharedPointer<const QQmlJSScope>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.scope' has no cute function yet. Qt's 'const "
        "QQmlJSScope::ConstPtr &QQmlJSScope::scope(const QQmlSA::Element "
        "&a0)': gives 'QDeferredSharedPointer<const QQmlJSScope>', which "
        "has no cute class yet.")

  @staticmethod
  def updateChildScope(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSScope::updateChildScope(const QQmlJSScope::Ptr
    &childScope, const QQmlJSScope::Ptr &self_, const QQmlJS::ContextualTypes
    &contextualTypes, QSet<QString> *usedTypes)': names 'QQmlJSScope::Ptr',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSScope.updateChildScope' has no cute function yet. Qt's "
        "'void QQmlJSScope::updateChildScope(const QQmlJSScope::Ptr "
        "&childScope, const QQmlJSScope::Ptr &self_, const "
        "QQmlJS::ContextualTypes &contextualTypes, QSet<QString> "
        "*usedTypes)': names 'QQmlJSScope::Ptr', which has no cute class "
        "yet.")
