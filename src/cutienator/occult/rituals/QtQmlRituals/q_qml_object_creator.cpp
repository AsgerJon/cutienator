//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/qqmlproperty.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QString QQmlObjectCreator::tr(const char *sourceText, const char
//      *disambiguation, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQmlObjectCreator2trEPKcS1_i(
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(QQmlObjectCreator::tr(sourceText, disambiguation, n));
}

//  QQmlObjectCreator::QQmlObjectCreator(const
//      QQmlRefPointer<QQmlContextData> &parentContext, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QQmlRefPointer<QQmlContextData> &creationContext, const QString
//      &inlineComponentName, QQmlIncubatorPrivate *incubator)
extern "C" Q_DECL_EXPORT
QQmlObjectCreator *ritual_ZN17QQmlObjectCreatorC1ERK14QQmlRefPointerI15QQmlContextDataERKS0_IN3QV425ExecutableCompilationUnitEES4_RK7QStringP20QQmlIncubatorPrivate(
    const QQmlRefPointer<QQmlContextData> *parentContext,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QQmlRefPointer<QQmlContextData> *creationContext,
    const QString *inlineComponentName,
    QQmlIncubatorPrivate *incubator) {
  return new QQmlObjectCreator(
      *parentContext,
      *compilationUnit,
      *creationContext,
      *inlineComponentName,
      incubator);
}

//  QQmlObjectCreator::~QQmlObjectCreator()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreatorD1Ev(QQmlObjectCreator *self) {
  delete self;
}

//  QObject *QQmlObjectCreator::create(int subComponentIndex, QObject
//      *parent, QQmlInstantiationInterrupt *interrupt, int flags)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlObjectCreator6createEiP7QObjectP26QQmlInstantiationInterrupti(
    QQmlObjectCreator *self,
    int subComponentIndex,
    QObject *parent,
    QQmlInstantiationInterrupt *interrupt,
    int flags) {
  return self->create(subComponentIndex, parent, interrupt, flags);
}

//  bool QQmlObjectCreator::populateDeferredProperties(QObject *instance,
//      const QQmlData::DeferredData *deferredData)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQmlObjectCreator26populateDeferredPropertiesEP7QObjectPKN8QQmlData12DeferredDataE(
    QQmlObjectCreator *self,
    QObject *instance,
    const QQmlData::DeferredData *deferredData) {
  return self->populateDeferredProperties(instance, deferredData);
}

//  void QQmlObjectCreator::beginPopulateDeferred(const
//      QQmlRefPointer<QQmlContextData> &context)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator21beginPopulateDeferredERK14QQmlRefPointerI15QQmlContextDataE(
    QQmlObjectCreator *self,
    const QQmlRefPointer<QQmlContextData> *context) {
  self->beginPopulateDeferred(*context);
}

//  void QQmlObjectCreator::populateDeferredBinding(const QQmlProperty
//      &qmlProperty, int deferredIndex, const QV4::CompiledData::Binding
//      *binding)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator23populateDeferredBindingERK12QQmlPropertyiPKN3QV412CompiledData7BindingE(
    QQmlObjectCreator *self,
    const QQmlProperty *qmlProperty,
    int deferredIndex,
    const QV4::CompiledData::Binding *binding) {
  self->populateDeferredBinding(*qmlProperty, deferredIndex, binding);
}

//  void QQmlObjectCreator::populateDeferredInstance(QObject *outerObject,
//      int deferredIndex, int index, QObject *instance, QObject
//      *bindingTarget, const QQmlPropertyData *valueTypeProperty, const
//      QV4::CompiledData::Binding *binding)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator24populateDeferredInstanceEP7QObjectiiS1_S1_PK16QQmlPropertyDataPKN3QV412CompiledData7BindingE(
    QQmlObjectCreator *self,
    QObject *outerObject,
    int deferredIndex,
    int index,
    QObject *instance,
    QObject *bindingTarget,
    const QQmlPropertyData *valueTypeProperty,
    const QV4::CompiledData::Binding *binding) {
  self->populateDeferredInstance(
      outerObject,
      deferredIndex,
      index,
      instance,
      bindingTarget,
      valueTypeProperty,
      binding);
}

