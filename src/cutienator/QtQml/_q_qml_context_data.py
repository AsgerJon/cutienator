"""
QQmlContextData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlcontextdata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlContextData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QUrl
  from . import QQmlComponentAttached, QQmlContext, QQmlContextPrivate
  from . import QQmlData, QQmlEngine, QQmlGuardImpl, QQmlIncubatorPrivate
  from . import QQmlJavaScriptExpression, QQmlNotifier
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlComponentAttached = WAIT['QQmlComponentAttached']
  QQmlData = WAIT['QQmlData']
  QQmlEngine = WAIT['QQmlEngine']
  QQmlIncubatorPrivate = WAIT['QQmlIncubatorPrivate']
  QQmlJavaScriptExpression = WAIT['QQmlJavaScriptExpression']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlContextData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlContextData: a plain Python object standing in
  front of one C++ QQmlContextData.

  What exists
  -----------

  Every function of Qt's QQmlContextData that has a ritual and that Python
  can call so far, 72 names in all: 'addref', 'release', 'count', 'refCount',
  'emitDestruction', 'clearExpressions', 'clearContextRecursively',
  'clearChildrenAndSiblings', 'clearImportedScripts', 'clearOwnedObjects',
  'clearContextGuards', 'clearIdValues', 'invalidate', 'isValid',
  'isInternal', 'setInternal', 'isJSContext', 'setJSContext',
  'isPragmaLibraryContext', 'setPragmaLibraryContext', 'clearParent',
  'refreshExpressions', 'addOwnedObject', 'ownedObjects', 'setOwnedObjects',
  'installContext', 'resolvedUrl', 'asQQmlContext', 'asQQmlContextPrivate',
  'contextObject', 'setContextObject', 'deepClearContextObject', 'engine',
  'setEngine', 'publicContext', 'clearPublicContext', 'propertyIndex',
  'addPropertyNameAndIndex', 'setExpressions', 'expressions',
  'takeExpressions', 'numIdValues', 'setIdValue', 'isIdValueSet',
  'idValueBindings', 'idValue', 'findObjectId', 'url', 'urlString',
  'setBaseUrlString', 'baseUrlString', 'setBaseUrl', 'baseUrl', 'incubator',
  'setIncubator', 'extraObject', 'setExtraObject', 'isRootObjectInCreation',
  'setRootObjectInCreation', 'importedScripts', 'setImportedScripts',
  'hasUnresolvedNames', 'setUnresolvedNames', 'componentAttacheds',
  'addComponentAttached', 'addExpression', 'valueTypesAreAddressable',
  'valueTypesAreAssertable', 'hasExpressionsToRun',
  'refreshExpressionsRecursive', 'initPropertyNames', 'ensurePropertyNames'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QQmlContextData that Python
  can read are attributes, 29 in all: 'm_parent', 'm_engine', 'm_refCount',
  'm_isInternal', 'm_isJSContext', 'm_isPragmaLibraryContext',
  'm_unresolvedNames', 'm_hasEmittedDestruction', 'm_isRootObjectInCreation',
  'm_ownedByParent', 'm_ownedByPublicContext', 'm_hasExtraObject',
  'm_hasWeakImportedScripts', 'm_dummy', 'm_publicContext',
  'm_componentObjectIndex', 'm_propertyNameCache', 'm_contextObject',
  'm_baseUrl', 'm_baseUrlString', 'm_childContexts', 'm_nextChild',
  'm_prevChild', 'm_expressions', 'm_ownedObjects', 'm_contextGuards',
  'm_idValues', 'm_idValueCount', 'm_componentAttacheds'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlContextData::createRefCounted(const QQmlRefPointer<QQmlContextData>
    &parent)': names 'QQmlRefPointer<QQmlContextData>', which has no cute
    class yet.
  - Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::createChild(const
    QQmlRefPointer<QQmlContextData> &parent)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlRefPointer<QV4::ExecutableCompilationUnit>
    QQmlContextData::typeCompilationUnit() const': gives a type Python has no
    way to take yet.
  - Qt's 'void QQmlContextData::setTypeCompilationUnit(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'void QQmlContextData::initFromTypeCompilationUnit(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, int
    subComponentIndex)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::get(QQmlContext
    *context)': gives a type Python has no way to take yet.
  - Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::parent() const':
    gives a type Python has no way to take yet.
  - Qt's 'void QQmlContextData::setChildContexts(const
    QQmlRefPointer<QQmlContextData> &childContexts)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::childContexts()
    const': gives a type Python has no way to take yet.
  - Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlContextData::takeChildContexts()': gives a type Python has no way to
    take yet.
  - Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::nextChild()
    const': gives a type Python has no way to take yet.
  - Qt's 'QQmlRefPointer<QQmlTypeNameCache> QQmlContextData::imports()
    const': gives a type Python has no way to take yet.
  - Qt's 'void QQmlContextData::setImports(const
    QQmlRefPointer<QQmlTypeNameCache> &imports)': names
    'QQmlRefPointer<QQmlTypeNameCache>', which has no cute class yet.
  - Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::linkedContext()
    const': gives a type Python has no way to take yet.
  - Qt's 'void QQmlContextData::setLinkedContext(const
    QQmlRefPointer<QQmlContextData> &context)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlContextData::QQmlContextData(Ownership ownership, QQmlContext
    *publicContext, const QQmlRefPointer<QQmlContextData> &parent, QQmlEngine
    *engine)': names 'QQmlRefPointer<QQmlContextData>', which has no cute
    class yet.
  - Qt's 'QQmlContextData::~QQmlContextData()': the destructor: Python never
    removes a C++ QQmlContextData.
  - Qt's 'writes the data member QQmlContextData **
    QQmlContextData::m_prevChild': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  2 of the 94 functions Qt declares: 1 a template; 1 leans on 'QString QV4.

  What to expect
  --------------

  - The C++ QQmlContextData is created at the first use, not by
    'QQmlContextData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlContextData.
  - Each name of Qt's QQmlContextData that has no cute function yet,
    '__init__', 'childContexts', 'createChild', 'createRefCounted', 'get',
    'imports', 'initFromTypeCompilationUnit', 'linkedContext', 'nextChild',
    'parent', 'propertyName', 'setChildContexts', 'setImports',
    'setLinkedContext', 'setTypeCompilationUnit', 'takeChildContexts',
    'typeCompilationUnit', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlContextData, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Ownership(CuteNum):
    """
    The enum 'QQmlContextData::Ownership' of Qt, with the 3 names Qt gives in
    it.
    """

    RefCounted = Kee[int](0)
    OwnedByParent = Kee[int](1)
    OwnedByPublicContext = Kee[int](2)

  class QmlObjectKind(CuteNum):
    """
    The enum 'QQmlContextData::QmlObjectKind' of Qt, with the 2 names Qt
    gives in it.
    """

    OrdinaryObject = Kee[int](0)
    DocumentRoot = Kee[int](1)

  #  The classes Qt writes inside QQmlContextData, each a class in here as in
  #  C++.

  class ContextGuard(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlContextData::ContextGuard: a plain Python
    object standing in front of one C++ QQmlContextData::ContextGuard.

    C++ hands a QQmlContextData::ContextGuard around as a copy, so every C++
    QQmlContextData::ContextGuard behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQmlContextData::ContextGuard that has a ritual
    and that Python can call so far, 3 names in all: 'wasSet', 'bindings',
    'objectDestroyedImpl'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QQmlContextData::ContextGuard that
    Python can read are attributes, 1 in all: 'm_bindings'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'ContextGuard &QQmlContextData::ContextGuard::operator=(QObject
      *obj)': assignment: Python binds a name and has no operator for it.
    - Qt's 'void QQmlContextData::ContextGuard::setContext(const
      QQmlRefPointer<QQmlContextData> &context)': names
      'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    - Qt's 'QQmlContextData::ContextGuard::~ContextGuard()': the destructor:
      Python removes its C++ QQmlContextData::ContextGuard by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQmlContextData::ContextGuard is created at the first use, not
      by 'QQmlContextData::ContextGuard(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlContextData::ContextGuard back gives a copy the
      ritual made for Python, in a new cute QQmlContextData::ContextGuard.
    - Each name of Qt's QQmlContextData::ContextGuard that has no cute
      function yet, 'setContext', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlGuardImpl = WAIT['QQmlGuardImpl']

    #  The enums Qt writes inside QQmlContextData::ContextGuard, each a class
    #  in here as in C++, and the names Qt has for the combinations of its
    #  flags enums.

    class Tag(CuteNum):
      """
      The enum 'QQmlContextData::ContextGuard::Tag' of Qt, with the 2 names
      Qt gives in it.
      """

      NoTag = Kee[int](0)
      ObjectWasSet = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QQmlGuardImpl)
    @overload(NoneType)
    def objectDestroyedImpl(guard: Optional[QQmlGuardImpl]) -> None:
      """
      Calls Qt's 'void
      QQmlContextData::ContextGuard::objectDestroyedImpl(QQmlGuardImpl *a0)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlcontextdata-contextguard.html

      Parameters
      ----------

      guard : Optional[QQmlGuardImpl]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void
      #      QQmlContextData::ContextGuard::objectDestroyedImpl(QQmlGuardImpl
      #      *a0)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN15QQmlContextData12ContextGuard19objectDestroyedImplEP1'
          '3QQmlGuardImpl',
          CuteMixin._addressOf(guard),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlContextData::ContextGuard'

    #  Qt's '~QQmlContextData::ContextGuard()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlContextData::ContextGuard behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QQmlContextData12ContextGuardD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlContextData::ContextGuard, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_bindings = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_bindings.GET
    def _getM_bindings(self) -> QQmlNotifier:
      """
      Reads Qt's data member 'QQmlNotifier
      QQmlContextData::ContextGuard::m_bindings' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlContextData::ContextGuard. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlNotifier
      #      QQmlContextData::ContextGuard::m_bindings
      address = self.uglySide.call(
          'ritual_get_15QQmlContextData12ContextGuard10m_bindings',
      )
      from . import QQmlNotifier
      return QQmlNotifier._cuteInside(address, self)

    def wasSet(self) -> bool:
      """
      Calls Qt's 'bool QQmlContextData::ContextGuard::wasSet() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlcontextdata-contextguard.html#wasSet
      """
      #  bool QQmlContextData::ContextGuard::wasSet() const
      return self.uglySide.call(
          'ritual_ZNK15QQmlContextData12ContextGuard6wasSetEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_bindings.SET
    def _setM_bindings(self, value: QQmlNotifier) -> None:
      """
      Writes Qt's data member 'QQmlNotifier
      QQmlContextData::ContextGuard::m_bindings'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQmlNotifier
      if not isinstance(value, QQmlNotifier):
        raise TypeException('m_bindings', value, QQmlNotifier)
      #  writes the data member QQmlNotifier
      #      QQmlContextData::ContextGuard::m_bindings
      self.uglySide.call(
          'ritual_set_15QQmlContextData12ContextGuard10m_bindings',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ContextGuard:
      """
      Gives a new QQmlContextData::ContextGuard made by Qt's copy
      constructor: a C++ QQmlContextData::ContextGuard of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlContextData.ContextGuard(self)

    def __deepcopy__(self, memo: dict) -> ContextGuard:
      """As '__copy__': C++ copies a QQmlContextData::ContextGuard whole."""
      return QQmlContextData.ContextGuard(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlContextData::ContextGuard::ContextGuard()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlcontextdata-contextguard.html#ContextGuard
      """
      #  QQmlContextData::ContextGuard::ContextGuard()
      self._noteCreation(
          QQmlContextData.ContextGuard, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN15QQmlContextData12ContextGuardC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlContextData.ContextGuard) -> None:
      """
      Notes what was given, for Qt's
      'QQmlContextData::ContextGuard::ContextGuard(const
      QQmlContextData::ContextGuard &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlcontextdata-contextguard.html#ContextGuard

      Parameters
      ----------

      other : QQmlContextData.ContextGuard
        Passed on as a value: Qt reads the C++ QQmlContextData::ContextGuard,
        which stays Python's own.
      """
      #  QQmlContextData::ContextGuard::ContextGuard(const
      #      QQmlContextData::ContextGuard &other)
      self._noteCreation(
          QQmlContextData.ContextGuard, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN15QQmlContextData12ContextGuardC1ERKS0_',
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

    def bindings(self) -> Optional[QQmlNotifier]:
      """
      Calls Qt's 'QQmlNotifier *QQmlContextData::ContextGuard::bindings()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlcontextdata-contextguard.html#bindings

      Returns
      -------

      Optional[QQmlNotifier]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QQmlNotifier *QQmlContextData::ContextGuard::bindings()
      address = self.uglySide.call(
          'ritual_ZN15QQmlContextData12ContextGuard8bindingsEv',
      )
      from . import QQmlNotifier
      return QQmlNotifier._cuteAt(address)

    @staticmethod
    def setContext(*__, **_) -> Never:
      """
      Qt's 'void QQmlContextData::ContextGuard::setContext(const
      QQmlRefPointer<QQmlContextData> &context)': names
      'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlContextData.ContextGuard.setContext' has no cute function "
          "yet. Qt's 'void QQmlContextData::ContextGuard::setContext(const "
          "QQmlRefPointer<QQmlContextData> &context)': names "
          "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlContextData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlContextData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_parent = Field()
  m_engine = Field()
  m_refCount = Field()
  m_isInternal = Field()
  m_isJSContext = Field()
  m_isPragmaLibraryContext = Field()
  m_unresolvedNames = Field()
  m_hasEmittedDestruction = Field()
  m_isRootObjectInCreation = Field()
  m_ownedByParent = Field()
  m_ownedByPublicContext = Field()
  m_hasExtraObject = Field()
  m_hasWeakImportedScripts = Field()
  m_dummy = Field()
  m_publicContext = Field()
  m_componentObjectIndex = Field()
  m_propertyNameCache = Field()
  m_contextObject = Field()
  m_baseUrl = Field()
  m_baseUrlString = Field()
  m_childContexts = Field()
  m_nextChild = Field()
  m_prevChild = Field()
  m_expressions = Field()
  m_ownedObjects = Field()
  m_contextGuards = Field()
  m_idValues = Field()
  m_idValueCount = Field()
  m_componentAttacheds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parent.GET
  def _getM_parent(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData * QQmlContextData::m_parent'.
    """
    #  reads the data member QQmlContextData * QQmlContextData::m_parent
    address = self.uglySide.call('ritual_get_15QQmlContextData8m_parent')
    return QQmlContextData._cuteAt(address)

  @m_engine.GET
  def _getM_engine(self) -> Optional[QQmlEngine]:
    """
    Reads Qt's data member 'QQmlEngine * QQmlContextData::m_engine'.
    """
    #  reads the data member QQmlEngine * QQmlContextData::m_engine
    address = self.uglySide.call('ritual_get_15QQmlContextData8m_engine')
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @m_refCount.GET
  def _getM_refCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlContextData::m_refCount'.
    """
    #  reads the data member quint32 QQmlContextData::m_refCount
    return self.uglySide.call('ritual_get_15QQmlContextData10m_refCount')

  @m_isInternal.GET
  def _getM_isInternal(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlContextData::m_isInternal'.
    """
    #  reads the data member quint32 QQmlContextData::m_isInternal
    return self.uglySide.call('ritual_get_15QQmlContextData12m_isInternal')

  @m_isJSContext.GET
  def _getM_isJSContext(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlContextData::m_isJSContext'.
    """
    #  reads the data member quint32 QQmlContextData::m_isJSContext
    return self.uglySide.call('ritual_get_15QQmlContextData13m_isJSContext')

  @m_isPragmaLibraryContext.GET
  def _getM_isPragmaLibraryContext(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQmlContextData::m_isPragmaLibraryContext'.
    """
    #  reads the data member quint32
    #      QQmlContextData::m_isPragmaLibraryContext
    return self.uglySide.call(
        'ritual_get_15QQmlContextData24m_isPragmaLibraryContext',
    )

  @m_unresolvedNames.GET
  def _getM_unresolvedNames(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlContextData::m_unresolvedNames'.
    """
    #  reads the data member quint32 QQmlContextData::m_unresolvedNames
    return self.uglySide.call(
        'ritual_get_15QQmlContextData17m_unresolvedNames',
    )

  @m_hasEmittedDestruction.GET
  def _getM_hasEmittedDestruction(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQmlContextData::m_hasEmittedDestruction'.
    """
    #  reads the data member quint32 QQmlContextData::m_hasEmittedDestruction
    return self.uglySide.call(
        'ritual_get_15QQmlContextData23m_hasEmittedDestruction',
    )

  @m_isRootObjectInCreation.GET
  def _getM_isRootObjectInCreation(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQmlContextData::m_isRootObjectInCreation'.
    """
    #  reads the data member quint32
    #      QQmlContextData::m_isRootObjectInCreation
    return self.uglySide.call(
        'ritual_get_15QQmlContextData24m_isRootObjectInCreation',
    )

  @m_ownedByParent.GET
  def _getM_ownedByParent(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlContextData::m_ownedByParent'.
    """
    #  reads the data member quint32 QQmlContextData::m_ownedByParent
    return self.uglySide.call(
        'ritual_get_15QQmlContextData15m_ownedByParent',
    )

  @m_ownedByPublicContext.GET
  def _getM_ownedByPublicContext(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlContextData::m_ownedByPublicContext'.
    """
    #  reads the data member quint32 QQmlContextData::m_ownedByPublicContext
    return self.uglySide.call(
        'ritual_get_15QQmlContextData22m_ownedByPublicContext',
    )

  @m_hasExtraObject.GET
  def _getM_hasExtraObject(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlContextData::m_hasExtraObject'.
    """
    #  reads the data member quint32 QQmlContextData::m_hasExtraObject
    return self.uglySide.call(
        'ritual_get_15QQmlContextData16m_hasExtraObject',
    )

  @m_hasWeakImportedScripts.GET
  def _getM_hasWeakImportedScripts(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQmlContextData::m_hasWeakImportedScripts'.
    """
    #  reads the data member quint32
    #      QQmlContextData::m_hasWeakImportedScripts
    return self.uglySide.call(
        'ritual_get_15QQmlContextData24m_hasWeakImportedScripts',
    )

  @m_dummy.GET
  def _getM_dummy(self) -> int:
    """
    Reads Qt's data member 'quint32 QQmlContextData::m_dummy'.
    """
    #  reads the data member quint32 QQmlContextData::m_dummy
    return self.uglySide.call('ritual_get_15QQmlContextData7m_dummy')

  @m_publicContext.GET
  def _getM_publicContext(self) -> Optional[QQmlContext]:
    """
    Reads Qt's data member 'QQmlContext * QQmlContextData::m_publicContext'.
    """
    #  reads the data member QQmlContext * QQmlContextData::m_publicContext
    address = self.uglySide.call(
        'ritual_get_15QQmlContextData15m_publicContext',
    )
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  @m_componentObjectIndex.GET
  def _getM_componentObjectIndex(self) -> int:
    """
    Reads Qt's data member 'int QQmlContextData::m_componentObjectIndex'.
    """
    #  reads the data member int QQmlContextData::m_componentObjectIndex
    return self.uglySide.call(
        'ritual_get_15QQmlContextData22m_componentObjectIndex',
    )

  @m_propertyNameCache.GET
  def _getM_propertyNameCache(self) -> QV4.IdentifierHash:
    """
    Reads Qt's data member 'QV4::IdentifierHash
    QQmlContextData::m_propertyNameCache' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlContextData. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::IdentifierHash
    #      QQmlContextData::m_propertyNameCache
    address = self.uglySide.call(
        'ritual_get_15QQmlContextData19m_propertyNameCache',
    )
    return QV4.IdentifierHash._cuteInside(address, self)

  @m_contextObject.GET
  def _getM_contextObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQmlContextData::m_contextObject'.
    """
    #  reads the data member QObject * QQmlContextData::m_contextObject
    address = self.uglySide.call(
        'ritual_get_15QQmlContextData15m_contextObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_baseUrl.GET
  def _getM_baseUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlContextData::m_baseUrl' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlContextData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQmlContextData::m_baseUrl
    address = self.uglySide.call('ritual_get_15QQmlContextData9m_baseUrl')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_baseUrlString.GET
  def _getM_baseUrlString(self) -> str:
    """
    Reads Qt's data member 'QString QQmlContextData::m_baseUrlString'.
    """
    #  reads the data member QString QQmlContextData::m_baseUrlString
    return self.uglySide.call(
        'ritual_get_15QQmlContextData15m_baseUrlString',
    )

  @m_childContexts.GET
  def _getM_childContexts(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData *
    QQmlContextData::m_childContexts'.
    """
    #  reads the data member QQmlContextData *
    #      QQmlContextData::m_childContexts
    address = self.uglySide.call(
        'ritual_get_15QQmlContextData15m_childContexts',
    )
    return QQmlContextData._cuteAt(address)

  @m_nextChild.GET
  def _getM_nextChild(self) -> Optional[QQmlContextData]:
    """
    Reads Qt's data member 'QQmlContextData * QQmlContextData::m_nextChild'.
    """
    #  reads the data member QQmlContextData * QQmlContextData::m_nextChild
    address = self.uglySide.call('ritual_get_15QQmlContextData11m_nextChild')
    return QQmlContextData._cuteAt(address)

  @m_prevChild.GET
  def _getM_prevChild(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlContextData ** QQmlContextData::m_prevChild'.
    """
    #  reads the data member QQmlContextData ** QQmlContextData::m_prevChild
    return self.uglySide.call('ritual_get_15QQmlContextData11m_prevChild')

  @m_expressions.GET
  def _getM_expressions(self) -> Optional[QQmlJavaScriptExpression]:
    """
    Reads Qt's data member 'QQmlJavaScriptExpression *
    QQmlContextData::m_expressions'.
    """
    #  reads the data member QQmlJavaScriptExpression *
    #      QQmlContextData::m_expressions
    address = self.uglySide.call(
        'ritual_get_15QQmlContextData13m_expressions',
    )
    from . import QQmlJavaScriptExpression
    return QQmlJavaScriptExpression._cuteAt(address)

  @m_ownedObjects.GET
  def _getM_ownedObjects(self) -> Optional[QQmlData]:
    """
    Reads Qt's data member 'QQmlData * QQmlContextData::m_ownedObjects'.
    """
    #  reads the data member QQmlData * QQmlContextData::m_ownedObjects
    address = self.uglySide.call(
        'ritual_get_15QQmlContextData14m_ownedObjects',
    )
    from . import QQmlData
    return QQmlData._cuteAt(address)

  @m_contextGuards.GET
  def _getM_contextGuards(self) -> Optional[QQmlGuardedContextData]:
    """
    Reads Qt's data member 'QQmlGuardedContextData *
    QQmlContextData::m_contextGuards'.
    """
    #  reads the data member QQmlGuardedContextData *
    #      QQmlContextData::m_contextGuards
    address = self.uglySide.call(
        'ritual_get_15QQmlContextData15m_contextGuards',
    )
    from . import QQmlGuardedContextData
    return QQmlGuardedContextData._cuteAt(address)

  @m_idValues.GET
  def _getM_idValues(self) -> Optional[ContextGuard]:
    """
    Reads Qt's data member 'QQmlContextData::ContextGuard *
    QQmlContextData::m_idValues'.
    """
    #  reads the data member ContextGuard * QQmlContextData::m_idValues
    address = self.uglySide.call('ritual_get_15QQmlContextData10m_idValues')
    return QQmlContextData.ContextGuard._cuteAt(address)

  @m_idValueCount.GET
  def _getM_idValueCount(self) -> int:
    """
    Reads Qt's data member 'int QQmlContextData::m_idValueCount'.
    """
    #  reads the data member int QQmlContextData::m_idValueCount
    return self.uglySide.call('ritual_get_15QQmlContextData14m_idValueCount')

  @m_componentAttacheds.GET
  def _getM_componentAttacheds(self) -> Optional[QQmlComponentAttached]:
    """
    Reads Qt's data member 'QQmlComponentAttached *
    QQmlContextData::m_componentAttacheds'.
    """
    #  reads the data member QQmlComponentAttached *
    #      QQmlContextData::m_componentAttacheds
    address = self.uglySide.call(
        'ritual_get_15QQmlContextData20m_componentAttacheds',
    )
    from . import QQmlComponentAttached
    return QQmlComponentAttached._cuteAt(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QQmlContextData::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#count
    """
    #  int QQmlContextData::count() const
    return self.uglySide.call('ritual_ZNK15QQmlContextData5countEv')

  def refCount(self) -> int:
    """
    Calls Qt's 'int QQmlContextData::refCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#refCount
    """
    #  int QQmlContextData::refCount() const
    return self.uglySide.call('ritual_ZNK15QQmlContextData8refCountEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#isValid
    """
    #  bool QQmlContextData::isValid() const
    return self.uglySide.call('ritual_ZNK15QQmlContextData7isValidEv')

  def isInternal(self) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::isInternal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#isInternal
    """
    #  bool QQmlContextData::isInternal() const
    return self.uglySide.call('ritual_ZNK15QQmlContextData10isInternalEv')

  def isJSContext(self) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::isJSContext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#isJSContext
    """
    #  bool QQmlContextData::isJSContext() const
    return self.uglySide.call('ritual_ZNK15QQmlContextData11isJSContextEv')

  def isPragmaLibraryContext(self) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::isPragmaLibraryContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#isPragmaLibraryContext
    """
    #  bool QQmlContextData::isPragmaLibraryContext() const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData22isPragmaLibraryContextEv',
    )

  def ownedObjects(self) -> Optional[QQmlData]:
    """
    Calls Qt's 'QQmlData *QQmlContextData::ownedObjects() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#ownedObjects

    Returns
    -------

    Optional[QQmlData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlData *QQmlContextData::ownedObjects() const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData12ownedObjectsEv',
    )
    from . import QQmlData
    return QQmlData._cuteAt(address)

  @overload(QUrl)
  def resolvedUrl(self, src: QUrl) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlContextData::resolvedUrl(const QUrl &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#resolvedUrl

    Parameters
    ----------

    src : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlContextData::resolvedUrl(const QUrl &a0) const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData11resolvedUrlERK4QUrl',
        self._valueOf(src),
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def contextObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlContextData::contextObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#contextObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlContextData::contextObject() const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData13contextObjectEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def engine(self) -> Optional[QQmlEngine]:
    """
    Calls Qt's 'QQmlEngine *QQmlContextData::engine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#engine

    Returns
    -------

    Optional[QQmlEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlEngine *QQmlContextData::engine() const
    address = self.uglySide.call('ritual_ZNK15QQmlContextData6engineEv')
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  def publicContext(self) -> Optional[QQmlContext]:
    """
    Calls Qt's 'QQmlContext *QQmlContextData::publicContext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#publicContext

    Returns
    -------

    Optional[QQmlContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContext *QQmlContextData::publicContext() const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData13publicContextEv',
    )
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  @overload(str)
  def propertyIndex(self, name: str) -> int:
    """
    Calls Qt's 'int QQmlContextData::propertyIndex(const QString &name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#propertyIndex

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QQmlContextData::propertyIndex(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData13propertyIndexERK7QString', name,
    )

  @overload(WAIT['QV4.Heap.String'])
  @overload(NoneType)
  def propertyIndex(self, name: Optional[QV4.Heap.String]) -> int:
    """
    Calls Qt's 'int QQmlContextData::propertyIndex(QV4::Heap::String *name)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#propertyIndex

    Parameters
    ----------

    name : Optional[QV4.Heap.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQmlContextData::propertyIndex(QV4::Heap::String *name) const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData13propertyIndexEPN3QV44Heap6StringE',
        self._addressOf(name),
    )

  def expressions(self) -> Optional[QQmlJavaScriptExpression]:
    """
    Calls Qt's 'QQmlJavaScriptExpression *QQmlContextData::expressions()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#expressions

    Returns
    -------

    Optional[QQmlJavaScriptExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlJavaScriptExpression *QQmlContextData::expressions() const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData11expressionsEv',
    )
    from . import QQmlJavaScriptExpression
    return QQmlJavaScriptExpression._cuteAt(address)

  def numIdValues(self) -> int:
    """
    Calls Qt's 'int QQmlContextData::numIdValues() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#numIdValues
    """
    #  int QQmlContextData::numIdValues() const
    return self.uglySide.call('ritual_ZNK15QQmlContextData11numIdValuesEv')

  @overload(int)
  def isIdValueSet(self, index: int) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::isIdValueSet(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#isIdValueSet

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool QQmlContextData::isIdValueSet(int index) const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData12isIdValueSetEi', index,
    )

  @overload(int)
  def idValueBindings(self, index: int) -> Optional[QQmlNotifier]:
    """
    Calls Qt's 'QQmlNotifier *QQmlContextData::idValueBindings(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#idValueBindings

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQmlNotifier]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlNotifier *QQmlContextData::idValueBindings(int index) const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData15idValueBindingsEi', index,
    )
    from . import QQmlNotifier
    return QQmlNotifier._cuteAt(address)

  @overload(int)
  def idValue(self, index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlContextData::idValue(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#idValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlContextData::idValue(int index) const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData7idValueEi', index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def findObjectId(self, obj: Optional[QObject]) -> str:
    """
    Calls Qt's 'QString QQmlContextData::findObjectId(const QObject *obj)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#findObjectId

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlContextData::findObjectId(const QObject *obj) const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData12findObjectIdEPK7QObject',
        self._addressOf(obj, 'QObject'),
    )

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlContextData::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlContextData::url() const
    address = self.uglySide.call('ritual_ZNK15QQmlContextData3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def urlString(self) -> str:
    """
    Calls Qt's 'QString QQmlContextData::urlString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#urlString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlContextData::urlString() const
    return self.uglySide.call('ritual_ZNK15QQmlContextData9urlStringEv')

  def baseUrlString(self) -> str:
    """
    Calls Qt's 'QString QQmlContextData::baseUrlString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#baseUrlString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlContextData::baseUrlString() const
    return self.uglySide.call('ritual_ZNK15QQmlContextData13baseUrlStringEv')

  def baseUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlContextData::baseUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#baseUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlContextData::baseUrl() const
    address = self.uglySide.call('ritual_ZNK15QQmlContextData7baseUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def incubator(self) -> Optional[QQmlIncubatorPrivate]:
    """
    Calls Qt's 'QQmlIncubatorPrivate *QQmlContextData::incubator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#incubator

    Returns
    -------

    Optional[QQmlIncubatorPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlIncubatorPrivate *QQmlContextData::incubator() const
    address = self.uglySide.call('ritual_ZNK15QQmlContextData9incubatorEv')
    from . import QQmlIncubatorPrivate
    return QQmlIncubatorPrivate._cuteAt(address)

  def extraObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlContextData::extraObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#extraObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlContextData::extraObject() const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData11extraObjectEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def isRootObjectInCreation(self) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::isRootObjectInCreation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#isRootObjectInCreation
    """
    #  bool QQmlContextData::isRootObjectInCreation() const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData22isRootObjectInCreationEv',
    )

  def importedScripts(self) -> int:
    """
    Calls Qt's 'QV4::ReturnedValue QQmlContextData::importedScripts() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#importedScripts
    """
    #  QV4::ReturnedValue QQmlContextData::importedScripts() const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData15importedScriptsEv',
    )

  def hasUnresolvedNames(self) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::hasUnresolvedNames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#hasUnresolvedNames
    """
    #  bool QQmlContextData::hasUnresolvedNames() const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData18hasUnresolvedNamesEv',
    )

  def componentAttacheds(self) -> Optional[QQmlComponentAttached]:
    """
    Calls Qt's 'QQmlComponentAttached *QQmlContextData::componentAttacheds()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#componentAttacheds

    Returns
    -------

    Optional[QQmlComponentAttached]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlComponentAttached *QQmlContextData::componentAttacheds() const
    address = self.uglySide.call(
        'ritual_ZNK15QQmlContextData18componentAttachedsEv',
    )
    from . import QQmlComponentAttached
    return QQmlComponentAttached._cuteAt(address)

  def valueTypesAreAddressable(self) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::valueTypesAreAddressable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#valueTypesAreAddressable
    """
    #  bool QQmlContextData::valueTypesAreAddressable() const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData24valueTypesAreAddressableEv',
    )

  def valueTypesAreAssertable(self) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::valueTypesAreAssertable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#valueTypesAreAssertable
    """
    #  bool QQmlContextData::valueTypesAreAssertable() const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData23valueTypesAreAssertableEv',
    )

  @overload(bool)
  def hasExpressionsToRun(self, isGlobalRefresh: bool) -> bool:
    """
    Calls Qt's 'bool QQmlContextData::hasExpressionsToRun(bool
    isGlobalRefresh) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#hasExpressionsToRun

    Parameters
    ----------

    isGlobalRefresh : bool
      Passed on as it is.
    """
    #  bool QQmlContextData::hasExpressionsToRun(bool isGlobalRefresh) const
    return self.uglySide.call(
        'ritual_ZNK15QQmlContextData19hasExpressionsToRunEb',
        isGlobalRefresh,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parent.SET
  def _setM_parent(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData * QQmlContextData::m_parent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException('m_parent', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData * QQmlContextData::m_parent
    self.uglySide.call(
        'ritual_set_15QQmlContextData8m_parent', self._addressOf(value),
    )

  @m_engine.SET
  def _setM_engine(self, value: QQmlEngine) -> None:
    """
    Writes Qt's data member 'QQmlEngine * QQmlContextData::m_engine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlEngine
    if not isinstance(value, (QQmlEngine, NoneType)):
      raise TypeException('m_engine', value, QQmlEngine, NoneType)
    #  writes the data member QQmlEngine * QQmlContextData::m_engine
    self.uglySide.call(
        'ritual_set_15QQmlContextData8m_engine', self._addressOf(value),
    )

  @m_refCount.SET
  def _setM_refCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlContextData::m_refCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_refCount', value, int)
    #  writes the data member quint32 QQmlContextData::m_refCount
    self.uglySide.call('ritual_set_15QQmlContextData10m_refCount', value)

  @m_isInternal.SET
  def _setM_isInternal(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlContextData::m_isInternal'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isInternal', value, int)
    #  writes the data member quint32 QQmlContextData::m_isInternal
    self.uglySide.call('ritual_set_15QQmlContextData12m_isInternal', value)

  @m_isJSContext.SET
  def _setM_isJSContext(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlContextData::m_isJSContext'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isJSContext', value, int)
    #  writes the data member quint32 QQmlContextData::m_isJSContext
    self.uglySide.call('ritual_set_15QQmlContextData13m_isJSContext', value)

  @m_isPragmaLibraryContext.SET
  def _setM_isPragmaLibraryContext(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQmlContextData::m_isPragmaLibraryContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isPragmaLibraryContext', value, int)
    #  writes the data member quint32
    #      QQmlContextData::m_isPragmaLibraryContext
    self.uglySide.call(
        'ritual_set_15QQmlContextData24m_isPragmaLibraryContext', value,
    )

  @m_unresolvedNames.SET
  def _setM_unresolvedNames(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlContextData::m_unresolvedNames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_unresolvedNames', value, int)
    #  writes the data member quint32 QQmlContextData::m_unresolvedNames
    self.uglySide.call(
        'ritual_set_15QQmlContextData17m_unresolvedNames', value,
    )

  @m_hasEmittedDestruction.SET
  def _setM_hasEmittedDestruction(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQmlContextData::m_hasEmittedDestruction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hasEmittedDestruction', value, int)
    #  writes the data member quint32
    #      QQmlContextData::m_hasEmittedDestruction
    self.uglySide.call(
        'ritual_set_15QQmlContextData23m_hasEmittedDestruction', value,
    )

  @m_isRootObjectInCreation.SET
  def _setM_isRootObjectInCreation(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQmlContextData::m_isRootObjectInCreation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isRootObjectInCreation', value, int)
    #  writes the data member quint32
    #      QQmlContextData::m_isRootObjectInCreation
    self.uglySide.call(
        'ritual_set_15QQmlContextData24m_isRootObjectInCreation', value,
    )

  @m_ownedByParent.SET
  def _setM_ownedByParent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlContextData::m_ownedByParent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_ownedByParent', value, int)
    #  writes the data member quint32 QQmlContextData::m_ownedByParent
    self.uglySide.call(
        'ritual_set_15QQmlContextData15m_ownedByParent', value,
    )

  @m_ownedByPublicContext.SET
  def _setM_ownedByPublicContext(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQmlContextData::m_ownedByPublicContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_ownedByPublicContext', value, int)
    #  writes the data member quint32 QQmlContextData::m_ownedByPublicContext
    self.uglySide.call(
        'ritual_set_15QQmlContextData22m_ownedByPublicContext', value,
    )

  @m_hasExtraObject.SET
  def _setM_hasExtraObject(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlContextData::m_hasExtraObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hasExtraObject', value, int)
    #  writes the data member quint32 QQmlContextData::m_hasExtraObject
    self.uglySide.call(
        'ritual_set_15QQmlContextData16m_hasExtraObject', value,
    )

  @m_hasWeakImportedScripts.SET
  def _setM_hasWeakImportedScripts(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQmlContextData::m_hasWeakImportedScripts'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_hasWeakImportedScripts', value, int)
    #  writes the data member quint32
    #      QQmlContextData::m_hasWeakImportedScripts
    self.uglySide.call(
        'ritual_set_15QQmlContextData24m_hasWeakImportedScripts', value,
    )

  @m_dummy.SET
  def _setM_dummy(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQmlContextData::m_dummy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dummy', value, int)
    #  writes the data member quint32 QQmlContextData::m_dummy
    self.uglySide.call('ritual_set_15QQmlContextData7m_dummy', value)

  @m_publicContext.SET
  def _setM_publicContext(self, value: QQmlContext) -> None:
    """
    Writes Qt's data member 'QQmlContext * QQmlContextData::m_publicContext'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlContext
    if not isinstance(value, (QQmlContext, NoneType)):
      raise TypeException('m_publicContext', value, QQmlContext, NoneType)
    #  writes the data member QQmlContext * QQmlContextData::m_publicContext
    self.uglySide.call(
        'ritual_set_15QQmlContextData15m_publicContext',
        self._addressOf(value),
    )

  @m_componentObjectIndex.SET
  def _setM_componentObjectIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlContextData::m_componentObjectIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_componentObjectIndex', value, int)
    #  writes the data member int QQmlContextData::m_componentObjectIndex
    self.uglySide.call(
        'ritual_set_15QQmlContextData22m_componentObjectIndex', value,
    )

  @m_contextObject.SET
  def _setM_contextObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQmlContextData::m_contextObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_contextObject', value, QObject, NoneType)
    #  writes the data member QObject * QQmlContextData::m_contextObject
    self.uglySide.call(
        'ritual_set_15QQmlContextData15m_contextObject',
        self._addressOf(value, 'QObject'),
    )

  @m_baseUrl.SET
  def _setM_baseUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlContextData::m_baseUrl'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_baseUrl', value, QUrl)
    #  writes the data member QUrl QQmlContextData::m_baseUrl
    self.uglySide.call(
        'ritual_set_15QQmlContextData9m_baseUrl', self._valueOf(value),
    )

  @m_baseUrlString.SET
  def _setM_baseUrlString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlContextData::m_baseUrlString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_baseUrlString', value, str)
    #  writes the data member QString QQmlContextData::m_baseUrlString
    self.uglySide.call(
        'ritual_set_15QQmlContextData15m_baseUrlString', value,
    )

  @m_childContexts.SET
  def _setM_childContexts(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData *
    QQmlContextData::m_childContexts'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException(
          'm_childContexts', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData *
    #      QQmlContextData::m_childContexts
    self.uglySide.call(
        'ritual_set_15QQmlContextData15m_childContexts',
        self._addressOf(value),
    )

  @m_nextChild.SET
  def _setM_nextChild(self, value: QQmlContextData) -> None:
    """
    Writes Qt's data member 'QQmlContextData * QQmlContextData::m_nextChild'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlContextData, NoneType)):
      raise TypeException('m_nextChild', value, QQmlContextData, NoneType)
    #  writes the data member QQmlContextData * QQmlContextData::m_nextChild
    self.uglySide.call(
        'ritual_set_15QQmlContextData11m_nextChild', self._addressOf(value),
    )

  @m_expressions.SET
  def _setM_expressions(self, value: QQmlJavaScriptExpression) -> None:
    """
    Writes Qt's data member 'QQmlJavaScriptExpression *
    QQmlContextData::m_expressions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJavaScriptExpression
    if not isinstance(value, (QQmlJavaScriptExpression, NoneType)):
      raise TypeException(
          'm_expressions', value, QQmlJavaScriptExpression, NoneType)
    #  writes the data member QQmlJavaScriptExpression *
    #      QQmlContextData::m_expressions
    self.uglySide.call(
        'ritual_set_15QQmlContextData13m_expressions',
        self._addressOf(value, 'QQmlJavaScriptExpression'),
    )

  @m_ownedObjects.SET
  def _setM_ownedObjects(self, value: QQmlData) -> None:
    """
    Writes Qt's data member 'QQmlData * QQmlContextData::m_ownedObjects'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlData
    if not isinstance(value, (QQmlData, NoneType)):
      raise TypeException('m_ownedObjects', value, QQmlData, NoneType)
    #  writes the data member QQmlData * QQmlContextData::m_ownedObjects
    self.uglySide.call(
        'ritual_set_15QQmlContextData14m_ownedObjects',
        self._addressOf(value),
    )

  @m_contextGuards.SET
  def _setM_contextGuards(self, value: QQmlGuardedContextData) -> None:
    """
    Writes Qt's data member 'QQmlGuardedContextData *
    QQmlContextData::m_contextGuards'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlGuardedContextData
    if not isinstance(value, (QQmlGuardedContextData, NoneType)):
      raise TypeException(
          'm_contextGuards', value, QQmlGuardedContextData, NoneType)
    #  writes the data member QQmlGuardedContextData *
    #      QQmlContextData::m_contextGuards
    self.uglySide.call(
        'ritual_set_15QQmlContextData15m_contextGuards',
        self._addressOf(value),
    )

  @m_idValues.SET
  def _setM_idValues(self, value: ContextGuard) -> None:
    """
    Writes Qt's data member 'QQmlContextData::ContextGuard *
    QQmlContextData::m_idValues'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlContextData.ContextGuard, NoneType)):
      raise TypeException(
          'm_idValues', value, QQmlContextData.ContextGuard, NoneType)
    #  writes the data member ContextGuard * QQmlContextData::m_idValues
    self.uglySide.call(
        'ritual_set_15QQmlContextData10m_idValues', self._addressOf(value),
    )

  @m_idValueCount.SET
  def _setM_idValueCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlContextData::m_idValueCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_idValueCount', value, int)
    #  writes the data member int QQmlContextData::m_idValueCount
    self.uglySide.call('ritual_set_15QQmlContextData14m_idValueCount', value)

  @m_componentAttacheds.SET
  def _setM_componentAttacheds(self, value: QQmlComponentAttached) -> None:
    """
    Writes Qt's data member 'QQmlComponentAttached *
    QQmlContextData::m_componentAttacheds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlComponentAttached
    if not isinstance(value, (QQmlComponentAttached, NoneType)):
      raise TypeException(
          'm_componentAttacheds', value, QQmlComponentAttached, NoneType)
    #  writes the data member QQmlComponentAttached *
    #      QQmlContextData::m_componentAttacheds
    self.uglySide.call(
        'ritual_set_15QQmlContextData20m_componentAttacheds',
        self._addressOf(value),
    )

  @overload(bool)
  def setInternal(self, isInternal: bool) -> None:
    """
    Calls Qt's 'void QQmlContextData::setInternal(bool isInternal)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#setInternal

    Parameters
    ----------

    isInternal : bool
      Passed on as it is.
    """
    #  void QQmlContextData::setInternal(bool isInternal)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData11setInternalEb', isInternal,
    )

  @overload(bool)
  def setJSContext(self, isJSContext: bool) -> None:
    """
    Calls Qt's 'void QQmlContextData::setJSContext(bool isJSContext)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#setJSContext

    Parameters
    ----------

    isJSContext : bool
      Passed on as it is.
    """
    #  void QQmlContextData::setJSContext(bool isJSContext)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData12setJSContextEb', isJSContext,
    )

  @overload(bool)
  def setPragmaLibraryContext(self, library: bool) -> None:
    """
    Calls Qt's 'void QQmlContextData::setPragmaLibraryContext(bool library)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setPragmaLibraryContext

    Parameters
    ----------

    library : bool
      Passed on as it is.
    """
    #  void QQmlContextData::setPragmaLibraryContext(bool library)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData23setPragmaLibraryContextEb', library,
    )

  @overload(QQmlData)
  @overload(NoneType)
  def setOwnedObjects(self, ownedObjects: Optional[QQmlData]) -> None:
    """
    Calls Qt's 'void QQmlContextData::setOwnedObjects(QQmlData
    *ownedObjects)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setOwnedObjects

    Parameters
    ----------

    ownedObjects : Optional[QQmlData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::setOwnedObjects(QQmlData *ownedObjects)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData15setOwnedObjectsEP8QQmlData',
        self._addressOf(ownedObjects),
    )

  @overload(QObject)
  @overload(NoneType)
  def setContextObject(self, contextObject: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlContextData::setContextObject(QObject
    *contextObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setContextObject

    Parameters
    ----------

    contextObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::setContextObject(QObject *contextObject)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData16setContextObjectEP7QObject',
        self._addressOf(contextObject, 'QObject'),
    )

  @overload(QQmlEngine)
  @overload(NoneType)
  def setEngine(self, engine: Optional[QQmlEngine]) -> None:
    """
    Calls Qt's 'void QQmlContextData::setEngine(QQmlEngine *engine)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#setEngine

    Parameters
    ----------

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::setEngine(QQmlEngine *engine)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData9setEngineEP10QQmlEngine',
        self._addressOf(engine),
    )

  @overload(QQmlJavaScriptExpression)
  @overload(NoneType)
  def setExpressions(
      self,
      expressions: Optional[QQmlJavaScriptExpression],
  ) -> None:
    """
    Calls Qt's 'void QQmlContextData::setExpressions(QQmlJavaScriptExpression
    *expressions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setExpressions

    Parameters
    ----------

    expressions : Optional[QQmlJavaScriptExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::setExpressions(QQmlJavaScriptExpression
    #      *expressions)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData14setExpressionsEP24QQmlJavaScriptExpres'
        'sion',
        self._addressOf(expressions, 'QQmlJavaScriptExpression'),
    )

  @overload(int, QObject)
  @overload(int, NoneType)
  def setIdValue(self, index: int, idValue: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlContextData::setIdValue(int index, QObject
    *idValue)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#setIdValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    idValue : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::setIdValue(int index, QObject *idValue)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData10setIdValueEiP7QObject',
        index, self._addressOf(idValue, 'QObject'),
    )

  @overload(str)
  def setBaseUrlString(self, baseUrlString: str) -> None:
    """
    Calls Qt's 'void QQmlContextData::setBaseUrlString(const QString
    &baseUrlString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setBaseUrlString

    Parameters
    ----------

    baseUrlString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlContextData::setBaseUrlString(const QString &baseUrlString)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData16setBaseUrlStringERK7QString',
        baseUrlString,
    )

  @overload(QUrl)
  def setBaseUrl(self, baseUrl: QUrl) -> None:
    """
    Calls Qt's 'void QQmlContextData::setBaseUrl(const QUrl &baseUrl)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#setBaseUrl

    Parameters
    ----------

    baseUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQmlContextData::setBaseUrl(const QUrl &baseUrl)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData10setBaseUrlERK4QUrl',
        self._valueOf(baseUrl),
    )

  @overload(QQmlIncubatorPrivate)
  @overload(NoneType)
  def setIncubator(self, incubator: Optional[QQmlIncubatorPrivate]) -> None:
    """
    Calls Qt's 'void QQmlContextData::setIncubator(QQmlIncubatorPrivate
    *incubator)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#setIncubator

    Parameters
    ----------

    incubator : Optional[QQmlIncubatorPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::setIncubator(QQmlIncubatorPrivate *incubator)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData12setIncubatorEP20QQmlIncubatorPrivate',
        self._addressOf(incubator),
    )

  @overload(QObject)
  @overload(NoneType)
  def setExtraObject(self, extraObject: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlContextData::setExtraObject(QObject *extraObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setExtraObject

    Parameters
    ----------

    extraObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::setExtraObject(QObject *extraObject)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData14setExtraObjectEP7QObject',
        self._addressOf(extraObject, 'QObject'),
    )

  @overload(bool)
  def setRootObjectInCreation(self, rootInCreation: bool) -> None:
    """
    Calls Qt's 'void QQmlContextData::setRootObjectInCreation(bool
    rootInCreation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setRootObjectInCreation

    Parameters
    ----------

    rootInCreation : bool
      Passed on as it is.
    """
    #  void QQmlContextData::setRootObjectInCreation(bool rootInCreation)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData23setRootObjectInCreationEb',
        rootInCreation,
    )

  @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
  @overload(NoneType, WAIT['QV4.Value'])
  def setImportedScripts(
      self,
      engine: Optional[QV4.ExecutionEngine],
      scripts: QV4.Value,
  ) -> None:
    """
    Calls Qt's 'void QQmlContextData::setImportedScripts(QV4::ExecutionEngine
    *engine, QV4::Value scripts)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setImportedScripts

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scripts : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  void QQmlContextData::setImportedScripts(QV4::ExecutionEngine *engine,
    #      QV4::Value scripts)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData18setImportedScriptsEPN3QV415ExecutionEn'
        'gineENS0_5ValueE',
        self._addressOf(engine), self._valueOf(scripts),
    )

  @overload(WAIT['QV4.ExecutionEngine'], int)
  @overload(NoneType, int)
  def setImportedScripts(
      self,
      engine: Optional[QV4.ExecutionEngine],
      scripts: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlContextData::setImportedScripts(QV4::ExecutionEngine
    *engine, QV4::ReturnedValue scripts)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setImportedScripts

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scripts : int
      Passed on as it is.
    """
    #  void QQmlContextData::setImportedScripts(QV4::ExecutionEngine *engine,
    #      QV4::ReturnedValue scripts)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData18setImportedScriptsEPN3QV415ExecutionEn'
        'gineEy',
        self._addressOf(engine), scripts,
    )

  @overload(bool)
  def setUnresolvedNames(self, hasUnresolvedNames: bool) -> None:
    """
    Calls Qt's 'void QQmlContextData::setUnresolvedNames(bool
    hasUnresolvedNames)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#setUnresolvedNames

    Parameters
    ----------

    hasUnresolvedNames : bool
      Passed on as it is.
    """
    #  void QQmlContextData::setUnresolvedNames(bool hasUnresolvedNames)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData18setUnresolvedNamesEb',
        hasUnresolvedNames,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQmlContextData::QQmlContextData(Ownership ownership, QQmlContext
    *publicContext, const QQmlRefPointer<QQmlContextData> &parent, QQmlEngine
    *engine)': names 'QQmlRefPointer<QQmlContextData>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.__init__' has no cute function yet. Qt's "
        "'QQmlContextData::QQmlContextData(Ownership ownership, QQmlContext "
        "*publicContext, const QQmlRefPointer<QQmlContextData> &parent, "
        "QQmlEngine *engine)': names 'QQmlRefPointer<QQmlContextData>', "
        "which has no cute class yet.")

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

  def addref(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::addref() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#addref
    """
    #  void QQmlContextData::addref() const
    self.uglySide.call('ritual_ZNK15QQmlContextData6addrefEv')

  def release(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::release() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#release
    """
    #  void QQmlContextData::release() const
    self.uglySide.call('ritual_ZNK15QQmlContextData7releaseEv')

  def emitDestruction(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::emitDestruction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#emitDestruction
    """
    #  void QQmlContextData::emitDestruction()
    self.uglySide.call('ritual_ZN15QQmlContextData15emitDestructionEv')

  def clearExpressions(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearExpressions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#clearExpressions
    """
    #  void QQmlContextData::clearExpressions()
    self.uglySide.call('ritual_ZN15QQmlContextData16clearExpressionsEv')

  def clearContextRecursively(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearContextRecursively()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#clearContextRecursively
    """
    #  void QQmlContextData::clearContextRecursively()
    self.uglySide.call(
        'ritual_ZN15QQmlContextData23clearContextRecursivelyEv',
    )

  def clearChildrenAndSiblings(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearChildrenAndSiblings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#clearChildrenAndSiblings
    """
    #  void QQmlContextData::clearChildrenAndSiblings()
    self.uglySide.call(
        'ritual_ZN15QQmlContextData24clearChildrenAndSiblingsEv',
    )

  def clearImportedScripts(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearImportedScripts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#clearImportedScripts
    """
    #  void QQmlContextData::clearImportedScripts()
    self.uglySide.call('ritual_ZN15QQmlContextData20clearImportedScriptsEv')

  def clearOwnedObjects(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearOwnedObjects()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#clearOwnedObjects
    """
    #  void QQmlContextData::clearOwnedObjects()
    self.uglySide.call('ritual_ZN15QQmlContextData17clearOwnedObjectsEv')

  def clearContextGuards(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearContextGuards()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#clearContextGuards
    """
    #  void QQmlContextData::clearContextGuards()
    self.uglySide.call('ritual_ZN15QQmlContextData18clearContextGuardsEv')

  def clearIdValues(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearIdValues()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#clearIdValues
    """
    #  void QQmlContextData::clearIdValues()
    self.uglySide.call('ritual_ZN15QQmlContextData13clearIdValuesEv')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#invalidate
    """
    #  void QQmlContextData::invalidate()
    self.uglySide.call('ritual_ZN15QQmlContextData10invalidateEv')

  def clearParent(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearParent()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#clearParent
    """
    #  void QQmlContextData::clearParent()
    self.uglySide.call('ritual_ZN15QQmlContextData11clearParentEv')

  def refreshExpressions(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::refreshExpressions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#refreshExpressions
    """
    #  void QQmlContextData::refreshExpressions()
    self.uglySide.call('ritual_ZN15QQmlContextData18refreshExpressionsEv')

  @overload(QQmlData)
  @overload(NoneType)
  def addOwnedObject(self, ownedObject: Optional[QQmlData]) -> None:
    """
    Calls Qt's 'void QQmlContextData::addOwnedObject(QQmlData *ownedObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#addOwnedObject

    Parameters
    ----------

    ownedObject : Optional[QQmlData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::addOwnedObject(QQmlData *ownedObject)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData14addOwnedObjectEP8QQmlData',
        self._addressOf(ownedObject),
    )

  @overload(QQmlData, QmlObjectKind)
  @overload(NoneType, QmlObjectKind)
  def installContext(
      self,
      ddata: Optional[QQmlData],
      kind: QmlObjectKind,
  ) -> None:
    """
    Calls Qt's 'void QQmlContextData::installContext(QQmlData *ddata,
    QmlObjectKind kind)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#installContext

    Parameters
    ----------

    ddata : Optional[QQmlData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    kind : QmlObjectKind
      Passed on as its number.
    """
    #  void QQmlContextData::installContext(QQmlData *ddata, QmlObjectKind
    #      kind)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData14installContextEP8QQmlDataNS_13QmlObjec'
        'tKindE',
        self._addressOf(ddata), kind.value,
    )

  def asQQmlContext(self) -> Optional[QQmlContext]:
    """
    Calls Qt's 'QQmlContext *QQmlContextData::asQQmlContext()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#asQQmlContext

    Returns
    -------

    Optional[QQmlContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContext *QQmlContextData::asQQmlContext()
    address = self.uglySide.call(
        'ritual_ZN15QQmlContextData13asQQmlContextEv',
    )
    from . import QQmlContext
    return QQmlContext._cuteAt(address)

  def asQQmlContextPrivate(self) -> Optional[QQmlContextPrivate]:
    """
    Calls Qt's 'QQmlContextPrivate *QQmlContextData::asQQmlContextPrivate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#asQQmlContextPrivate

    Returns
    -------

    Optional[QQmlContextPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlContextPrivate *QQmlContextData::asQQmlContextPrivate()
    address = self.uglySide.call(
        'ritual_ZN15QQmlContextData20asQQmlContextPrivateEv',
    )
    from . import QQmlContextPrivate
    return QQmlContextPrivate._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def deepClearContextObject(self, contextObject: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlContextData::deepClearContextObject(QObject
    *contextObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#deepClearContextObject

    Parameters
    ----------

    contextObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::deepClearContextObject(QObject *contextObject)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData22deepClearContextObjectEP7QObject',
        self._addressOf(contextObject, 'QObject'),
    )

  def clearPublicContext(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::clearPublicContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#clearPublicContext
    """
    #  void QQmlContextData::clearPublicContext()
    self.uglySide.call('ritual_ZN15QQmlContextData18clearPublicContextEv')

  @overload(str, int)
  def addPropertyNameAndIndex(self, name: str, index: int) -> None:
    """
    Calls Qt's 'void QQmlContextData::addPropertyNameAndIndex(const QString
    &name, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#addPropertyNameAndIndex

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    index : int
      Passed on as it is.
    """
    #  void QQmlContextData::addPropertyNameAndIndex(const QString &name, int
    #      index)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData23addPropertyNameAndIndexERK7QStringi',
        name, index,
    )

  def takeExpressions(self) -> Optional[QQmlJavaScriptExpression]:
    """
    Calls Qt's 'QQmlJavaScriptExpression
    *QQmlContextData::takeExpressions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#takeExpressions

    Returns
    -------

    Optional[QQmlJavaScriptExpression]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlJavaScriptExpression *QQmlContextData::takeExpressions()
    address = self.uglySide.call(
        'ritual_ZN15QQmlContextData15takeExpressionsEv',
    )
    from . import QQmlJavaScriptExpression
    return QQmlJavaScriptExpression._cuteAt(address)

  @overload(QQmlComponentAttached)
  @overload(NoneType)
  def addComponentAttached(
      self,
      attached: Optional[QQmlComponentAttached],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlContextData::addComponentAttached(QQmlComponentAttached *attached)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#addComponentAttached

    Parameters
    ----------

    attached : Optional[QQmlComponentAttached]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::addComponentAttached(QQmlComponentAttached
    #      *attached)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData20addComponentAttachedEP21QQmlComponentA'
        'ttached',
        self._addressOf(attached),
    )

  @overload(QQmlJavaScriptExpression)
  @overload(NoneType)
  def addExpression(
      self,
      expression: Optional[QQmlJavaScriptExpression],
  ) -> None:
    """
    Calls Qt's 'void QQmlContextData::addExpression(QQmlJavaScriptExpression
    *expression)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlcontextdata.html#addExpression

    Parameters
    ----------

    expression : Optional[QQmlJavaScriptExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::addExpression(QQmlJavaScriptExpression
    #      *expression)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData13addExpressionEP24QQmlJavaScriptExpress'
        'ion',
        self._addressOf(expression, 'QQmlJavaScriptExpression'),
    )

  @overload(bool)
  def refreshExpressionsRecursive(self, isGlobal: bool) -> None:
    """
    Calls Qt's 'void QQmlContextData::refreshExpressionsRecursive(bool
    isGlobal)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#refreshExpressionsRecursive

    Parameters
    ----------

    isGlobal : bool
      Passed on as it is.
    """
    #  void QQmlContextData::refreshExpressionsRecursive(bool isGlobal)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData27refreshExpressionsRecursiveEb',
        isGlobal,
    )

  @overload(QQmlJavaScriptExpression)
  @overload(NoneType)
  def refreshExpressionsRecursive(
      self,
      a0: Optional[QQmlJavaScriptExpression],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlContextData::refreshExpressionsRecursive(QQmlJavaScriptExpression
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#refreshExpressionsRecursive

    Parameters
    ----------

    a0 : Optional[QQmlJavaScriptExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlContextData::refreshExpressionsRecursive(
    #      QQmlJavaScriptExpression *a0)
    self.uglySide.call(
        'ritual_ZN15QQmlContextData27refreshExpressionsRecursiveEP24QQmlJav'
        'aScriptExpression',
        self._addressOf(a0, 'QQmlJavaScriptExpression'),
    )

  def initPropertyNames(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::initPropertyNames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#initPropertyNames
    """
    #  void QQmlContextData::initPropertyNames() const
    self.uglySide.call('ritual_ZNK15QQmlContextData17initPropertyNamesEv')

  def ensurePropertyNames(self) -> None:
    """
    Calls Qt's 'void QQmlContextData::ensurePropertyNames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlcontextdata.html#ensurePropertyNames
    """
    #  void QQmlContextData::ensurePropertyNames() const
    self.uglySide.call('ritual_ZNK15QQmlContextData19ensurePropertyNamesEv')

  @staticmethod
  def childContexts(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::childContexts()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.childContexts' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> QQmlContextData::childContexts() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def createChild(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::createChild(const
    QQmlRefPointer<QQmlContextData> &parent)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.createChild' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> "
        "QQmlContextData::createChild(const QQmlRefPointer<QQmlContextData> "
        "&parent)': names 'QQmlRefPointer<QQmlContextData>', which has no "
        "cute class yet.")

  @staticmethod
  def createRefCounted(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlContextData::createRefCounted(const QQmlRefPointer<QQmlContextData>
    &parent)': names 'QQmlRefPointer<QQmlContextData>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.createRefCounted' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> "
        "QQmlContextData::createRefCounted(const "
        "QQmlRefPointer<QQmlContextData> &parent)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def get(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::get(QQmlContext
    *context)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.get' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> QQmlContextData::get(QQmlContext "
        "*context)': gives a type Python has no way to take yet.")

  @staticmethod
  def imports(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlTypeNameCache> QQmlContextData::imports()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.imports' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlTypeNameCache> QQmlContextData::imports() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def initFromTypeCompilationUnit(*__, **_) -> Never:
    """
    Qt's 'void QQmlContextData::initFromTypeCompilationUnit(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, int
    subComponentIndex)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.initFromTypeCompilationUnit' has no cute function "
        "yet. Qt's 'void QQmlContextData::initFromTypeCompilationUnit(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit, int "
        "subComponentIndex)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")

  @staticmethod
  def linkedContext(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::linkedContext()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.linkedContext' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> QQmlContextData::linkedContext() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def nextChild(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::nextChild()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.nextChild' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> QQmlContextData::nextChild() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def parent(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData> QQmlContextData::parent() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.parent' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> QQmlContextData::parent() const': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def propertyName(*__, **_) -> Never:
    """
    Qt's 'QString QQmlContextData::propertyName(int index) const': leans on
    'QString QV4::IdentifierHash::toString<QString>(QV4::PropertyKey) const',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlContextData.propertyName' has no cute function yet. Qt's "
        "'QString QQmlContextData::propertyName(int index) const': leans on "
        "'QString QV4::IdentifierHash::toString<QString>(QV4::PropertyKey) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setChildContexts(*__, **_) -> Never:
    """
    Qt's 'void QQmlContextData::setChildContexts(const
    QQmlRefPointer<QQmlContextData> &childContexts)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.setChildContexts' has no cute function yet. Qt's "
        "'void QQmlContextData::setChildContexts(const "
        "QQmlRefPointer<QQmlContextData> &childContexts)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def setImports(*__, **_) -> Never:
    """
    Qt's 'void QQmlContextData::setImports(const
    QQmlRefPointer<QQmlTypeNameCache> &imports)': names
    'QQmlRefPointer<QQmlTypeNameCache>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.setImports' has no cute function yet. Qt's 'void "
        "QQmlContextData::setImports(const "
        "QQmlRefPointer<QQmlTypeNameCache> &imports)': names "
        "'QQmlRefPointer<QQmlTypeNameCache>', which has no cute class yet.")

  @staticmethod
  def setLinkedContext(*__, **_) -> Never:
    """
    Qt's 'void QQmlContextData::setLinkedContext(const
    QQmlRefPointer<QQmlContextData> &context)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.setLinkedContext' has no cute function yet. Qt's "
        "'void QQmlContextData::setLinkedContext(const "
        "QQmlRefPointer<QQmlContextData> &context)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def setTypeCompilationUnit(*__, **_) -> Never:
    """
    Qt's 'void QQmlContextData::setTypeCompilationUnit(const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.setTypeCompilationUnit' has no cute function yet. "
        "Qt's 'void QQmlContextData::setTypeCompilationUnit(const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &unit)': names "
        "'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no "
        "cute class yet.")

  @staticmethod
  def takeChildContexts(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlContextData::takeChildContexts()': gives a type Python has no way to
    take yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.takeChildContexts' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> "
        "QQmlContextData::takeChildContexts()': gives a type Python has no "
        "way to take yet.")

  @staticmethod
  def typeCompilationUnit(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QV4::ExecutableCompilationUnit>
    QQmlContextData::typeCompilationUnit() const': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQmlContextData.typeCompilationUnit' has no cute function yet. "
        "Qt's 'QQmlRefPointer<QV4::ExecutableCompilationUnit> "
        "QQmlContextData::typeCompilationUnit() const': gives a type Python "
        "has no way to take yet.")
