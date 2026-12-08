//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldata_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand, rituals for functions the generator leaves
//  out: 1. Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertycache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlData::QQmlData(Ownership ownership)
extern "C" Q_DECL_EXPORT
QQmlData *ritual_ZN8QQmlDataC1ENS_9OwnershipE(
    QQmlData::Ownership ownership) {
  return new QQmlData(ownership);
}

//  QQmlData::~QQmlData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlDataD1Ev(QQmlData *self) {
  delete self;
}

//  void QQmlData::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData4initEv() {
  QQmlData::init();
}

//  void QQmlData::destroyed(QAbstractDeclarativeData *a0, QObject *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData9destroyedEP24QAbstractDeclarativeDataP7QObject(
    QAbstractDeclarativeData *a0,
    QObject *a1) {
  QQmlData::destroyed(a0, a1);
}

//  void QQmlData::signalEmitted(QAbstractDeclarativeData *a0, QObject *a1,
//      int a2, void **a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData13signalEmittedEP24QAbstractDeclarativeDataP7QObjectiPPv(
    QAbstractDeclarativeData *a0,
    QObject *a1,
    int a2,
    void **a3) {
  QQmlData::signalEmitted(a0, a1, a2, a3);
}

//  int QQmlData::receivers(QAbstractDeclarativeData *a0, const QObject *a1,
//      int a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QQmlData9receiversEP24QAbstractDeclarativeDataPK7QObjecti(
    QAbstractDeclarativeData *a0,
    const QObject *a1,
    int a2) {
  return QQmlData::receivers(a0, a1, a2);
}

//  bool QQmlData::isSignalConnected(QAbstractDeclarativeData *a0, const
//      QObject *a1, int a2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QQmlData17isSignalConnectedEP24QAbstractDeclarativeDataPK7QObjecti(
    QAbstractDeclarativeData *a0,
    const QObject *a1,
    int a2) {
  return QQmlData::isSignalConnected(a0, a1, a2);
}

//  void QQmlData::destroyed(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData9destroyedEP7QObject(QQmlData *self, QObject *a0) {
  self->destroyed(a0);
}

//  void QQmlData::setImplicitDestructible()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData23setImplicitDestructibleEv(QQmlData *self) {
  self->setImplicitDestructible();
}

//  QQmlNotifierEndpoint *QQmlData::notify(int index) const
extern "C" Q_DECL_EXPORT
QQmlNotifierEndpoint *ritual_ZNK8QQmlData6notifyEi(
    const QQmlData *self,
    int index) {
  return self->notify(index);
}

//  void QQmlData::addNotify(int index, QQmlNotifierEndpoint *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData9addNotifyEiP20QQmlNotifierEndpoint(
    QQmlData *self,
    int index,
    QQmlNotifierEndpoint *a1) {
  self->addNotify(index, a1);
}

//  int QQmlData::endpointCount(int index)
extern "C" Q_DECL_EXPORT
int ritual_ZN8QQmlData13endpointCountEi(QQmlData *self, int index) {
  return self->endpointCount(index);
}

//  bool QQmlData::signalHasEndpoint(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QQmlData17signalHasEndpointEi(
    const QQmlData *self,
    int index) {
  return self->signalHasEndpoint(index);
}

//  void QQmlData::connectEndpoint(QQmlNotifierEndpoint *endPoint, QObject
//      *source, int sourceSignal, QQmlEngine *engine, bool doNotify)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData15connectEndpointEP20QQmlNotifierEndpointP7QObjectiP10QQmlEngineb(
    QQmlNotifierEndpoint *endPoint,
    QObject *source,
    int sourceSignal,
    QQmlEngine *engine,
    bool doNotify) {
  QQmlData::connectEndpoint(
      endPoint,
      source,
      sourceSignal,
      engine,
      doNotify);
}

//  void QQmlData::disconnectNotifiers(DeleteNotifyList doDelete)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData19disconnectNotifiersENS_16DeleteNotifyListE(
    QQmlData *self,
    QQmlData::DeleteNotifyList doDelete) {
  self->disconnectNotifiers(doDelete);
}

//  bool QQmlData::hasBindingBit(int a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QQmlData13hasBindingBitEi(const QQmlData *self, int a0) {
  return self->hasBindingBit(a0);
}

//  void QQmlData::setBindingBit(QObject *obj, int a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData13setBindingBitEP7QObjecti(
    QQmlData *self,
    QObject *obj,
    int a1) {
  self->setBindingBit(obj, a1);
}