//  void QQmlObjectCreator::finalizePopulateDeferred()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator24finalizePopulateDeferredEv(
    QQmlObjectCreator *self) {
  self->finalizePopulateDeferred();
}

//  bool QQmlObjectCreator::finalize(QQmlInstantiationInterrupt &interrupt)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQmlObjectCreator8finalizeER26QQmlInstantiationInterrupt(
    QQmlObjectCreator *self,
    QQmlInstantiationInterrupt *interrupt) {
  return self->finalize(*interrupt);
}

//  void QQmlObjectCreator::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator5clearEv(QQmlObjectCreator *self) {
  self->clear();
}

//  QObject *QQmlObjectCreator::createObjectInContext(int objectIndex,
//      QObject *parent, const QQmlRefPointer<QQmlContextData>
//      &existingContext)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlObjectCreator21createObjectInContextEiP7QObjectRK14QQmlRefPointerI15QQmlContextDataE(
    QQmlObjectCreator *self,
    int objectIndex,
    QObject *parent,
    const QQmlRefPointer<QQmlContextData> *existingContext) {
  return self->createObjectInContext(objectIndex, parent, *existingContext);
}

//  QQmlRefPointer<QQmlContextData> QQmlObjectCreator::rootContext() const
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZNK17QQmlObjectCreator11rootContextEv(
    const QQmlObjectCreator *self) {
  return new QQmlRefPointer<QQmlContextData>(self->rootContext());
}

//  QQmlComponentAttached **QQmlObjectCreator::componentAttachment()
extern "C" Q_DECL_EXPORT
QQmlComponentAttached **ritual_ZN17QQmlObjectCreator19componentAttachmentEv(
    QQmlObjectCreator *self) {
  return self->componentAttachment();
}

//  QQmlRefPointer<QQmlContextData> QQmlObjectCreator::parentContextData()
//      const
extern "C" Q_DECL_EXPORT
QQmlRefPointer<QQmlContextData> *ritual_ZNK17QQmlObjectCreator17parentContextDataEv(
    const QQmlObjectCreator *self) {
  return new QQmlRefPointer<QQmlContextData>(self->parentContextData());
}

//  std::vector<QQmlGuard<QObject>> &QQmlObjectCreator::allCreatedObjects()
extern "C" Q_DECL_EXPORT
std::vector<QQmlGuard<QObject>> *ritual_ZN17QQmlObjectCreator17allCreatedObjectsEv(
    QQmlObjectCreator *self) {
  return &(self->allCreatedObjects());
}

//  RequiredProperties *QQmlObjectCreator::requiredProperties()
extern "C" Q_DECL_EXPORT
RequiredProperties *ritual_ZN17QQmlObjectCreator18requiredPropertiesEv(
    QQmlObjectCreator *self) {
  return self->requiredProperties();
}

//  bool QQmlObjectCreator::componentHadTopLevelRequiredProperties() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlObjectCreator38componentHadTopLevelRequiredPropertiesEv(
    const QQmlObjectCreator *self) {
  return self->componentHadTopLevelRequiredProperties();
}

//  QQmlComponent *QQmlObjectCreator::createComponent(QQmlEngine *engine,
//      QV4::ExecutableCompilationUnit *compilationUnit, int index, QObject
//      *parent, const QQmlRefPointer<QQmlContextData> &context)
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_ZN17QQmlObjectCreator15createComponentEP10QQmlEnginePN3QV425ExecutableCompilationUnitEiP7QObjectRK14QQmlRefPointerI15QQmlContextDataE(
    QQmlEngine *engine,
    QV4::ExecutableCompilationUnit *compilationUnit,
    int index,
    QObject *parent,
    const QQmlRefPointer<QQmlContextData> *context) {
  return QQmlObjectCreator::createComponent(
      engine,
      compilationUnit,
      index,
      parent,
      *context);
}

//  void QQmlObjectCreator::removePendingBinding(QObject *target, int
//      propertyIndex) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QQmlObjectCreator20removePendingBindingEP7QObjecti(
    const QQmlObjectCreator *self,
    QObject *target,
    int propertyIndex) {
  self->removePendingBinding(target, propertyIndex);
}

