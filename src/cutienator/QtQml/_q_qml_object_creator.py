"""
QQmlObjectCreator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlObjectCreator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlData, QQmlPropertyCache, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from . import QQmlInstantiationInterrupt, QQmlProperty, QQmlPropertyData
  from . import QQmlPropertyPrivate, RequiredProperties
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlInstantiationInterrupt = WAIT['QQmlInstantiationInterrupt']
  QQmlProperty = WAIT['QQmlProperty']
  QQmlPropertyData = WAIT['QQmlPropertyData']
  QQmlPropertyPrivate = WAIT['QQmlPropertyPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlObjectCreator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlObjectCreator: a plain Python object standing in
  front of one C++ QQmlObjectCreator.

  What exists
  -----------

  Every function of Qt's QQmlObjectCreator that has a ritual and that Python
  can call so far, 32 names in all: 'tr', 'create',
  'populateDeferredProperties', 'populateDeferredBinding',
  'populateDeferredInstance', 'finalizePopulateDeferred', 'finalize',
  'clear', 'componentAttachment', 'requiredProperties',
  'componentHadTopLevelRequiredProperties', 'removePendingBinding',
  'initializeDData', 'initializePropertyCache', 'initializeParent',
  'populateInstanceAndAliasBindings', 'createInstance',
  'initializeComponent', 'initializeComposite', 'initializeNonComposite',
  'populateInstance', 'populateDeferred', 'setupBindings',
  'setPropertyBinding', 'setPropertyValue', 'setupFunctions', 'stringAt',
  'recordError', 'registerObjectWithContextById', 'currentQmlContext',
  'resolvedType', 'registerPostHocRequiredProperties'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQmlObjectCreator that Python can read are
  attributes, 19 in all: 'errors', 'engine', 'v4', 'm_inlineComponentName',
  'qmlUnit', 'propertyCaches', 'topLevelCreator', 'isContextObject',
  'incubator', '_qobject', '_scopeObject', '_bindingTarget',
  '_valueTypeProperty', '_compiledObjectIndex', '_compiledObject', '_ddata',
  '_propertyCache', '_vmeMetaObject', '_qmlContext'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlObjectCreator::QQmlObjectCreator(const
    QQmlRefPointer<QQmlContextData> &parentContext, const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QQmlRefPointer<QQmlContextData> &creationContext, const QString
    &inlineComponentName, QQmlIncubatorPrivate *incubator)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QQmlObjectCreator::~QQmlObjectCreator()': the destructor: Python
    never removes a C++ QQmlObjectCreator.
  - Qt's 'void QQmlObjectCreator::beginPopulateDeferred(const
    QQmlRefPointer<QQmlContextData> &context)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'QObject *QQmlObjectCreator::createObjectInContext(int objectIndex,
    QObject *parent, const QQmlRefPointer<QQmlContextData>
    &existingContext)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.
  - Qt's 'QQmlRefPointer<QQmlContextData> QQmlObjectCreator::rootContext()
    const': gives a type Python has no way to take yet.
  - Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlObjectCreator::parentContextData() const': gives a type Python has no
    way to take yet.
  - Qt's 'std::vector<QQmlGuard<QObject>>
    &QQmlObjectCreator::allCreatedObjects()': gives
    'std::vector<QQmlGuard<QObject>>', which has no cute class yet.
  - Qt's 'QQmlComponent *QQmlObjectCreator::createComponent(QQmlEngine
    *engine, QV4::ExecutableCompilationUnit *compilationUnit, int index,
    QObject *parent, const QQmlRefPointer<QQmlContextData> &context)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'void QQmlObjectCreator::repopulateBindings(int index, QObject
    *instance, const QQmlRefPointer<QQmlContextData> &instanceContext,
    InitFlags flags)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.
  - Qt's 'QQmlObjectCreator::QQmlObjectCreator(const
    QQmlRefPointer<QQmlContextData> &contextData, const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QString inlineComponentName, QQmlObjectCreatorSharedState
    *inheritedSharedState, bool isContextObject)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
  - Qt's 'void QQmlObjectCreator::init(const QQmlRefPointer<QQmlContextData>
    &parentContext)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.

  What has no ritual
  ------------------

  1 of the 45 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQmlObjectCreator is created at the first use, not by
    'QQmlObjectCreator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlObjectCreator.
  - Each name of Qt's QQmlObjectCreator that has no cute function yet,
    '__init__', 'allCreatedObjects', 'beginPopulateDeferred',
    'createComponent', 'createObjectInContext', 'doPopulateDeferred', 'init',
    'parentContextData', 'repopulateBindings', 'rootContext', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlObjectCreator, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class BindingMode(CuteFlags):
    """
    The flags enum 'QQmlObjectCreator::BindingMode' of Qt, with the 4 names
    Qt gives in it. Qt names the type of its combinations
    'QQmlObjectCreator::BindingSetupFlags'.
    """

    ApplyNone = 0x0
    ApplyImmediate = 0x1
    ApplyDeferred = 0x2
    ApplyAll = 0x3

  BindingSetupFlags = BindingMode

  class CreationFlags(CuteNum):
    """
    The enum 'QQmlObjectCreator::CreationFlags' of Qt, with the 2 names Qt
    gives in it.
    """

    NormalObject = Kee[int](1)
    InlineComponent = Kee[int](2)

  class InitFlag(CuteFlags, number='unsigned char', scoped=True):
    """
    The flags enum 'QQmlObjectCreator::InitFlag' of Qt, with the 4 names Qt
    gives in it. Qt names the type of its combinations
    'QQmlObjectCreator::InitFlags'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    NULL = 0x0
    IsDocumentRoot = 0x1
    IsContextObject = 0x2
    IsImplicitComponent = 0x4

  InitFlags = InitFlag

  class Phase(CuteNum):
    """
    The enum 'QQmlObjectCreator::Phase' of Qt, with the 6 names Qt gives in
    it.
    """

    Startup = Kee[int](0)
    CreatingObjects = Kee[int](1)
    CreatingObjectsPhase2 = Kee[int](2)
    ObjectsCreated = Kee[int](3)
    Finalizing = Kee[int](4)
    Done = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(
      sourceText: Optional[str],
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QQmlObjectCreator::tr(const char *sourceText, const
    char *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectcreator.html#tr

    Parameters
    ----------

    sourceText : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    disambiguation : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlObjectCreator::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QQmlObjectCreator2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlObjectCreator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlObjectCreator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  errors = Field()
  engine = Field()
  v4 = Field()
  m_inlineComponentName = Field()
  qmlUnit = Field()
  propertyCaches = Field()
  topLevelCreator = Field()
  isContextObject = Field()
  incubator = Field()
  _qobject = Field()
  _scopeObject = Field()
  _bindingTarget = Field()
  _valueTypeProperty = Field()
  _compiledObjectIndex = Field()
  _compiledObject = Field()
  _ddata = Field()
  _propertyCache = Field()
  _vmeMetaObject = Field()
  _qmlContext = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @errors.GET
  def _getErrors(self) -> QList[QQmlError]:
    """
    Reads Qt's data member 'QList<QQmlError> QQmlObjectCreator::errors' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlObjectCreator. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QQmlError> QQmlObjectCreator::errors
    address = self.uglySide.call('ritual_get_17QQmlObjectCreator6errors')
    from . import QQmlError
    return QList[QQmlError]._cuteInside(address, self)

  @engine.GET
  def _getEngine(self) -> Optional[QQmlEngine]:
    """
    Reads Qt's data member 'QQmlEngine * QQmlObjectCreator::engine'.
    """
    #  reads the data member QQmlEngine * QQmlObjectCreator::engine
    address = self.uglySide.call('ritual_get_17QQmlObjectCreator6engine')
    from . import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @v4.GET
  def _getV4(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine * QQmlObjectCreator::v4'.
    """
    #  reads the data member QV4::ExecutionEngine * QQmlObjectCreator::v4
    address = self.uglySide.call('ritual_get_17QQmlObjectCreator2v4')
    return QV4.ExecutionEngine._cuteAt(address)

  @m_inlineComponentName.GET
  def _getM_inlineComponentName(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlObjectCreator::m_inlineComponentName'.
    """
    #  reads the data member QString QQmlObjectCreator::m_inlineComponentName
    return self.uglySide.call(
        'ritual_get_17QQmlObjectCreator21m_inlineComponentName',
    )

  @qmlUnit.GET
  def _getQmlUnit(self) -> Optional[QV4.CompiledData.Unit]:
    """
    Reads Qt's data member 'const QV4::CompiledData::Unit *
    QQmlObjectCreator::qmlUnit'.
    """
    #  reads the data member const QV4::CompiledData::Unit *
    #      QQmlObjectCreator::qmlUnit
    address = self.uglySide.call('ritual_get_17QQmlObjectCreator7qmlUnit')
    return QV4.CompiledData.Unit._cuteAt(address)

  @propertyCaches.GET
  def _getPropertyCaches(self) -> Optional[QQmlPropertyCacheVector]:
    """
    Reads Qt's data member 'const QQmlPropertyCacheVector *
    QQmlObjectCreator::propertyCaches'.
    """
    #  reads the data member const QQmlPropertyCacheVector *
    #      QQmlObjectCreator::propertyCaches
    address = self.uglySide.call(
        'ritual_get_17QQmlObjectCreator14propertyCaches',
    )
    from . import QQmlPropertyCacheVector
    return QQmlPropertyCacheVector._cuteAt(address)

  @topLevelCreator.GET
  def _getTopLevelCreator(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlObjectCreator::topLevelCreator'.
    """
    #  reads the data member bool QQmlObjectCreator::topLevelCreator
    return self.uglySide.call(
        'ritual_get_17QQmlObjectCreator15topLevelCreator',
    )

  @isContextObject.GET
  def _getIsContextObject(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlObjectCreator::isContextObject'.
    """
    #  reads the data member bool QQmlObjectCreator::isContextObject
    return self.uglySide.call(
        'ritual_get_17QQmlObjectCreator15isContextObject',
    )

  @incubator.GET
  def _getIncubator(self) -> Optional[QQmlIncubatorPrivate]:
    """
    Reads Qt's data member 'QQmlIncubatorPrivate *
    QQmlObjectCreator::incubator'.
    """
    #  reads the data member QQmlIncubatorPrivate *
    #      QQmlObjectCreator::incubator
    address = self.uglySide.call('ritual_get_17QQmlObjectCreator9incubator')
    from . import QQmlIncubatorPrivate
    return QQmlIncubatorPrivate._cuteAt(address)

  @_qobject.GET
  def _getQobject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQmlObjectCreator::_qobject'.
    """
    #  reads the data member QObject * QQmlObjectCreator::_qobject
    address = self.uglySide.call('ritual_get_17QQmlObjectCreator8_qobject')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @_scopeObject.GET
  def _getScopeObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQmlObjectCreator::_scopeObject'.
    """
    #  reads the data member QObject * QQmlObjectCreator::_scopeObject
    address = self.uglySide.call(
        'ritual_get_17QQmlObjectCreator12_scopeObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @_bindingTarget.GET
  def _getBindingTarget(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQmlObjectCreator::_bindingTarget'.
    """
    #  reads the data member QObject * QQmlObjectCreator::_bindingTarget
    address = self.uglySide.call(
        'ritual_get_17QQmlObjectCreator14_bindingTarget',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @_valueTypeProperty.GET
  def _getValueTypeProperty(self) -> Optional[QQmlPropertyData]:
    """
    Reads Qt's data member 'const QQmlPropertyData *
    QQmlObjectCreator::_valueTypeProperty'.
    """
    #  reads the data member const QQmlPropertyData *
    #      QQmlObjectCreator::_valueTypeProperty
    address = self.uglySide.call(
        'ritual_get_17QQmlObjectCreator18_valueTypeProperty',
    )
    from . import QQmlPropertyData
    return QQmlPropertyData._cuteAt(address)

  @_compiledObjectIndex.GET
  def _getCompiledObjectIndex(self) -> int:
    """
    Reads Qt's data member 'int QQmlObjectCreator::_compiledObjectIndex'.
    """
    #  reads the data member int QQmlObjectCreator::_compiledObjectIndex
    return self.uglySide.call(
        'ritual_get_17QQmlObjectCreator20_compiledObjectIndex',
    )

  @_compiledObject.GET
  def _getCompiledObject(self) -> Optional[QV4.CompiledData.Object]:
    """
    Reads Qt's data member 'const QV4::CompiledData::Object *
    QQmlObjectCreator::_compiledObject'.
    """
    #  reads the data member const QV4::CompiledData::Object *
    #      QQmlObjectCreator::_compiledObject
    address = self.uglySide.call(
        'ritual_get_17QQmlObjectCreator15_compiledObject',
    )
    return QV4.CompiledData.Object._cuteAt(address)

  @_ddata.GET
  def _getDdata(self) -> Optional[QQmlData]:
    """
    Reads Qt's data member 'QQmlData * QQmlObjectCreator::_ddata'.
    """
    #  reads the data member QQmlData * QQmlObjectCreator::_ddata
    address = self.uglySide.call('ritual_get_17QQmlObjectCreator6_ddata')
    return QQmlData._cuteAt(address)

  @_propertyCache.GET
  def _getPropertyCache(self) -> QQmlPropertyCache.ConstPtr:
    """
    Reads Qt's data member 'QQmlPropertyCache::ConstPtr
    QQmlObjectCreator::_propertyCache' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlObjectCreator. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlPropertyCache::ConstPtr
    #      QQmlObjectCreator::_propertyCache
    address = self.uglySide.call(
        'ritual_get_17QQmlObjectCreator14_propertyCache',
    )
    return QQmlPropertyCache.ConstPtr._cuteInside(address, self)

  @_vmeMetaObject.GET
  def _getVmeMetaObject(self) -> Optional[QQmlVMEMetaObject]:
    """
    Reads Qt's data member 'QQmlVMEMetaObject *
    QQmlObjectCreator::_vmeMetaObject'.
    """
    #  reads the data member QQmlVMEMetaObject *
    #      QQmlObjectCreator::_vmeMetaObject
    address = self.uglySide.call(
        'ritual_get_17QQmlObjectCreator14_vmeMetaObject',
    )
    from . import QQmlVMEMetaObject
    return QQmlVMEMetaObject._cuteAt(address)

  @_qmlContext.GET
  def _getQmlContext(self) -> Optional[QV4.QmlContext]:
    """
    Reads Qt's data member 'QV4::QmlContext *
    QQmlObjectCreator::_qmlContext'.
    """
    #  reads the data member QV4::QmlContext * QQmlObjectCreator::_qmlContext
    address = self.uglySide.call(
        'ritual_get_17QQmlObjectCreator11_qmlContext',
    )
    return QV4.QmlContext._cuteAt(address)

  def componentHadTopLevelRequiredProperties(self) -> bool:
    """
    Calls Qt's 'bool
    QQmlObjectCreator::componentHadTopLevelRequiredProperties() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html
    """
    #  bool QQmlObjectCreator::componentHadTopLevelRequiredProperties() const
    return self.uglySide.call(
        'ritual_ZNK17QQmlObjectCreator38componentHadTopLevelRequiredPropert'
        'iesEv',
    )

  @overload(int)
  def stringAt(self, idx: int) -> str:
    """
    Calls Qt's 'QString QQmlObjectCreator::stringAt(int idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectcreator.html#stringAt

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlObjectCreator::stringAt(int idx) const
    return self.uglySide.call(
        'ritual_ZNK17QQmlObjectCreator8stringAtEi', idx,
    )

  @overload(int)
  def resolvedType(self, id: int) -> Optional[QV4.ResolvedTypeReference]:
    """
    Calls Qt's 'QV4::ResolvedTypeReference
    *QQmlObjectCreator::resolvedType(int id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#resolvedType

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.ResolvedTypeReference]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::ResolvedTypeReference *QQmlObjectCreator::resolvedType(int id)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK17QQmlObjectCreator12resolvedTypeEi', id,
    )
    return QV4.ResolvedTypeReference._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @errors.SET
  def _setErrors(self, value: QList[QQmlError]) -> None:
    """
    Writes Qt's data member 'QList<QQmlError> QQmlObjectCreator::errors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlError
    if isinstance(value, (list, tuple)):
      value = QList[QQmlError](value)
    if not isinstance(value, QList[QQmlError]):
      raise TypeException('errors', value, QList[QQmlError])
    #  writes the data member QList<QQmlError> QQmlObjectCreator::errors
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator6errors', self._valueOf(value),
    )

  @engine.SET
  def _setEngine(self, value: QQmlEngine) -> None:
    """
    Writes Qt's data member 'QQmlEngine * QQmlObjectCreator::engine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlEngine
    if not isinstance(value, (QQmlEngine, NoneType)):
      raise TypeException('engine', value, QQmlEngine, NoneType)
    #  writes the data member QQmlEngine * QQmlObjectCreator::engine
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator6engine', self._addressOf(value),
    )

  @v4.SET
  def _setV4(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine * QQmlObjectCreator::v4'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('v4', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member QV4::ExecutionEngine * QQmlObjectCreator::v4
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator2v4', self._addressOf(value),
    )

  @m_inlineComponentName.SET
  def _setM_inlineComponentName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlObjectCreator::m_inlineComponentName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_inlineComponentName', value, str)
    #  writes the data member QString
    #      QQmlObjectCreator::m_inlineComponentName
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator21m_inlineComponentName', value,
    )

  @qmlUnit.SET
  def _setQmlUnit(self, value: QV4.CompiledData.Unit) -> None:
    """
    Writes Qt's data member 'const QV4::CompiledData::Unit *
    QQmlObjectCreator::qmlUnit'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CompiledData.Unit, NoneType)):
      raise TypeException('qmlUnit', value, QV4.CompiledData.Unit, NoneType)
    #  writes the data member const QV4::CompiledData::Unit *
    #      QQmlObjectCreator::qmlUnit
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator7qmlUnit', self._addressOf(value),
    )

  @propertyCaches.SET
  def _setPropertyCaches(self, value: QQmlPropertyCacheVector) -> None:
    """
    Writes Qt's data member 'const QQmlPropertyCacheVector *
    QQmlObjectCreator::propertyCaches'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlPropertyCacheVector
    if not isinstance(value, (QQmlPropertyCacheVector, NoneType)):
      raise TypeException(
          'propertyCaches', value, QQmlPropertyCacheVector, NoneType)
    #  writes the data member const QQmlPropertyCacheVector *
    #      QQmlObjectCreator::propertyCaches
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator14propertyCaches',
        self._addressOf(value),
    )

  @topLevelCreator.SET
  def _setTopLevelCreator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlObjectCreator::topLevelCreator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('topLevelCreator', value, bool)
    #  writes the data member bool QQmlObjectCreator::topLevelCreator
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator15topLevelCreator', value,
    )

  @isContextObject.SET
  def _setIsContextObject(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlObjectCreator::isContextObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isContextObject', value, bool)
    #  writes the data member bool QQmlObjectCreator::isContextObject
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator15isContextObject', value,
    )

  @incubator.SET
  def _setIncubator(self, value: QQmlIncubatorPrivate) -> None:
    """
    Writes Qt's data member 'QQmlIncubatorPrivate *
    QQmlObjectCreator::incubator'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlIncubatorPrivate
    if not isinstance(value, (QQmlIncubatorPrivate, NoneType)):
      raise TypeException('incubator', value, QQmlIncubatorPrivate, NoneType)
    #  writes the data member QQmlIncubatorPrivate *
    #      QQmlObjectCreator::incubator
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator9incubator', self._addressOf(value),
    )

  @_qobject.SET
  def _setQobject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQmlObjectCreator::_qobject'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('_qobject', value, QObject, NoneType)
    #  writes the data member QObject * QQmlObjectCreator::_qobject
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator8_qobject',
        self._addressOf(value, 'QObject'),
    )

  @_scopeObject.SET
  def _setScopeObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQmlObjectCreator::_scopeObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('_scopeObject', value, QObject, NoneType)
    #  writes the data member QObject * QQmlObjectCreator::_scopeObject
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator12_scopeObject',
        self._addressOf(value, 'QObject'),
    )

  @_bindingTarget.SET
  def _setBindingTarget(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQmlObjectCreator::_bindingTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('_bindingTarget', value, QObject, NoneType)
    #  writes the data member QObject * QQmlObjectCreator::_bindingTarget
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator14_bindingTarget',
        self._addressOf(value, 'QObject'),
    )

  @_valueTypeProperty.SET
  def _setValueTypeProperty(self, value: QQmlPropertyData) -> None:
    """
    Writes Qt's data member 'const QQmlPropertyData *
    QQmlObjectCreator::_valueTypeProperty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlPropertyData
    if not isinstance(value, (QQmlPropertyData, NoneType)):
      raise TypeException(
          '_valueTypeProperty', value, QQmlPropertyData, NoneType)
    #  writes the data member const QQmlPropertyData *
    #      QQmlObjectCreator::_valueTypeProperty
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator18_valueTypeProperty',
        self._addressOf(value),
    )

  @_compiledObjectIndex.SET
  def _setCompiledObjectIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlObjectCreator::_compiledObjectIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_compiledObjectIndex', value, int)
    #  writes the data member int QQmlObjectCreator::_compiledObjectIndex
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator20_compiledObjectIndex', value,
    )

  @_compiledObject.SET
  def _setCompiledObject(self, value: QV4.CompiledData.Object) -> None:
    """
    Writes Qt's data member 'const QV4::CompiledData::Object *
    QQmlObjectCreator::_compiledObject'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CompiledData.Object, NoneType)):
      raise TypeException(
          '_compiledObject', value, QV4.CompiledData.Object, NoneType)
    #  writes the data member const QV4::CompiledData::Object *
    #      QQmlObjectCreator::_compiledObject
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator15_compiledObject',
        self._addressOf(value),
    )

  @_ddata.SET
  def _setDdata(self, value: QQmlData) -> None:
    """
    Writes Qt's data member 'QQmlData * QQmlObjectCreator::_ddata'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlData, NoneType)):
      raise TypeException('_ddata', value, QQmlData, NoneType)
    #  writes the data member QQmlData * QQmlObjectCreator::_ddata
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator6_ddata', self._addressOf(value),
    )

  @_propertyCache.SET
  def _setPropertyCache(self, value: QQmlPropertyCache.ConstPtr) -> None:
    """
    Writes Qt's data member 'QQmlPropertyCache::ConstPtr
    QQmlObjectCreator::_propertyCache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPropertyCache.ConstPtr):
      raise TypeException(
          '_propertyCache', value, QQmlPropertyCache.ConstPtr)
    #  writes the data member QQmlPropertyCache::ConstPtr
    #      QQmlObjectCreator::_propertyCache
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator14_propertyCache',
        self._valueOf(value),
    )

  @_vmeMetaObject.SET
  def _setVmeMetaObject(self, value: QQmlVMEMetaObject) -> None:
    """
    Writes Qt's data member 'QQmlVMEMetaObject *
    QQmlObjectCreator::_vmeMetaObject'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlVMEMetaObject
    if not isinstance(value, (QQmlVMEMetaObject, NoneType)):
      raise TypeException(
          '_vmeMetaObject', value, QQmlVMEMetaObject, NoneType)
    #  writes the data member QQmlVMEMetaObject *
    #      QQmlObjectCreator::_vmeMetaObject
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator14_vmeMetaObject',
        self._addressOf(value),
    )

  @_qmlContext.SET
  def _setQmlContext(self, value: QV4.QmlContext) -> None:
    """
    Writes Qt's data member 'QV4::QmlContext *
    QQmlObjectCreator::_qmlContext'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.QmlContext, NoneType)):
      raise TypeException('_qmlContext', value, QV4.QmlContext, NoneType)
    #  writes the data member QV4::QmlContext *
    #      QQmlObjectCreator::_qmlContext
    self.uglySide.call(
        'ritual_set_17QQmlObjectCreator11_qmlContext',
        self._addressOf(value),
    )

  @overload(QQmlPropertyData, WAIT['QV4.CompiledData.Binding'])
  @overload(QQmlPropertyData, NoneType)
  @overload(NoneType, WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType, NoneType)
  def setPropertyBinding(
      self,
      property: Optional[QQmlPropertyData],
      binding: Optional[QV4.CompiledData.Binding],
  ) -> bool:
    """
    Calls Qt's 'bool QQmlObjectCreator::setPropertyBinding(const
    QQmlPropertyData *property, const QV4::CompiledData::Binding *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#setPropertyBinding

    Parameters
    ----------

    property : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlObjectCreator::setPropertyBinding(const QQmlPropertyData
    #      *property, const QV4::CompiledData::Binding *binding)
    return self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator18setPropertyBindingEPK16QQmlPropertyD'
        'ataPKN3QV412CompiledData7BindingE',
        self._addressOf(property), self._addressOf(binding),
    )

  @overload(QQmlPropertyData, WAIT['QV4.CompiledData.Binding'])
  @overload(QQmlPropertyData, NoneType)
  @overload(NoneType, WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType, NoneType)
  def setPropertyValue(
      self,
      property: Optional[QQmlPropertyData],
      binding: Optional[QV4.CompiledData.Binding],
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::setPropertyValue(const
    QQmlPropertyData *property, const QV4::CompiledData::Binding *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#setPropertyValue

    Parameters
    ----------

    property : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlObjectCreator::setPropertyValue(const QQmlPropertyData
    #      *property, const QV4::CompiledData::Binding *binding)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator16setPropertyValueEPK16QQmlPropertyDat'
        'aPKN3QV412CompiledData7BindingE',
        self._addressOf(property), self._addressOf(binding),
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
    - Qt's 'QQmlObjectCreator::QQmlObjectCreator(const
      QQmlRefPointer<QQmlContextData> &parentContext, const
      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
      QQmlRefPointer<QQmlContextData> &creationContext, const QString
      &inlineComponentName, QQmlIncubatorPrivate *incubator)': names
      'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    - Qt's 'QQmlObjectCreator::QQmlObjectCreator(const
      QQmlRefPointer<QQmlContextData> &contextData, const
      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
      QString inlineComponentName, QQmlObjectCreatorSharedState
      *inheritedSharedState, bool isContextObject)': names
      'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.__init__' has no cute function yet. Qt's "
        "'QQmlObjectCreator::QQmlObjectCreator(const "
        "QQmlRefPointer<QQmlContextData> &parentContext, const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, "
        "const QQmlRefPointer<QQmlContextData> &creationContext, const "
        "QString &inlineComponentName, QQmlIncubatorPrivate *incubator)': "
        "names 'QQmlRefPointer<QQmlContextData>', which has no cute class "
        "yet. Qt's 'QQmlObjectCreator::QQmlObjectCreator(const "
        "QQmlRefPointer<QQmlContextData> &contextData, const "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, "
        "const QString inlineComponentName, QQmlObjectCreatorSharedState "
        "*inheritedSharedState, bool isContextObject)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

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

  @overload()
  @overload(int)
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(int, QObject, QQmlInstantiationInterrupt)
  @overload(int, QObject, NoneType)
  @overload(int, NoneType, QQmlInstantiationInterrupt)
  @overload(int, NoneType, NoneType)
  @overload(int, QObject, QQmlInstantiationInterrupt, int)
  @overload(int, QObject, NoneType, int)
  @overload(int, NoneType, QQmlInstantiationInterrupt, int)
  @overload(int, NoneType, NoneType, int)
  def create(
      self,
      subComponentIndex: int = -1,
      parent: Optional[QObject] = None,
      interrupt: Optional[QQmlInstantiationInterrupt] = None,
      flags: int = 1,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlObjectCreator::create(int subComponentIndex,
    QObject *parent, QQmlInstantiationInterrupt *interrupt, int flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectcreator.html#create

    Parameters
    ----------

    subComponentIndex : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    interrupt : Optional[QQmlInstantiationInterrupt]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    flags : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlObjectCreator::create(int subComponentIndex, QObject
    #      *parent, QQmlInstantiationInterrupt *interrupt, int flags)
    address = self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator6createEiP7QObjectP26QQmlInstantiation'
        'Interrupti',
        subComponentIndex, self._addressOf(parent, 'QObject'),
        self._addressOf(interrupt), flags,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(QObject, QQmlData.DeferredData)
  @overload(QObject, NoneType)
  @overload(NoneType, QQmlData.DeferredData)
  @overload(NoneType, NoneType)
  def populateDeferredProperties(
      self,
      instance: Optional[QObject],
      deferredData: Optional[QQmlData.DeferredData],
  ) -> bool:
    """
    Calls Qt's 'bool QQmlObjectCreator::populateDeferredProperties(QObject
    *instance, const QQmlData::DeferredData *deferredData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#populateDeferredProperties

    Parameters
    ----------

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deferredData : Optional[QQmlData.DeferredData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlObjectCreator::populateDeferredProperties(QObject *instance,
    #      const QQmlData::DeferredData *deferredData)
    return self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator26populateDeferredPropertiesEP7QObject'
        'PKN8QQmlData12DeferredDataE',
        self._addressOf(instance, 'QObject'), self._addressOf(deferredData),
    )

  @overload(QQmlProperty, int, WAIT['QV4.CompiledData.Binding'])
  @overload(QQmlProperty, int, NoneType)
  def populateDeferredBinding(
      self,
      qmlProperty: QQmlProperty,
      deferredIndex: int,
      binding: Optional[QV4.CompiledData.Binding],
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::populateDeferredBinding(const
    QQmlProperty &qmlProperty, int deferredIndex, const
    QV4::CompiledData::Binding *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#populateDeferredBinding

    Parameters
    ----------

    qmlProperty : QQmlProperty
      Passed on as a value: Qt reads the C++ QQmlProperty, which stays
      Python's own.

    deferredIndex : int
      Passed on as it is.

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlObjectCreator::populateDeferredBinding(const QQmlProperty
    #      &qmlProperty, int deferredIndex, const QV4::CompiledData::Binding
    #      *binding)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator23populateDeferredBindingERK12QQmlProp'
        'ertyiPKN3QV412CompiledData7BindingE',
        self._valueOf(qmlProperty), deferredIndex, self._addressOf(binding),
    )

  @overload(QObject, int, int, QObject, QObject, QQmlPropertyData)
  @overload(QObject, int, int, QObject, QObject, NoneType)
  @overload(QObject, int, int, QObject, NoneType, QQmlPropertyData)
  @overload(QObject, int, int, QObject, NoneType, NoneType)
  @overload(QObject, int, int, NoneType, QObject, QQmlPropertyData)
  @overload(QObject, int, int, NoneType, QObject, NoneType)
  @overload(QObject, int, int, NoneType, NoneType, QQmlPropertyData)
  @overload(QObject, int, int, NoneType, NoneType, NoneType)
  @overload(NoneType, int, int, QObject, QObject, QQmlPropertyData)
  @overload(NoneType, int, int, QObject, QObject, NoneType)
  @overload(NoneType, int, int, QObject, NoneType, QQmlPropertyData)
  @overload(NoneType, int, int, QObject, NoneType, NoneType)
  @overload(NoneType, int, int, NoneType, QObject, QQmlPropertyData)
  @overload(NoneType, int, int, NoneType, QObject, NoneType)
  @overload(NoneType, int, int, NoneType, NoneType, QQmlPropertyData)
  @overload(NoneType, int, int, NoneType, NoneType, NoneType)
  @overload(
      QObject, int, int, QObject, QObject, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QObject, int, int, QObject, QObject, QQmlPropertyData, NoneType)
  @overload(
      QObject, int, int, QObject, QObject, NoneType,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QObject, int, int, QObject, QObject, NoneType, NoneType)
  @overload(
      QObject, int, int, QObject, NoneType, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QObject, int, int, QObject, NoneType, QQmlPropertyData, NoneType)
  @overload(
      QObject, int, int, QObject, NoneType, NoneType,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QObject, int, int, QObject, NoneType, NoneType, NoneType)
  @overload(
      QObject, int, int, NoneType, QObject, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QObject, int, int, NoneType, QObject, QQmlPropertyData, NoneType)
  @overload(
      QObject, int, int, NoneType, QObject, NoneType,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QObject, int, int, NoneType, QObject, NoneType, NoneType)
  @overload(
      QObject, int, int, NoneType, NoneType, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(
      QObject, int, int, NoneType, NoneType, QQmlPropertyData, NoneType,
  )
  @overload(
      QObject, int, int, NoneType, NoneType, NoneType,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QObject, int, int, NoneType, NoneType, NoneType, NoneType)
  @overload(
      NoneType, int, int, QObject, QObject, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(NoneType, int, int, QObject, QObject, QQmlPropertyData, NoneType)
  @overload(
      NoneType, int, int, QObject, QObject, NoneType,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(NoneType, int, int, QObject, QObject, NoneType, NoneType)
  @overload(
      NoneType, int, int, QObject, NoneType, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(
      NoneType, int, int, QObject, NoneType, QQmlPropertyData, NoneType,
  )
  @overload(
      NoneType, int, int, QObject, NoneType, NoneType,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(NoneType, int, int, QObject, NoneType, NoneType, NoneType)
  @overload(
      NoneType, int, int, NoneType, QObject, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(
      NoneType, int, int, NoneType, QObject, QQmlPropertyData, NoneType,
  )
  @overload(
      NoneType, int, int, NoneType, QObject, NoneType,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(NoneType, int, int, NoneType, QObject, NoneType, NoneType)
  @overload(
      NoneType, int, int, NoneType, NoneType, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(
      NoneType, int, int, NoneType, NoneType, QQmlPropertyData, NoneType,
  )
  @overload(
      NoneType, int, int, NoneType, NoneType, NoneType,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(NoneType, int, int, NoneType, NoneType, NoneType, NoneType)
  def populateDeferredInstance(
      self,
      outerObject: Optional[QObject],
      deferredIndex: int,
      index: int,
      instance: Optional[QObject],
      bindingTarget: Optional[QObject],
      valueTypeProperty: Optional[QQmlPropertyData],
      binding: Optional[QV4.CompiledData.Binding] = None,
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::populateDeferredInstance(QObject
    *outerObject, int deferredIndex, int index, QObject *instance, QObject
    *bindingTarget, const QQmlPropertyData *valueTypeProperty, const
    QV4::CompiledData::Binding *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#populateDeferredInstance

    Parameters
    ----------

    outerObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deferredIndex : int
      Passed on as it is.

    index : int
      Passed on as it is.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bindingTarget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    valueTypeProperty : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQmlObjectCreator::populateDeferredInstance(QObject *outerObject,
    #      int deferredIndex, int index, QObject *instance, QObject
    #      *bindingTarget, const QQmlPropertyData *valueTypeProperty, const
    #      QV4::CompiledData::Binding *binding)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator24populateDeferredInstanceEP7QObjectii'
        'S1_S1_PK16QQmlPropertyDataPKN3QV412CompiledData7BindingE',
        self._addressOf(outerObject, 'QObject'), deferredIndex, index,
        self._addressOf(instance, 'QObject'), self._addressOf(bindingTarget,
        'QObject'), self._addressOf(valueTypeProperty),
        self._addressOf(binding),
    )

  def finalizePopulateDeferred(self) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::finalizePopulateDeferred()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#finalizePopulateDeferred
    """
    #  void QQmlObjectCreator::finalizePopulateDeferred()
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator24finalizePopulateDeferredEv',
    )

  @overload(QQmlInstantiationInterrupt)
  def finalize(self, interrupt: QQmlInstantiationInterrupt) -> bool:
    """
    Calls Qt's 'bool QQmlObjectCreator::finalize(QQmlInstantiationInterrupt
    &interrupt)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectcreator.html#finalize

    Parameters
    ----------

    interrupt : QQmlInstantiationInterrupt
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QQmlObjectCreator::finalize(QQmlInstantiationInterrupt
    #      &interrupt)
    return self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator8finalizeER26QQmlInstantiationInterrup'
        't',
        self._addressOf(interrupt),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectcreator.html#clear
    """
    #  void QQmlObjectCreator::clear()
    self.uglySide.call('ritual_ZN17QQmlObjectCreator5clearEv')

  def componentAttachment(self) -> Optional[int]:
    """
    Calls Qt's 'QQmlComponentAttached
    **QQmlObjectCreator::componentAttachment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#componentAttachment

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQmlComponentAttached **', as a number;
      None when Qt gave back no address.
    """
    #  QQmlComponentAttached **QQmlObjectCreator::componentAttachment()
    return self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator19componentAttachmentEv',
    )

  def requiredProperties(self) -> Optional[RequiredProperties]:
    """
    Calls Qt's 'RequiredProperties *QQmlObjectCreator::requiredProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#requiredProperties

    Returns
    -------

    Optional[RequiredProperties]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  RequiredProperties *QQmlObjectCreator::requiredProperties()
    address = self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator18requiredPropertiesEv',
    )
    from . import RequiredProperties
    return RequiredProperties._cuteAt(address)

  @overload(QObject, int)
  @overload(NoneType, int)
  def removePendingBinding(
      self,
      target: Optional[QObject],
      propertyIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::removePendingBinding(QObject *target,
    int propertyIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#removePendingBinding

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyIndex : int
      Passed on as it is.
    """
    #  void QQmlObjectCreator::removePendingBinding(QObject *target, int
    #      propertyIndex) const
    self.uglySide.call(
        'ritual_ZNK17QQmlObjectCreator20removePendingBindingEP7QObjecti',
        self._addressOf(target, 'QObject'), propertyIndex,
    )

  @overload(WAIT['QV4.CompiledData.Object'], QObject, QQmlData, InitFlags)
  @overload(WAIT['QV4.CompiledData.Object'], QObject, NoneType, InitFlags)
  @overload(WAIT['QV4.CompiledData.Object'], NoneType, QQmlData, InitFlags)
  @overload(WAIT['QV4.CompiledData.Object'], NoneType, NoneType, InitFlags)
  @overload(NoneType, QObject, QQmlData, InitFlags)
  @overload(NoneType, QObject, NoneType, InitFlags)
  @overload(NoneType, NoneType, QQmlData, InitFlags)
  @overload(NoneType, NoneType, NoneType, InitFlags)
  def initializeDData(
      self,
      obj: Optional[QV4.CompiledData.Object],
      instance: Optional[QObject],
      ddata: Optional[QQmlData],
      flags: InitFlags,
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::initializeDData(const
    QV4::CompiledData::Object *obj, QObject *instance, QQmlData *ddata,
    InitFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#initializeDData

    Parameters
    ----------

    obj : Optional[QV4.CompiledData.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ddata : Optional[QQmlData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : InitFlags
      Passed on as its number.
    """
    #  void QQmlObjectCreator::initializeDData(const
    #      QV4::CompiledData::Object *obj, QObject *instance, QQmlData
    #      *ddata, InitFlags flags)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator15initializeDDataEPKN3QV412CompiledDat'
        'a6ObjectEP7QObjectP8QQmlData6QFlagsINS_8InitFlagEE',
        self._addressOf(obj), self._addressOf(instance, 'QObject'),
        self._addressOf(ddata), flags.value,
    )

  @overload(int, QQmlData, WAIT['QV4.ResolvedTypeReference'])
  @overload(int, QQmlData, NoneType)
  @overload(int, NoneType, WAIT['QV4.ResolvedTypeReference'])
  @overload(int, NoneType, NoneType)
  def initializePropertyCache(
      self,
      index: int,
      ddata: Optional[QQmlData],
      typeRef: Optional[QV4.ResolvedTypeReference],
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::initializePropertyCache(int index,
    QQmlData *ddata, const QV4::ResolvedTypeReference *typeRef)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#initializePropertyCache

    Parameters
    ----------

    index : int
      Passed on as it is.

    ddata : Optional[QQmlData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeRef : Optional[QV4.ResolvedTypeReference]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlObjectCreator::initializePropertyCache(int index, QQmlData
    #      *ddata, const QV4::ResolvedTypeReference *typeRef)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator23initializePropertyCacheEiP8QQmlDataP'
        'KN3QV421ResolvedTypeReferenceE',
        index, self._addressOf(ddata), self._addressOf(typeRef),
    )

  @overload(QObject, QObject)
  @overload(QObject, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def initializeParent(
      self,
      instance: Optional[QObject],
      parent: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::initializeParent(QObject *instance,
    QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#initializeParent

    Parameters
    ----------

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlObjectCreator::initializeParent(QObject *instance, QObject
    #      *parent)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator16initializeParentEP7QObjectS1_',
        self._addressOf(instance, 'QObject'), self._addressOf(parent,
        'QObject'),
    )

  @overload(int, QObject, InitFlags)
  @overload(int, NoneType, InitFlags)
  def populateInstanceAndAliasBindings(
      self,
      index: int,
      instance: Optional[QObject],
      flags: InitFlags,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQmlObjectCreator::populateInstanceAndAliasBindings(int index, QObject
    *instance, InitFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : InitFlags
      Passed on as its number.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlObjectCreator::populateInstanceAndAliasBindings(int
    #      index, QObject *instance, InitFlags flags)
    address = self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator32populateInstanceAndAliasBindingsEiP7'
        'QObject6QFlagsINS_8InitFlagEE',
        index, self._addressOf(instance, 'QObject'), flags.value,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(int)
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(int, QObject, bool)
  @overload(int, NoneType, bool)
  def createInstance(
      self,
      index: int,
      parent: Optional[QObject] = None,
      isContextObject: bool = False,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlObjectCreator::createInstance(int index, QObject
    *parent, bool isContextObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#createInstance

    Parameters
    ----------

    index : int
      Passed on as it is.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    isContextObject : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlObjectCreator::createInstance(int index, QObject *parent,
    #      bool isContextObject)
    address = self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator14createInstanceEiP7QObjectb',
        index, self._addressOf(parent, 'QObject'), isContextObject,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(WAIT['QV4.CompiledData.Object'], QObject, InitFlags)
  @overload(WAIT['QV4.CompiledData.Object'], NoneType, InitFlags)
  @overload(NoneType, QObject, InitFlags)
  @overload(NoneType, NoneType, InitFlags)
  def initializeComponent(
      self,
      obj: Optional[QV4.CompiledData.Object],
      instance: Optional[QObject],
      flags: InitFlags,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlObjectCreator::initializeComponent(const
    QV4::CompiledData::Object *obj, QObject *instance, InitFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#initializeComponent

    Parameters
    ----------

    obj : Optional[QV4.CompiledData.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : InitFlags
      Passed on as its number.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlObjectCreator::initializeComponent(const
    #      QV4::CompiledData::Object *obj, QObject *instance, InitFlags
    #      flags)
    address = self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator19initializeComponentEPKN3QV412Compile'
        'dData6ObjectEP7QObject6QFlagsINS_8InitFlagEE',
        self._addressOf(obj), self._addressOf(instance, 'QObject'),
        flags.value,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(
      int, WAIT['QV4.CompiledData.Object'],
      WAIT['QV4.ResolvedTypeReference'], QObject, QObject, InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'],
      WAIT['QV4.ResolvedTypeReference'], QObject, NoneType, InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'],
      WAIT['QV4.ResolvedTypeReference'], NoneType, QObject, InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'],
      WAIT['QV4.ResolvedTypeReference'], NoneType, NoneType, InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'], NoneType, QObject, QObject,
      InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'], NoneType, QObject, NoneType,
      InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'], NoneType, NoneType, QObject,
      InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'], NoneType, NoneType, NoneType,
      InitFlags,
  )
  @overload(
      int, NoneType, WAIT['QV4.ResolvedTypeReference'], QObject, QObject,
      InitFlags,
  )
  @overload(
      int, NoneType, WAIT['QV4.ResolvedTypeReference'], QObject, NoneType,
      InitFlags,
  )
  @overload(
      int, NoneType, WAIT['QV4.ResolvedTypeReference'], NoneType, QObject,
      InitFlags,
  )
  @overload(
      int, NoneType, WAIT['QV4.ResolvedTypeReference'], NoneType, NoneType,
      InitFlags,
  )
  @overload(int, NoneType, NoneType, QObject, QObject, InitFlags)
  @overload(int, NoneType, NoneType, QObject, NoneType, InitFlags)
  @overload(int, NoneType, NoneType, NoneType, QObject, InitFlags)
  @overload(int, NoneType, NoneType, NoneType, NoneType, InitFlags)
  def initializeComposite(
      self,
      index: int,
      obj: Optional[QV4.CompiledData.Object],
      typeRef: Optional[QV4.ResolvedTypeReference],
      instance: Optional[QObject],
      parent: Optional[QObject],
      flags: InitFlags,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlObjectCreator::initializeComposite(int index,
    const QV4::CompiledData::Object *obj, const QV4::ResolvedTypeReference
    *typeRef, QObject *instance, QObject *parent, InitFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#initializeComposite

    Parameters
    ----------

    index : int
      Passed on as it is.

    obj : Optional[QV4.CompiledData.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeRef : Optional[QV4.ResolvedTypeReference]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : InitFlags
      Passed on as its number.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlObjectCreator::initializeComposite(int index, const
    #      QV4::CompiledData::Object *obj, const QV4::ResolvedTypeReference
    #      *typeRef, QObject *instance, QObject *parent, InitFlags flags)
    address = self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator19initializeCompositeEiPKN3QV412Compil'
        'edData6ObjectEPKNS0_21ResolvedTypeReferenceEP7QObjectS9_6QFlagsINS'
        '_8InitFlagEE',
        index, self._addressOf(obj), self._addressOf(typeRef),
        self._addressOf(instance, 'QObject'), self._addressOf(parent,
        'QObject'), flags.value,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(
      int, WAIT['QV4.CompiledData.Object'],
      WAIT['QV4.ResolvedTypeReference'], QObject, QObject, InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'],
      WAIT['QV4.ResolvedTypeReference'], QObject, NoneType, InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'],
      WAIT['QV4.ResolvedTypeReference'], NoneType, QObject, InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'],
      WAIT['QV4.ResolvedTypeReference'], NoneType, NoneType, InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'], NoneType, QObject, QObject,
      InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'], NoneType, QObject, NoneType,
      InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'], NoneType, NoneType, QObject,
      InitFlags,
  )
  @overload(
      int, WAIT['QV4.CompiledData.Object'], NoneType, NoneType, NoneType,
      InitFlags,
  )
  @overload(
      int, NoneType, WAIT['QV4.ResolvedTypeReference'], QObject, QObject,
      InitFlags,
  )
  @overload(
      int, NoneType, WAIT['QV4.ResolvedTypeReference'], QObject, NoneType,
      InitFlags,
  )
  @overload(
      int, NoneType, WAIT['QV4.ResolvedTypeReference'], NoneType, QObject,
      InitFlags,
  )
  @overload(
      int, NoneType, WAIT['QV4.ResolvedTypeReference'], NoneType, NoneType,
      InitFlags,
  )
  @overload(int, NoneType, NoneType, QObject, QObject, InitFlags)
  @overload(int, NoneType, NoneType, QObject, NoneType, InitFlags)
  @overload(int, NoneType, NoneType, NoneType, QObject, InitFlags)
  @overload(int, NoneType, NoneType, NoneType, NoneType, InitFlags)
  def initializeNonComposite(
      self,
      index: int,
      obj: Optional[QV4.CompiledData.Object],
      typeRef: Optional[QV4.ResolvedTypeReference],
      instance: Optional[QObject],
      parent: Optional[QObject],
      flags: InitFlags,
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlObjectCreator::initializeNonComposite(int index,
    const QV4::CompiledData::Object *obj, const QV4::ResolvedTypeReference
    *typeRef, QObject *instance, QObject *parent, InitFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#initializeNonComposite

    Parameters
    ----------

    index : int
      Passed on as it is.

    obj : Optional[QV4.CompiledData.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeRef : Optional[QV4.ResolvedTypeReference]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : InitFlags
      Passed on as its number.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlObjectCreator::initializeNonComposite(int index, const
    #      QV4::CompiledData::Object *obj, const QV4::ResolvedTypeReference
    #      *typeRef, QObject *instance, QObject *parent, InitFlags flags)
    address = self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator22initializeNonCompositeEiPKN3QV412Com'
        'piledData6ObjectEPKNS0_21ResolvedTypeReferenceEP7QObjectS9_6QFlags'
        'INS_8InitFlagEE',
        index, self._addressOf(obj), self._addressOf(typeRef),
        self._addressOf(instance, 'QObject'), self._addressOf(parent,
        'QObject'), flags.value,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(int, QObject, QObject, QQmlPropertyData)
  @overload(int, QObject, QObject, NoneType)
  @overload(int, QObject, NoneType, QQmlPropertyData)
  @overload(int, QObject, NoneType, NoneType)
  @overload(int, NoneType, QObject, QQmlPropertyData)
  @overload(int, NoneType, QObject, NoneType)
  @overload(int, NoneType, NoneType, QQmlPropertyData)
  @overload(int, NoneType, NoneType, NoneType)
  @overload(
      int, QObject, QObject, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(int, QObject, QObject, QQmlPropertyData, NoneType)
  @overload(
      int, QObject, QObject, NoneType, WAIT['QV4.CompiledData.Binding'],
  )
  @overload(int, QObject, QObject, NoneType, NoneType)
  @overload(
      int, QObject, NoneType, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(int, QObject, NoneType, QQmlPropertyData, NoneType)
  @overload(
      int, QObject, NoneType, NoneType, WAIT['QV4.CompiledData.Binding'],
  )
  @overload(int, QObject, NoneType, NoneType, NoneType)
  @overload(
      int, NoneType, QObject, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(int, NoneType, QObject, QQmlPropertyData, NoneType)
  @overload(
      int, NoneType, QObject, NoneType, WAIT['QV4.CompiledData.Binding'],
  )
  @overload(int, NoneType, QObject, NoneType, NoneType)
  @overload(
      int, NoneType, NoneType, QQmlPropertyData,
      WAIT['QV4.CompiledData.Binding'],
  )
  @overload(int, NoneType, NoneType, QQmlPropertyData, NoneType)
  @overload(
      int, NoneType, NoneType, NoneType, WAIT['QV4.CompiledData.Binding'],
  )
  @overload(int, NoneType, NoneType, NoneType, NoneType)
  def populateInstance(
      self,
      index: int,
      instance: Optional[QObject],
      bindingTarget: Optional[QObject],
      valueTypeProperty: Optional[QQmlPropertyData],
      binding: Optional[QV4.CompiledData.Binding] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlObjectCreator::populateInstance(int index, QObject
    *instance, QObject *bindingTarget, const QQmlPropertyData
    *valueTypeProperty, const QV4::CompiledData::Binding *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#populateInstance

    Parameters
    ----------

    index : int
      Passed on as it is.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bindingTarget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    valueTypeProperty : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QQmlObjectCreator::populateInstance(int index, QObject *instance,
    #      QObject *bindingTarget, const QQmlPropertyData *valueTypeProperty,
    #      const QV4::CompiledData::Binding *binding)
    return self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator16populateInstanceEiP7QObjectS1_PK16QQ'
        'mlPropertyDataPKN3QV412CompiledData7BindingE',
        index, self._addressOf(instance, 'QObject'),
        self._addressOf(bindingTarget, 'QObject'),
        self._addressOf(valueTypeProperty), self._addressOf(binding),
    )

  @overload(QObject, int)
  @overload(NoneType, int)
  def populateDeferred(
      self,
      instance: Optional[QObject],
      deferredIndex: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::populateDeferred(QObject *instance,
    int deferredIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#populateDeferred

    Parameters
    ----------

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deferredIndex : int
      Passed on as it is.
    """
    #  void QQmlObjectCreator::populateDeferred(QObject *instance, int
    #      deferredIndex)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator16populateDeferredEP7QObjecti',
        self._addressOf(instance, 'QObject'), deferredIndex,
    )

  @overload(
      QObject, int, QQmlPropertyPrivate, WAIT['QV4.CompiledData.Binding'],
  )
  @overload(QObject, int, QQmlPropertyPrivate, NoneType)
  @overload(QObject, int, NoneType, WAIT['QV4.CompiledData.Binding'])
  @overload(QObject, int, NoneType, NoneType)
  @overload(
      NoneType, int, QQmlPropertyPrivate, WAIT['QV4.CompiledData.Binding'],
  )
  @overload(NoneType, int, QQmlPropertyPrivate, NoneType)
  @overload(NoneType, int, NoneType, WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType, int, NoneType, NoneType)
  def populateDeferred(
      self,
      instance: Optional[QObject],
      deferredIndex: int,
      qmlProperty: Optional[QQmlPropertyPrivate],
      binding: Optional[QV4.CompiledData.Binding],
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::populateDeferred(QObject *instance,
    int deferredIndex, const QQmlPropertyPrivate *qmlProperty, const
    QV4::CompiledData::Binding *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#populateDeferred

    Parameters
    ----------

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    deferredIndex : int
      Passed on as it is.

    qmlProperty : Optional[QQmlPropertyPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlObjectCreator::populateDeferred(QObject *instance, int
    #      deferredIndex, const QQmlPropertyPrivate *qmlProperty, const
    #      QV4::CompiledData::Binding *binding)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator16populateDeferredEP7QObjectiPK19QQmlP'
        'ropertyPrivatePKN3QV412CompiledData7BindingE',
        self._addressOf(instance, 'QObject'), deferredIndex,
        self._addressOf(qmlProperty), self._addressOf(binding),
    )

  @overload()
  @overload(BindingSetupFlags)
  def setupBindings(
      self,
      mode: BindingSetupFlags = BindingSetupFlags.ApplyImmediate,
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::setupBindings(BindingSetupFlags
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#setupBindings

    Parameters
    ----------

    mode : BindingSetupFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BindingSetupFlags.ApplyImmediate.
    """
    #  void QQmlObjectCreator::setupBindings(BindingSetupFlags mode)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator13setupBindingsE6QFlagsINS_11BindingMo'
        'deEE',
        mode.value,
    )

  def setupFunctions(self) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::setupFunctions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#setupFunctions
    """
    #  void QQmlObjectCreator::setupFunctions()
    self.uglySide.call('ritual_ZN17QQmlObjectCreator14setupFunctionsEv')

  @overload(WAIT['QV4.CompiledData.Location'], str)
  def recordError(
      self,
      location: QV4.CompiledData.Location,
      description: str,
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::recordError(const
    QV4::CompiledData::Location &location, const QString &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectcreator.html#recordError

    Parameters
    ----------

    location : QV4.CompiledData.Location
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Location,
      which stays Python's own.

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlObjectCreator::recordError(const QV4::CompiledData::Location
    #      &location, const QString &description)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator11recordErrorERKN3QV412CompiledData8Lo'
        'cationERK7QString',
        self._valueOf(location), description,
    )

  @overload(WAIT['QV4.CompiledData.Object'], QObject)
  @overload(WAIT['QV4.CompiledData.Object'], NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def registerObjectWithContextById(
      self,
      object: Optional[QV4.CompiledData.Object],
      instance: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectCreator::registerObjectWithContextById(const
    QV4::CompiledData::Object *object, QObject *instance) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html

    Parameters
    ----------

    object : Optional[QV4.CompiledData.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlObjectCreator::registerObjectWithContextById(const
    #      QV4::CompiledData::Object *object, QObject *instance) const
    self.uglySide.call(
        'ritual_ZNK17QQmlObjectCreator29registerObjectWithContextByIdEPKN3Q'
        'V412CompiledData6ObjectEP7QObject',
        self._addressOf(object), self._addressOf(instance, 'QObject'),
    )

  def currentQmlContext(self) -> Optional[QV4.QmlContext]:
    """
    Calls Qt's 'QV4::QmlContext *QQmlObjectCreator::currentQmlContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html#currentQmlContext

    Returns
    -------

    Optional[QV4.QmlContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::QmlContext *QQmlObjectCreator::currentQmlContext()
    address = self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator17currentQmlContextEv',
    )
    return QV4.QmlContext._cuteAt(address)

  @overload(WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType)
  def registerPostHocRequiredProperties(
      self,
      binding: Optional[QV4.CompiledData.Binding],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlObjectCreator::registerPostHocRequiredProperties(const
    QV4::CompiledData::Binding *binding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectcreator.html

    Parameters
    ----------

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlObjectCreator::registerPostHocRequiredProperties(const
    #      QV4::CompiledData::Binding *binding)
    self.uglySide.call(
        'ritual_ZN17QQmlObjectCreator33registerPostHocRequiredPropertiesEPK'
        'N3QV412CompiledData7BindingE',
        self._addressOf(binding),
    )

  @staticmethod
  def allCreatedObjects(*__, **_) -> Never:
    """
    Qt's 'std::vector<QQmlGuard<QObject>>
    &QQmlObjectCreator::allCreatedObjects()': gives
    'std::vector<QQmlGuard<QObject>>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.allCreatedObjects' has no cute function yet. "
        "Qt's 'std::vector<QQmlGuard<QObject>> "
        "&QQmlObjectCreator::allCreatedObjects()': gives "
        "'std::vector<QQmlGuard<QObject>>', which has no cute class yet.")

  @staticmethod
  def beginPopulateDeferred(*__, **_) -> Never:
    """
    Qt's 'void QQmlObjectCreator::beginPopulateDeferred(const
    QQmlRefPointer<QQmlContextData> &context)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.beginPopulateDeferred' has no cute function "
        "yet. Qt's 'void QQmlObjectCreator::beginPopulateDeferred(const "
        "QQmlRefPointer<QQmlContextData> &context)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def createComponent(*__, **_) -> Never:
    """
    Qt's 'QQmlComponent *QQmlObjectCreator::createComponent(QQmlEngine
    *engine, QV4::ExecutableCompilationUnit *compilationUnit, int index,
    QObject *parent, const QQmlRefPointer<QQmlContextData> &context)': names
    'QQmlRefPointer<QQmlContextData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.createComponent' has no cute function yet. Qt's "
        "'QQmlComponent *QQmlObjectCreator::createComponent(QQmlEngine "
        "*engine, QV4::ExecutableCompilationUnit *compilationUnit, int "
        "index, QObject *parent, const QQmlRefPointer<QQmlContextData> "
        "&context)': names 'QQmlRefPointer<QQmlContextData>', which has no "
        "cute class yet.")

  @staticmethod
  def createObjectInContext(*__, **_) -> Never:
    """
    Qt's 'QObject *QQmlObjectCreator::createObjectInContext(int objectIndex,
    QObject *parent, const QQmlRefPointer<QQmlContextData>
    &existingContext)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.createObjectInContext' has no cute function "
        "yet. Qt's 'QObject *QQmlObjectCreator::createObjectInContext(int "
        "objectIndex, QObject *parent, const "
        "QQmlRefPointer<QQmlContextData> &existingContext)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def doPopulateDeferred(*__, **_) -> Never:
    """
    Qt's 'QQmlObjectCreator::doPopulateDeferred': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.doPopulateDeferred' has no cute function yet. "
        "Qt's 'QQmlObjectCreator::doPopulateDeferred': a template: a "
        "pattern and no single function.")

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QQmlObjectCreator::init(const QQmlRefPointer<QQmlContextData>
    &parentContext)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.init' has no cute function yet. Qt's 'void "
        "QQmlObjectCreator::init(const QQmlRefPointer<QQmlContextData> "
        "&parentContext)': names 'QQmlRefPointer<QQmlContextData>', which "
        "has no cute class yet.")

  @staticmethod
  def parentContextData(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData>
    QQmlObjectCreator::parentContextData() const': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.parentContextData' has no cute function yet. "
        "Qt's 'QQmlRefPointer<QQmlContextData> "
        "QQmlObjectCreator::parentContextData() const': gives a type Python "
        "has no way to take yet.")

  @staticmethod
  def repopulateBindings(*__, **_) -> Never:
    """
    Qt's 'void QQmlObjectCreator::repopulateBindings(int index, QObject
    *instance, const QQmlRefPointer<QQmlContextData> &instanceContext,
    InitFlags flags)': names 'QQmlRefPointer<QQmlContextData>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.repopulateBindings' has no cute function yet. "
        "Qt's 'void QQmlObjectCreator::repopulateBindings(int index, "
        "QObject *instance, const QQmlRefPointer<QQmlContextData> "
        "&instanceContext, InitFlags flags)': names "
        "'QQmlRefPointer<QQmlContextData>', which has no cute class yet.")

  @staticmethod
  def rootContext(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlContextData> QQmlObjectCreator::rootContext()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlObjectCreator.rootContext' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlContextData> QQmlObjectCreator::rootContext() "
        "const': gives a type Python has no way to take yet.")