//  void QQmlData::clearBindingBit(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData15clearBindingBitEi(QQmlData *self, int a0) {
  self->clearBindingBit(a0);
}

//  bool QQmlData::hasPendingBindingBit(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QQmlData20hasPendingBindingBitEi(
    const QQmlData *self,
    int index) {
  return self->hasPendingBindingBit(index);
}

//  void QQmlData::setPendingBindingBit(QObject *obj, int a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData20setPendingBindingBitEP7QObjecti(
    QQmlData *self,
    QObject *obj,
    int a1) {
  self->setPendingBindingBit(obj, a1);
}

//  void QQmlData::clearPendingBindingBit(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData22clearPendingBindingBitEi(QQmlData *self, int a0) {
  self->clearPendingBindingBit(a0);
}

//  void QQmlData::deferData(int objectIndex, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const
//      QQmlRefPointer<QQmlContextData> &a2, const QString
//      &inlineComponentName)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData9deferDataEiRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERKS0_I15QQmlContextDataERK7QString(
    QQmlData *self,
    int objectIndex,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *a1,
    const QQmlRefPointer<QQmlContextData> *a2,
    const QString *inlineComponentName) {
  self->deferData(objectIndex, *a1, *a2, *inlineComponentName);
}

//  void QQmlData::releaseDeferredData()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData19releaseDeferredDataEv(QQmlData *self) {
  self->releaseDeferredData();
}

//  QQmlData *QQmlData::get(QObjectPrivate *priv, bool create)
extern "C" Q_DECL_EXPORT
QQmlData *ritual_ZN8QQmlData3getEP14QObjectPrivateb(
    QObjectPrivate *priv,
    bool create) {
  return QQmlData::get(priv, create);
}

//  QQmlData *QQmlData::get(const QObjectPrivate *priv)
extern "C" Q_DECL_EXPORT
QQmlData *ritual_ZN8QQmlData3getEPK14QObjectPrivate(
    const QObjectPrivate *priv) {
  return QQmlData::get(priv);
}

//  QQmlData *QQmlData::get(QObject *object, bool create)
extern "C" Q_DECL_EXPORT
QQmlData *ritual_ZN8QQmlData3getEP7QObjectb(QObject *object, bool create) {
  return QQmlData::get(object, create);
}

//  QQmlData *QQmlData::get(const QObject *object)
extern "C" Q_DECL_EXPORT
QQmlData *ritual_ZN8QQmlData3getEPK7QObject(const QObject *object) {
  return QQmlData::get(object);
}

//  bool QQmlData::keepAliveDuringGarbageCollection(const QObject *object)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QQmlData32keepAliveDuringGarbageCollectionEPK7QObject(
    const QObject *object) {
  return QQmlData::keepAliveDuringGarbageCollection(object);
}

//  bool QQmlData::hasExtendedData() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QQmlData15hasExtendedDataEv(const QQmlData *self) {
  return self->hasExtendedData();
}

//  QHash<QQmlAttachedPropertiesFunc, QObject *>
//      *QQmlData::attachedProperties() const
extern "C" Q_DECL_EXPORT
QHash<QQmlAttachedPropertiesFunc, QObject *> *ritual_ZNK8QQmlData18attachedPropertiesEv(
    const QQmlData *self) {
  return self->attachedProperties();
}

//  bool QQmlData::wasDeleted(const QObject *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QQmlData10wasDeletedEPK7QObject(const QObject *a0) {
  return QQmlData::wasDeleted(a0);
}

//  bool QQmlData::wasDeleted(const QObjectPrivate *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QQmlData10wasDeletedEPK14QObjectPrivate(
    const QObjectPrivate *a0) {
  return QQmlData::wasDeleted(a0);
}

//  void QQmlData::markAsDeleted(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData13markAsDeletedEP7QObject(QObject *a0) {
  QQmlData::markAsDeleted(a0);
}

//  void QQmlData::setQueuedForDeletion(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData20setQueuedForDeletionEP7QObject(QObject *a0) {
  QQmlData::setQueuedForDeletion(a0);
}

//  void QQmlData::flushPendingBinding(QObject *object, int coreIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData19flushPendingBindingEP7QObjecti(
    QObject *object,
    int coreIndex) {
  QQmlData::flushPendingBinding(object, coreIndex);
}

//  void QQmlData::flushPendingBinding(int coreIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData19flushPendingBindingEi(
    QQmlData *self,
    int coreIndex) {
  self->flushPendingBinding(coreIndex);
}