//  void QQmlObjectCreator::repopulateBindings(int index, QObject *instance,
//      const QQmlRefPointer<QQmlContextData> &instanceContext, InitFlags
//      flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator18repopulateBindingsEiP7QObjectRK14QQmlRefPointerI15QQmlContextDataE6QFlagsINS_8InitFlagEE(
    QQmlObjectCreator *self,
    int index,
    QObject *instance,
    const QQmlRefPointer<QQmlContextData> *instanceContext,
    int flags) {
  self->repopulateBindings(
      index,
      instance,
      *instanceContext,
      QFlags<QQmlObjectCreator::InitFlag>::fromInt(flags));
}

//  QQmlObjectCreator::QQmlObjectCreator(const
//      QQmlRefPointer<QQmlContextData> &contextData, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit,
//      const QString inlineComponentName, QQmlObjectCreatorSharedState
//      *inheritedSharedState, bool isContextObject)
extern "C" Q_DECL_EXPORT
QQmlObjectCreator *ritual_ZN17QQmlObjectCreatorC1ERK14QQmlRefPointerI15QQmlContextDataERKS0_IN3QV425ExecutableCompilationUnitEE7QStringP28QQmlObjectCreatorSharedStateb(
    const QQmlRefPointer<QQmlContextData> *contextData,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *compilationUnit,
    const QString *inlineComponentName,
    QQmlObjectCreatorSharedState *inheritedSharedState,
    bool isContextObject) {
  return new QQmlObjectCreator(
      *contextData,
      *compilationUnit,
      *inlineComponentName,
      inheritedSharedState,
      isContextObject);
}

//  void QQmlObjectCreator::init(const QQmlRefPointer<QQmlContextData>
//      &parentContext)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator4initERK14QQmlRefPointerI15QQmlContextDataE(
    QQmlObjectCreator *self,
    const QQmlRefPointer<QQmlContextData> *parentContext) {
  self->init(*parentContext);
}

//  void QQmlObjectCreator::initializeDData(const QV4::CompiledData::Object
//      *obj, QObject *instance, QQmlData *ddata, InitFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator15initializeDDataEPKN3QV412CompiledData6ObjectEP7QObjectP8QQmlData6QFlagsINS_8InitFlagEE(
    QQmlObjectCreator *self,
    const QV4::CompiledData::Object *obj,
    QObject *instance,
    QQmlData *ddata,
    int flags) {
  self->initializeDData(
      obj,
      instance,
      ddata,
      QFlags<QQmlObjectCreator::InitFlag>::fromInt(flags));
}

//  void QQmlObjectCreator::initializePropertyCache(int index, QQmlData
//      *ddata, const QV4::ResolvedTypeReference *typeRef)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator23initializePropertyCacheEiP8QQmlDataPKN3QV421ResolvedTypeReferenceE(
    QQmlObjectCreator *self,
    int index,
    QQmlData *ddata,
    const QV4::ResolvedTypeReference *typeRef) {
  self->initializePropertyCache(index, ddata, typeRef);
}

//  void QQmlObjectCreator::initializeParent(QObject *instance, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator16initializeParentEP7QObjectS1_(
    QQmlObjectCreator *self,
    QObject *instance,
    QObject *parent) {
  self->initializeParent(instance, parent);
}

//  QObject *QQmlObjectCreator::populateInstanceAndAliasBindings(int index,
//      QObject *instance, InitFlags flags)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlObjectCreator32populateInstanceAndAliasBindingsEiP7QObject6QFlagsINS_8InitFlagEE(
    QQmlObjectCreator *self,
    int index,
    QObject *instance,
    int flags) {
  return self->populateInstanceAndAliasBindings(
      index,
      instance,
      QFlags<QQmlObjectCreator::InitFlag>::fromInt(flags));
}

//  QObject *QQmlObjectCreator::createInstance(int index, QObject *parent,
//      bool isContextObject)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlObjectCreator14createInstanceEiP7QObjectb(
    QQmlObjectCreator *self,
    int index,
    QObject *parent,
    bool isContextObject) {
  return self->createInstance(index, parent, isContextObject);
}

//  QObject *QQmlObjectCreator::initializeComponent(const
//      QV4::CompiledData::Object *obj, QObject *instance, InitFlags flags)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlObjectCreator19initializeComponentEPKN3QV412CompiledData6ObjectEP7QObject6QFlagsINS_8InitFlagEE(
    QQmlObjectCreator *self,
    const QV4::CompiledData::Object *obj,
    QObject *instance,
    int flags) {
  return self->initializeComponent(
      obj,
      instance,
      QFlags<QQmlObjectCreator::InitFlag>::fromInt(flags));
}

//  QObject *QQmlObjectCreator::initializeComposite(int index, const
//      QV4::CompiledData::Object *obj, const QV4::ResolvedTypeReference
//      *typeRef, QObject *instance, QObject *parent, InitFlags flags)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlObjectCreator19initializeCompositeEiPKN3QV412CompiledData6ObjectEPKNS0_21ResolvedTypeReferenceEP7QObjectS9_6QFlagsINS_8InitFlagEE(
    QQmlObjectCreator *self,
    int index,
    const QV4::CompiledData::Object *obj,
    const QV4::ResolvedTypeReference *typeRef,
    QObject *instance,
    QObject *parent,
    int flags) {
  return self->initializeComposite(
      index,
      obj,
      typeRef,
      instance,
      parent,
      QFlags<QQmlObjectCreator::InitFlag>::fromInt(flags));
}

//  QObject *QQmlObjectCreator::initializeNonComposite(int index, const
//      QV4::CompiledData::Object *obj, const QV4::ResolvedTypeReference
//      *typeRef, QObject *instance, QObject *parent, InitFlags flags)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlObjectCreator22initializeNonCompositeEiPKN3QV412CompiledData6ObjectEPKNS0_21ResolvedTypeReferenceEP7QObjectS9_6QFlagsINS_8InitFlagEE(
    QQmlObjectCreator *self,
    int index,
    const QV4::CompiledData::Object *obj,
    const QV4::ResolvedTypeReference *typeRef,
    QObject *instance,
    QObject *parent,
    int flags) {
  return self->initializeNonComposite(
      index,
      obj,
      typeRef,
      instance,
      parent,
      QFlags<QQmlObjectCreator::InitFlag>::fromInt(flags));
}

//  bool QQmlObjectCreator::populateInstance(int index, QObject *instance,
//      QObject *bindingTarget, const QQmlPropertyData *valueTypeProperty,
//      const QV4::CompiledData::Binding *binding)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQmlObjectCreator16populateInstanceEiP7QObjectS1_PK16QQmlPropertyDataPKN3QV412CompiledData7BindingE(
    QQmlObjectCreator *self,
    int index,
    QObject *instance,
    QObject *bindingTarget,
    const QQmlPropertyData *valueTypeProperty,
    const QV4::CompiledData::Binding *binding) {
  return self->populateInstance(
      index,
      instance,
      bindingTarget,
      valueTypeProperty,
      binding);
}

//  void QQmlObjectCreator::populateDeferred(QObject *instance, int
//      deferredIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator16populateDeferredEP7QObjecti(
    QQmlObjectCreator *self,
    QObject *instance,
    int deferredIndex) {
  self->populateDeferred(instance, deferredIndex);
}

//  void QQmlObjectCreator::populateDeferred(QObject *instance, int
//      deferredIndex, const QQmlPropertyPrivate *qmlProperty, const
//      QV4::CompiledData::Binding *binding)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator16populateDeferredEP7QObjectiPK19QQmlPropertyPrivatePKN3QV412CompiledData7BindingE(
    QQmlObjectCreator *self,
    QObject *instance,
    int deferredIndex,
    const QQmlPropertyPrivate *qmlProperty,
    const QV4::CompiledData::Binding *binding) {
  self->populateDeferred(instance, deferredIndex, qmlProperty, binding);
}

//  void QQmlObjectCreator::setupBindings(BindingSetupFlags mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator13setupBindingsE6QFlagsINS_11BindingModeEE(
    QQmlObjectCreator *self,
    int mode) {
  self->setupBindings(QFlags<QQmlObjectCreator::BindingMode>::fromInt(mode));
}