//  QQmlPropertyCache::ConstPtr QQmlData::ensurePropertyCache(QObject
//      *object)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN8QQmlData19ensurePropertyCacheEP7QObject(
    QObject *object) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlData::ensurePropertyCache(
          object));
}

//  uint QQmlData::offsetForBit(int bit)
extern "C" Q_DECL_EXPORT
uint ritual_ZN8QQmlData12offsetForBitEi(int bit) {
  return QQmlData::offsetForBit(bit);
}

//  BindingBitsType QQmlData::bitFlagForBit(int bit)
extern "C" Q_DECL_EXPORT
QQmlData::BindingBitsType ritual_ZN8QQmlData13bitFlagForBitEi(int bit) {
  return QQmlData::bitFlagForBit(bit);
}

//  void QQmlData::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData5clearEv(QQmlData *self) {
  self->clear();
}

//  QQmlData *QQmlData::createQQmlData(QObjectPrivate *priv)
extern "C" Q_DECL_EXPORT
QQmlData *ritual_ZN8QQmlData14createQQmlDataEP14QObjectPrivate(
    QObjectPrivate *priv) {
  return QQmlData::createQQmlData(priv);
}

//  QQmlPropertyCache::ConstPtr QQmlData::createPropertyCache(QObject
//      *object)
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_ZN8QQmlData19createPropertyCacheEP7QObject(
    QObject *object) {
  return new QQmlPropertyCache::ConstPtr(
      QQmlData::createPropertyCache(
          object));
}

//  void QQmlData::removeFromContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData17removeFromContextEv(QQmlData *self) {
  self->removeFromContext();
}

//  void QQmlData::clearBindings()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData13clearBindingsEv(QQmlData *self) {
  self->clearBindings();
}

//  bool QQmlData::clearSignalHandlers()
extern "C" Q_DECL_EXPORT
bool ritual_ZN8QQmlData19clearSignalHandlersEv(QQmlData *self) {
  return self->clearSignalHandlers();
}

//  bool QQmlData::hasBitSet(int bit) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QQmlData9hasBitSetEi(const QQmlData *self, int bit) {
  return self->hasBitSet(bit);
}

//  void QQmlData::clearBit(int bit)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData8clearBitEi(QQmlData *self, int bit) {
  self->clearBit(bit);
}

//  void QQmlData::setBit(QObject *obj, int bit)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QQmlData6setBitEP7QObjecti(
    QQmlData *self,
    QObject *obj,
    int bit) {
  self->setBit(obj, bit);
}

//  BindingBitsType *QQmlData::growBits(QObject *obj, int bit)
extern "C" Q_DECL_EXPORT
QQmlData::BindingBitsType *ritual_ZN8QQmlData8growBitsEP7QObjecti(
    QQmlData *self,
    QObject *obj,
    int bit) {
  return self->growBits(obj, bit);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4persistent_p.h>
#include <QtCore/qlist.h>

//  reads the data member quint32 QQmlData::ownMemory
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData9ownMemory(QQmlData *self) {
  return self->ownMemory;
}

//  writes the data member quint32 QQmlData::ownMemory
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData9ownMemory(QQmlData *self, quint32 value) {
  self->ownMemory = value;
}

//  reads the data member quint32 QQmlData::indestructible
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData14indestructible(QQmlData *self) {
  return self->indestructible;
}

//  writes the data member quint32 QQmlData::indestructible
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData14indestructible(QQmlData *self, quint32 value) {
  self->indestructible = value;
}

//  reads the data member quint32 QQmlData::explicitIndestructibleSet
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData25explicitIndestructibleSet(QQmlData *self) {
  return self->explicitIndestructibleSet;
}

//  writes the data member quint32 QQmlData::explicitIndestructibleSet
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData25explicitIndestructibleSet(
    QQmlData *self,
    quint32 value) {
  self->explicitIndestructibleSet = value;
}

//  reads the data member quint32 QQmlData::hasTaintedV4Object
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData18hasTaintedV4Object(QQmlData *self) {
  return self->hasTaintedV4Object;
}

//  writes the data member quint32 QQmlData::hasTaintedV4Object
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData18hasTaintedV4Object(
    QQmlData *self,
    quint32 value) {
  self->hasTaintedV4Object = value;
}

//  reads the data member quint32 QQmlData::isQueuedForDeletion
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData19isQueuedForDeletion(QQmlData *self) {
  return self->isQueuedForDeletion;
}

//  writes the data member quint32 QQmlData::isQueuedForDeletion
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData19isQueuedForDeletion(
    QQmlData *self,
    quint32 value) {
  self->isQueuedForDeletion = value;
}

//  reads the data member quint32 QQmlData::rootObjectInCreation
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData20rootObjectInCreation(QQmlData *self) {
  return self->rootObjectInCreation;
}

//  writes the data member quint32 QQmlData::rootObjectInCreation
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData20rootObjectInCreation(
    QQmlData *self,
    quint32 value) {
  self->rootObjectInCreation = value;
}

//  reads the data member quint32 QQmlData::hasInterceptorMetaObject
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData24hasInterceptorMetaObject(QQmlData *self) {
  return self->hasInterceptorMetaObject;
}

//  writes the data member quint32 QQmlData::hasInterceptorMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData24hasInterceptorMetaObject(
    QQmlData *self,
    quint32 value) {
  self->hasInterceptorMetaObject = value;
}