//  bool QQmlObjectCreator::setPropertyBinding(const QQmlPropertyData
//      *property, const QV4::CompiledData::Binding *binding)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQmlObjectCreator18setPropertyBindingEPK16QQmlPropertyDataPKN3QV412CompiledData7BindingE(
    QQmlObjectCreator *self,
    const QQmlPropertyData *property,
    const QV4::CompiledData::Binding *binding) {
  return self->setPropertyBinding(property, binding);
}

//  void QQmlObjectCreator::setPropertyValue(const QQmlPropertyData
//      *property, const QV4::CompiledData::Binding *binding)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator16setPropertyValueEPK16QQmlPropertyDataPKN3QV412CompiledData7BindingE(
    QQmlObjectCreator *self,
    const QQmlPropertyData *property,
    const QV4::CompiledData::Binding *binding) {
  self->setPropertyValue(property, binding);
}

//  void QQmlObjectCreator::setupFunctions()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator14setupFunctionsEv(
    QQmlObjectCreator *self) {
  self->setupFunctions();
}

//  QString QQmlObjectCreator::stringAt(int idx) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QQmlObjectCreator8stringAtEi(
    const QQmlObjectCreator *self,
    int idx) {
  return new QString(self->stringAt(idx));
}

//  void QQmlObjectCreator::recordError(const QV4::CompiledData::Location
//      &location, const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator11recordErrorERKN3QV412CompiledData8LocationERK7QString(
    QQmlObjectCreator *self,
    const QV4::CompiledData::Location *location,
    const QString *description) {
  self->recordError(*location, *description);
}

//  void QQmlObjectCreator::registerObjectWithContextById(const
//      QV4::CompiledData::Object *object, QObject *instance) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QQmlObjectCreator29registerObjectWithContextByIdEPKN3QV412CompiledData6ObjectEP7QObject(
    const QQmlObjectCreator *self,
    const QV4::CompiledData::Object *object,
    QObject *instance) {
  self->registerObjectWithContextById(object, instance);
}

//  QV4::QmlContext *QQmlObjectCreator::currentQmlContext()
extern "C" Q_DECL_EXPORT
QV4::QmlContext *ritual_ZN17QQmlObjectCreator17currentQmlContextEv(
    QQmlObjectCreator *self) {
  return self->currentQmlContext();
}

//  QV4::ResolvedTypeReference *QQmlObjectCreator::resolvedType(int id) const
extern "C" Q_DECL_EXPORT
QV4::ResolvedTypeReference *ritual_ZNK17QQmlObjectCreator12resolvedTypeEi(
    const QQmlObjectCreator *self,
    int id) {
  return self->resolvedType(id);
}

//  void QQmlObjectCreator::registerPostHocRequiredProperties(const
//      QV4::CompiledData::Binding *binding)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlObjectCreator33registerPostHocRequiredPropertiesEPKN3QV412CompiledData7BindingE(
    QQmlObjectCreator *self,
    const QV4::CompiledData::Binding *binding) {
  self->registerPostHocRequiredProperties(binding);
}

//  a QQmlRefPointer<QQmlContextData> a ritual of QQmlObjectCreator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlObjectCreator__QQmlRefPointer_QQmlContextData(
    QQmlRefPointer<QQmlContextData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/qqmlerror.h>
#include <QtQml/private/qqmlpropertycache_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QQmlError> QQmlObjectCreator::errors
extern "C" Q_DECL_EXPORT
QList<QQmlError> *ritual_get_17QQmlObjectCreator6errors(
    QQmlObjectCreator *self) {
  return &self->errors;
}

//  writes the data member QList<QQmlError> QQmlObjectCreator::errors
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator6errors(
    QQmlObjectCreator *self,
    const QList<QQmlError> *value) {
  self->errors = *value;
}

//  reads the data member QQmlEngine * QQmlObjectCreator::engine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_17QQmlObjectCreator6engine(QQmlObjectCreator *self) {
  return self->engine;
}

//  writes the data member QQmlEngine * QQmlObjectCreator::engine
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator6engine(
    QQmlObjectCreator *self,
    QQmlEngine *value) {
  self->engine = value;
}

//  reads the data member QV4::ExecutionEngine * QQmlObjectCreator::v4
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_17QQmlObjectCreator2v4(
    QQmlObjectCreator *self) {
  return self->v4;
}

//  writes the data member QV4::ExecutionEngine * QQmlObjectCreator::v4
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator2v4(
    QQmlObjectCreator *self,
    QV4::ExecutionEngine *value) {
  self->v4 = value;
}

//  reads the data member QString QQmlObjectCreator::m_inlineComponentName
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQmlObjectCreator21m_inlineComponentName(
    QQmlObjectCreator *self) {
  return new QString(self->m_inlineComponentName);
}

//  writes the data member QString QQmlObjectCreator::m_inlineComponentName
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator21m_inlineComponentName(
    QQmlObjectCreator *self,
    const QString *value) {
  self->m_inlineComponentName = *value;
}

//  reads the data member const QV4::CompiledData::Unit *
//      QQmlObjectCreator::qmlUnit
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Unit *ritual_get_17QQmlObjectCreator7qmlUnit(
    QQmlObjectCreator *self) {
  return self->qmlUnit;
}

//  writes the data member const QV4::CompiledData::Unit *
//      QQmlObjectCreator::qmlUnit
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator7qmlUnit(
    QQmlObjectCreator *self,
    const QV4::CompiledData::Unit *value) {
  self->qmlUnit = value;
}

//  reads the data member const QQmlPropertyCacheVector *
//      QQmlObjectCreator::propertyCaches
extern "C" Q_DECL_EXPORT
const QQmlPropertyCacheVector *ritual_get_17QQmlObjectCreator14propertyCaches(
    QQmlObjectCreator *self) {
  return self->propertyCaches;
}

//  writes the data member const QQmlPropertyCacheVector *
//      QQmlObjectCreator::propertyCaches
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator14propertyCaches(
    QQmlObjectCreator *self,
    const QQmlPropertyCacheVector *value) {
  self->propertyCaches = value;
}

//  reads the data member bool QQmlObjectCreator::topLevelCreator
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlObjectCreator15topLevelCreator(
    QQmlObjectCreator *self) {
  return self->topLevelCreator;
}

//  writes the data member bool QQmlObjectCreator::topLevelCreator
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator15topLevelCreator(
    QQmlObjectCreator *self,
    bool value) {
  self->topLevelCreator = value;
}

//  reads the data member bool QQmlObjectCreator::isContextObject
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQmlObjectCreator15isContextObject(
    QQmlObjectCreator *self) {
  return self->isContextObject;
}

//  writes the data member bool QQmlObjectCreator::isContextObject
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator15isContextObject(
    QQmlObjectCreator *self,
    bool value) {
  self->isContextObject = value;
}

//  reads the data member QQmlIncubatorPrivate * QQmlObjectCreator::incubator
extern "C" Q_DECL_EXPORT
QQmlIncubatorPrivate *ritual_get_17QQmlObjectCreator9incubator(
    QQmlObjectCreator *self) {
  return self->incubator;
}

//  writes the data member QQmlIncubatorPrivate *
//      QQmlObjectCreator::incubator
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator9incubator(
    QQmlObjectCreator *self,
    QQmlIncubatorPrivate *value) {
  self->incubator = value;
}

//  reads the data member QObject * QQmlObjectCreator::_qobject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_17QQmlObjectCreator8_qobject(QQmlObjectCreator *self) {
  return self->_qobject;
}

//  writes the data member QObject * QQmlObjectCreator::_qobject
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator8_qobject(
    QQmlObjectCreator *self,
    QObject *value) {
  self->_qobject = value;
}

//  reads the data member QObject * QQmlObjectCreator::_scopeObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_17QQmlObjectCreator12_scopeObject(
    QQmlObjectCreator *self) {
  return self->_scopeObject;
}

//  writes the data member QObject * QQmlObjectCreator::_scopeObject
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator12_scopeObject(
    QQmlObjectCreator *self,
    QObject *value) {
  self->_scopeObject = value;
}

//  reads the data member QObject * QQmlObjectCreator::_bindingTarget
extern "C" Q_DECL_EXPORT
QObject *ritual_get_17QQmlObjectCreator14_bindingTarget(
    QQmlObjectCreator *self) {
  return self->_bindingTarget;
}