//  reads the data member quint32 QQmlData::hasVMEMetaObject
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData16hasVMEMetaObject(QQmlData *self) {
  return self->hasVMEMetaObject;
}

//  writes the data member quint32 QQmlData::hasVMEMetaObject
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData16hasVMEMetaObject(QQmlData *self, quint32 value) {
  self->hasVMEMetaObject = value;
}

//  reads the data member quint32 QQmlData::hasConstWrapper
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData15hasConstWrapper(QQmlData *self) {
  return self->hasConstWrapper;
}

//  writes the data member quint32 QQmlData::hasConstWrapper
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData15hasConstWrapper(QQmlData *self, quint32 value) {
  self->hasConstWrapper = value;
}

//  reads the data member quint32 QQmlData::dummy
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData5dummy(QQmlData *self) {
  return self->dummy;
}

//  writes the data member quint32 QQmlData::dummy
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData5dummy(QQmlData *self, quint32 value) {
  self->dummy = value;
}

//  reads the data member quint32 QQmlData::bindingBitsArraySize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData20bindingBitsArraySize(QQmlData *self) {
  return self->bindingBitsArraySize;
}

//  writes the data member quint32 QQmlData::bindingBitsArraySize
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData20bindingBitsArraySize(
    QQmlData *self,
    quint32 value) {
  self->bindingBitsArraySize = value;
}

//  reads the data member QQmlContextData * QQmlData::context
extern "C" Q_DECL_EXPORT
QQmlContextData *ritual_get_8QQmlData7context(QQmlData *self) {
  return self->context;
}

//  writes the data member QQmlContextData * QQmlData::context
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData7context(QQmlData *self, QQmlContextData *value) {
  self->context = value;
}

//  reads the data member QQmlContextData * QQmlData::outerContext
extern "C" Q_DECL_EXPORT
QQmlContextData *ritual_get_8QQmlData12outerContext(QQmlData *self) {
  return self->outerContext;
}

//  writes the data member QQmlContextData * QQmlData::outerContext
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData12outerContext(
    QQmlData *self,
    QQmlContextData *value) {
  self->outerContext = value;
}

//  reads the data member QQmlAbstractBinding * QQmlData::bindings
extern "C" Q_DECL_EXPORT
QQmlAbstractBinding *ritual_get_8QQmlData8bindings(QQmlData *self) {
  return self->bindings;
}

//  writes the data member QQmlAbstractBinding * QQmlData::bindings
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData8bindings(
    QQmlData *self,
    QQmlAbstractBinding *value) {
  self->bindings = value;
}

//  reads the data member QQmlBoundSignal * QQmlData::signalHandlers
extern "C" Q_DECL_EXPORT
QQmlBoundSignal *ritual_get_8QQmlData14signalHandlers(QQmlData *self) {
  return self->signalHandlers;
}

//  writes the data member QQmlBoundSignal * QQmlData::signalHandlers
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData14signalHandlers(
    QQmlData *self,
    QQmlBoundSignal *value) {
  self->signalHandlers = value;
}

//  reads the data member QQmlData * QQmlData::nextContextObject
extern "C" Q_DECL_EXPORT
QQmlData *ritual_get_8QQmlData17nextContextObject(QQmlData *self) {
  return self->nextContextObject;
}

//  writes the data member QQmlData * QQmlData::nextContextObject
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData17nextContextObject(
    QQmlData *self,
    QQmlData *value) {
  self->nextContextObject = value;
}

//  reads the data member QQmlData ** QQmlData::prevContextObject
extern "C" Q_DECL_EXPORT
QQmlData **ritual_get_8QQmlData17prevContextObject(QQmlData *self) {
  return self->prevContextObject;
}

//  writes the data member QQmlData ** QQmlData::prevContextObject
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData17prevContextObject(
    QQmlData *self,
    QQmlData **value) {
  self->prevContextObject = value;
}

//  reads the data member quint16 QQmlData::lineNumber
extern "C" Q_DECL_EXPORT
quint16 ritual_get_8QQmlData10lineNumber(QQmlData *self) {
  return self->lineNumber;
}

//  writes the data member quint16 QQmlData::lineNumber
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData10lineNumber(QQmlData *self, quint16 value) {
  self->lineNumber = value;
}

//  reads the data member quint16 QQmlData::columnNumber
extern "C" Q_DECL_EXPORT
quint16 ritual_get_8QQmlData12columnNumber(QQmlData *self) {
  return self->columnNumber;
}

//  writes the data member quint16 QQmlData::columnNumber
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData12columnNumber(QQmlData *self, quint16 value) {
  self->columnNumber = value;
}

//  reads the data member quint32 QQmlData::jsEngineId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_8QQmlData10jsEngineId(QQmlData *self) {
  return self->jsEngineId;
}

//  writes the data member quint32 QQmlData::jsEngineId
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData10jsEngineId(QQmlData *self, quint32 value) {
  self->jsEngineId = value;
}

//  reads the data member QList<DeferredData *> QQmlData::deferredData
extern "C" Q_DECL_EXPORT
QList<QQmlData::DeferredData *> *ritual_get_8QQmlData12deferredData(
    QQmlData *self) {
  return &self->deferredData;
}

//  writes the data member QList<DeferredData *> QQmlData::deferredData
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData12deferredData(
    QQmlData *self,
    const QList<QQmlData::DeferredData *> *value) {
  self->deferredData = *value;
}

//  reads the data member int QQmlData::cuObjectIndex
extern "C" Q_DECL_EXPORT
int ritual_get_8QQmlData13cuObjectIndex(QQmlData *self) {
  return self->cuObjectIndex;
}

//  writes the data member int QQmlData::cuObjectIndex
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData13cuObjectIndex(QQmlData *self, int value) {
  self->cuObjectIndex = value;
}

//  reads the data member QV4::WeakValue QQmlData::jsWrapper
extern "C" Q_DECL_EXPORT
QV4::WeakValue *ritual_get_8QQmlData9jsWrapper(QQmlData *self) {
  return &self->jsWrapper;
}

//  writes the data member QV4::WeakValue QQmlData::jsWrapper
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData9jsWrapper(
    QQmlData *self,
    const QV4::WeakValue *value) {
  self->jsWrapper = *value;
}

//  reads the data member QQmlPropertyCache::ConstPtr QQmlData::propertyCache
extern "C" Q_DECL_EXPORT
QQmlPropertyCache::ConstPtr *ritual_get_8QQmlData13propertyCache(
    QQmlData *self) {
  return &self->propertyCache;
}

//  writes the data member QQmlPropertyCache::ConstPtr
//      QQmlData::propertyCache
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData13propertyCache(
    QQmlData *self,
    const QQmlPropertyCache::ConstPtr *value) {
  self->propertyCache = *value;
}

//  reads the data member QQmlGuardImpl * QQmlData::guards
extern "C" Q_DECL_EXPORT
QQmlGuardImpl *ritual_get_8QQmlData6guards(QQmlData *self) {
  return self->guards;
}

//  writes the data member QQmlGuardImpl * QQmlData::guards
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData6guards(QQmlData *self, QQmlGuardImpl *value) {
  self->guards = value;
}

//  reads the data member QQmlDataExtended * QQmlData::extendedData
extern "C" Q_DECL_EXPORT
QQmlDataExtended *ritual_get_8QQmlData12extendedData(QQmlData *self) {
  return self->extendedData;
}

//  writes the data member QQmlDataExtended * QQmlData::extendedData
extern "C" Q_DECL_EXPORT
void ritual_set_8QQmlData12extendedData(
    QQmlData *self,
    QQmlDataExtended *value) {
  self->extendedData = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlData() {
  return new QMetaType(QMetaType::fromType<QQmlData>());
}