//  writes the data member QObject * QQmlObjectCreator::_bindingTarget
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator14_bindingTarget(
    QQmlObjectCreator *self,
    QObject *value) {
  self->_bindingTarget = value;
}

//  reads the data member const QQmlPropertyData *
//      QQmlObjectCreator::_valueTypeProperty
extern "C" Q_DECL_EXPORT
const QQmlPropertyData *ritual_get_17QQmlObjectCreator18_valueTypeProperty(
    QQmlObjectCreator *self) {
  return self->_valueTypeProperty;
}

//  writes the data member const QQmlPropertyData *
//      QQmlObjectCreator::_valueTypeProperty
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator18_valueTypeProperty(
    QQmlObjectCreator *self,
    const QQmlPropertyData *value) {
  self->_valueTypeProperty = value;
}

//  reads the data member int QQmlObjectCreator::_compiledObjectIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17QQmlObjectCreator20_compiledObjectIndex(
    QQmlObjectCreator *self) {
  return self->_compiledObjectIndex;
}

//  writes the data member int QQmlObjectCreator::_compiledObjectIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator20_compiledObjectIndex(
    QQmlObjectCreator *self,
    int value) {
  self->_compiledObjectIndex = value;
}

//  reads the data member const QV4::CompiledData::Object *
//      QQmlObjectCreator::_compiledObject
extern "C" Q_DECL_EXPORT
const QV4::CompiledData::Object *ritual_get_17QQmlObjectCreator15_compiledObject(
    QQmlObjectCreator *self) {
  return self->_compiledObject;
}

//  writes the data member const QV4::CompiledData::Object *
//      QQmlObjectCreator::_compiledObject
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator15_compiledObject(
    QQmlObjectCreator *self,
    const QV4::CompiledData::Object *value) {
  self->_compiledObject = value;
}

//  reads the data member QQmlData * QQmlObjectCreator::_ddata
extern "C" Q_DECL_EXPORT
QQmlData *ritual_get_17QQmlObjectCreator6_ddata(QQmlObjectCreator *self) {
  return self->_ddata;
}

//  writes the data member QQmlData * QQmlObjectCreator::_ddata
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator6_ddata(
    QQmlObjectCreator *self,
    QQmlData *value) {
  self->_ddata = value;
}

//  reads the data member QQmlPropertyCache::ConstPtr
//      QQmlObjectCreator::_propertyCache
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_get_17QQmlObjectCreator14_propertyCache(
    QQmlObjectCreator *self) {
  return &self->_propertyCache;
}

//  writes the data member QQmlPropertyCache::ConstPtr
//      QQmlObjectCreator::_propertyCache
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator14_propertyCache(
    QQmlObjectCreator *self,
    const QQmlPropertyCache::ConstPtr *value) {
  self->_propertyCache = *value;
}

//  reads the data member QQmlVMEMetaObject *
//      QQmlObjectCreator::_vmeMetaObject
extern "C" Q_DECL_EXPORT
QQmlVMEMetaObject *ritual_get_17QQmlObjectCreator14_vmeMetaObject(
    QQmlObjectCreator *self) {
  return self->_vmeMetaObject;
}

//  writes the data member QQmlVMEMetaObject *
//      QQmlObjectCreator::_vmeMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator14_vmeMetaObject(
    QQmlObjectCreator *self,
    QQmlVMEMetaObject *value) {
  self->_vmeMetaObject = value;
}

//  reads the data member QV4::QmlContext * QQmlObjectCreator::_qmlContext
extern "C" Q_DECL_EXPORT
QV4::QmlContext *ritual_get_17QQmlObjectCreator11_qmlContext(
    QQmlObjectCreator *self) {
  return self->_qmlContext;
}

//  writes the data member QV4::QmlContext * QQmlObjectCreator::_qmlContext
extern "C" Q_DECL_EXPORT
void ritual_set_17QQmlObjectCreator11_qmlContext(
    QQmlObjectCreator *self,
    QV4::QmlContext *value) {
  self->_qmlContext = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlObjectCreator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlObjectCreator() {
  return new QMetaType(QMetaType::fromType<QQmlObjectCreator>());
}
